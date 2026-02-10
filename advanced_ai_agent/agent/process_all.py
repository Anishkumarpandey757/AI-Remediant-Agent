# agent/process_all.py

import os
import json
import pandas as pd
import re
from datetime import datetime
import google.generativeai as genai
import warnings

from agent.k8s_client import load_k8s_config
from agent.prediction import load_model    # ← ensure this exists
from agent.remediation import remediate_issue

warnings.filterwarnings('ignore')

# Configure Gemini API
GOOGLE_API_KEY = "AIzaSyC8BD4pCVWHt1mD5fXzZtVzr4n6wbc3CAM"
genai.configure(api_key=GOOGLE_API_KEY)

# Metadata for each model
MODEL_INFO = {
    'apache_model': {
        'feature_names': ['Message', 'hour', 'minute'],
        'is_pipeline': True
    },
    'linux_log': {
        'feature_names': ['combined_text', 'hour', 'minute'],
        'is_pipeline': True
    },
    'server_log': {
        'feature_names': ['Duration', 'Packets', 'Flows', 'Src Pt', 'Dst Pt', 'Bytes_num', 'hour', 'Proto'],
        'is_pipeline': True
    },
    'ssh_login': {
        'feature_names': ['hour', 'minute', 'day_of_week', 'user_encoded', 'password_encoded'],
        'is_pipeline': False
    },
    'weblog': {
        'feature_names': ['Request', 'Method', 'hour', 'minute'],
        'is_pipeline': True
    }
}

def features_to_dataframe(features: dict, cols: list) -> pd.DataFrame:
    df = pd.DataFrame([features])
    return df[cols]

def generate_log_with_gemini(model_name: str) -> str:
    prompts = {
        'apache_model': """Generate only ONE realistic Apache web server log entry in this format:
IP_ADDRESS - - [DAY/MONTH/YEAR:HOUR:MINUTE:SECOND +TIMEZONE] "METHOD /PATH HTTP/1.1" STATUS_CODE BYTES_SENT "REFERER" "USER_AGENT"
IMPORTANT: Return only the raw log line.""",
        'linux_log': """Generate only ONE realistic Linux log entry:
Month Day HH:MM:SS HOSTNAME SERVICE[PID]: MESSAGE
IMPORTANT: Return only the raw log line.""",
        'server_log': """Generate only ONE realistic server performance log:
Duration: NUMBER Packets: NUMBER Flows: NUMBER Src Port: NUMBER Dst Port: NUMBER Bytes: NUMBER Protocol: PROTOCOL_NAME
IMPORTANT: Return only the raw log line.""",
        'ssh_login': """Generate only ONE realistic SSH login attempt log:
Month Day HH:MM:SS HOSTNAME sshd[PID]: MESSAGE
IMPORTANT: Return only the raw log line.""",
        'weblog': """Generate only ONE realistic web application log entry:
[TIMESTAMP] "METHOD /PATH HTTP/1.1" STATUS_CODE RESPONSE_TIME "REFERER" IP_ADDRESS USER_ID
IMPORTANT: Return only the raw log line."""
    }
    prompt = prompts.get(model_name, f"Generate one realistic {model_name} log entry.")
    model = genai.GenerativeModel('gemini-2.0-flash')
    resp = model.generate_content(prompt).text.strip()
    if resp.startswith('```') and resp.endswith('```'):
        resp = resp.strip('`').strip()
    return resp.split('\n')[0]

