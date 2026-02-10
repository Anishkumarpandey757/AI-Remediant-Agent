# dashboard/app.py
import os, sys

# Add the parent folder (advanced_ai_agent/) to sys.path so 'agent' can be found.
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), os.pardir)
    )
)

import streamlit as st
import json
from agent.process_all import process_all_models

st.set_page_config(page_title="AI Remediation Dashboard", layout="wide")

st.title("🔧 Advanced AI Remediation Agent Dashboard")

st.markdown("""
This dashboard runs all five Kubernetes‐log ML models,  
displays their generated logs, extracted features, predictions, and probabilities.
""")

if st.button("▶️ Run All Model Predictions"):
    with st.spinner("Running models..."):
        results = process_all_models()

    for model_name, info in results.items():
        st.subheader(model_name.replace("_", " ").title())
        if info.get("error"):
            st.error(f"Error: {info['error']}")
            continue

        st.markdown(f"**Log**: `{info['log']}`")
        st.markdown("**Extracted Features**:")
        st.json(info["features"])
        st.markdown(f"**Prediction**: `{info['prediction']}` — *{info['interpretation']}*")
        if info["probabilities"]:
            st.markdown("**Probabilities**:")
            st.json(info["probabilities"])

    st.success("Completed all predictions.")
else:
    st.info("Click the button to generate logs, extract features, and predict.")

