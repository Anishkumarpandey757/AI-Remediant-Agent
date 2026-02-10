# agent/prediction.py

import os
import joblib
import pickle
import numpy as np

# This dictionary must match the one in process_all.py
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

def load_model(model_name: str):
    """
    Load the specified model from the models/ directory.
    Returns (model, feature_names).
    """
    # Build paths for .joblib and .pkl
    base = os.path.dirname(__file__)
    joblib_path = os.path.join(base, '..', 'models', f'{model_name}.joblib')
    pkl_path   = os.path.join(base, '..', 'models', f'{model_name}.pkl')

    if os.path.exists(joblib_path):
        model = joblib.load(joblib_path)
    elif os.path.exists(pkl_path):
        with open(pkl_path, 'rb') as f:
            model = pickle.load(f)
    else:
        raise FileNotFoundError(f"Model file for '{model_name}' not found (tried .joblib and .pkl)")

    feature_names = MODEL_INFO[model_name]['feature_names']
    return model, feature_names

def get_prediction_result(model_name: str, sample_features: np.ndarray):
    """
    Convenience wrapper: predict directly from a feature array.
    Returns a dict {prediction, category, namespace, resource_name}.
    """
    model, _ = load_model(model_name)
    pred = model.predict(sample_features)[0]
    return {
        "prediction": str(pred),
        "category": "suspicious" if pred == 1 else "normal",
        "namespace": "default",
        "resource_name": "my-deployment"
    }
