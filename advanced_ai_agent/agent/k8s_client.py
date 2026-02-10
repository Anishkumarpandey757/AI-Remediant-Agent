# agent/k8s_client.py
from kubernetes import client, config

def load_k8s_config():
    """
    Load Kubernetes configuration and return CoreV1 and AppsV1 API clients.
    Uses kubeconfig for local development; falls back to in-cluster configuration if needed.
    """
    try:
        config.load_kube_config()  # Local development
    except Exception:
        config.load_incluster_config()  # Running inside a cluster
    core_v1 = client.CoreV1Api()
    apps_v1 = client.AppsV1Api()
    return core_v1, apps_v1

if __name__ == "__main__":
    core_v1, _ = load_k8s_config()
    namespaces = core_v1.list_namespace()
    for ns in namespaces.items:
        print(ns.metadata.name)
