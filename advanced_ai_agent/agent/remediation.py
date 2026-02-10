# agent/remediation.py
from datetime import datetime
from agent.k8s_client import load_k8s_config

core_v1, apps_v1 = load_k8s_config()

def scale_deployment(namespace: str, deployment_name: str, replicas: int):
    """
    Scale a Kubernetes Deployment to the specified number of replicas.
    """
    body = {"spec": {"replicas": replicas}}
    apps_v1.patch_namespaced_deployment_scale(
        name=deployment_name,
        namespace=namespace,
        body=body
    )
    return f"Scaled {deployment_name} to {replicas} replicas in namespace {namespace}."

def restart_pod(namespace: str, pod_name: str):
    """
    Delete a pod to trigger a restart.
    """
    core_v1.delete_namespaced_pod(name=pod_name, namespace=namespace)
    return f"Pod {pod_name} deleted in namespace {namespace} to trigger restart."

def remediate_issue(prediction: int, namespace: str = "default", resource_name: str = "my-deployment"):
    """
    Perform a remediation action based on the prediction.
    If prediction equals 1 (suspicious), scale the deployment.
    Otherwise, no action is taken.
    """
    if prediction == 1:
        return scale_deployment(namespace, resource_name, replicas=5)
    else:
        return "No remediation needed. Log is classified as normal."