def parse_log_to_features(log: str, model_name: str) -> dict:
    """Extract features for each model via regex, with reasonable defaults."""
    now = datetime.now()
    if model_name == 'apache_model':
        # e.g. 1.2.3.4 - - [15/Oct/2024:10:30:45 +0000] "GET /index.html HTTP/1.1" 200 1234 ...
        m = re.search(r'\[(\d{2})/.../(\d{4}):(\d{2}):(\d{2}):\d{2}', log)
        hour, minute = (int(m.group(3)), int(m.group(4))) if m else (now.hour, now.minute)
        msg = re.search(r'\"(GET|POST|PUT|DELETE) (.*?) HTTP/1\.1\"', log)
        message = f"{msg.group(1)} {msg.group(2)} HTTP/1.1" if msg else ""
        return {'Message': message, 'hour': hour, 'minute': minute}

    if model_name == 'linux_log':
        # e.g. Oct 26 14:32:17 host kernel[123]: something
        parts = log.split()
        hour, minute = map(int, parts[2].split(':')[:2]) if len(parts) >= 3 else (now.hour, now.minute)
        combined = ' '.join(parts[4:]) if len(parts) >= 5 else ''
        return {'combined_text': combined, 'hour': hour, 'minute': minute}

    if model_name == 'server_log':
        # e.g. Duration: 23 Packets: 15 Flows: 1 Src Port: 56789 Dst Port: 53 Bytes: 1234 Protocol: UDP
        nums = {k:int(v) for k,v in re.findall(r'(Duration|Packets|Flows|Src Port|Dst Port|Bytes):\s*(\d+)', log)}
        proto = re.search(r'Protocol:\s*(\w+)', log)
        hour = int(re.search(r'(\d{2}):\d{2}:\d{2}', log).group(1)) if re.search(r'(\d{2}):\d{2}:\d{2}', log) else now.hour
        return {
            'Duration': nums.get('Duration',100),
            'Packets': nums.get('Packets',10),
            'Flows': nums.get('Flows',1),
            'Src Pt': nums.get('Src Port',12345),
            'Dst Pt': nums.get('Dst Port',80),
            'Bytes_num': nums.get('Bytes',1024),
            'hour': hour,
            'Proto': proto.group(1) if proto else 'TCP'
        }

    if model_name == 'ssh_login':
        # e.g. Mar 25 10:15:23 host sshd[123]: Failed password for invalid user ...
        parts = log.split()
        hour, minute = map(int, parts[2].split(':')[:2]) if len(parts)>=3 else (now.hour, now.minute)
        dow = now.weekday()
        user_enc = 0 if 'root' in log else 1 if 'admin' in log else 2
        pwd_enc = 1 if 'Failed' in log else 0
        return {'hour':hour,'minute':minute,'day_of_week':dow,'user_encoded':user_enc,'password_encoded':pwd_enc}

    if model_name == 'weblog':
        # e.g. [2024-10-27 14:32:10] "POST /api/users HTTP/1.1" 201 ...
        m = re.search(r'\[(.*?)\]\s*\"(GET|POST|PUT|DELETE)\s*(.*?)\s*HTTP/1\.1\"', log)
        if m:
            ts, method, path = m.groups()
            hour, minute = map(int, ts.split()[1].split(':')[:2])
        else:
            method, path, hour, minute = 'GET','/', now.hour, now.minute
        return {'Request':path,'Method':method,'hour':hour,'minute':minute}

    # fallback defaults
    return {k:0 for k in MODEL_INFO[model_name]['feature_names']}

def process_all_models():
    results = {}
    for name in MODEL_INFO:
        print(f"\n===== {name} =====")
        log = generate_log_with_gemini(name)
        print("Log:", log)
        feats = parse_log_to_features(log, name)
        print("Features:", feats)

        model, cols = load_model(name)
        df = features_to_dataframe(feats, cols)
        print("DataFrame:\n", df)

        pred = model.predict(df)[0]
        print("Prediction:", pred)
        probs = {}
        if hasattr(model, 'predict_proba'):
            p = model.predict_proba(df)[0]
            classes = model.classes_
            probs = {str(classes[i]): float(p[i]) for i in range(len(p))}
            print("Probabilities:", probs)

        interp = "Suspicious" if pred==1 else "Normal"
        print("Interpretation:", interp)

        results[name] = {
            'log': log,
            'features': feats,
            'prediction': str(pred),
            'interpretation': interp,
            'probabilities': probs
        }
    return results

if __name__ == "__main__":
    summary = process_all_models()
    print("\nSummary:\n", json.dumps(summary, indent=4))
