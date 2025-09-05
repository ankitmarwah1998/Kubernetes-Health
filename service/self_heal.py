from kubernetes import client, config


# WARNING: Self-heal module will perform write operations. Use with caution and RBAC.


config.load_incluster_config()
v1 = client.CoreV1Api()




def restart_pod(namespace, pod_name):
# simple delete pod -> let deployment/statefulset recreate
try:
v1.delete_namespaced_pod(name=pod_name, namespace=namespace)
return {'status': 'deleted', 'pod': pod_name}
except Exception as e:
return {'error': str(e)}




def patch_deployment_resources(namespace, deployment_name, container_name, cpu=None, memory=None):
apps = client.AppsV1Api()
body = {'spec': {'template': {'spec': {'containers': []}}}}
# This is a simplified placeholder; proper patch requires full structure
# Suggest to use `kubectl patch` or generate patch from kubectl get deployment -o yaml
return {'note': 'implement careful patch logic or run kubectl apply from operator'}
