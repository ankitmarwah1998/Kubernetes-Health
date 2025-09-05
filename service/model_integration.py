import os
import requests
from prometheus_client import PrometheusConnect
from loki_client import query_loki
from prometheus_client import PrometheusConnect


PROM_URL = os.getenv('PROM_URL', 'http://prometheus-operated.monitoring.svc.cluster.local:9090')
OLLLAMA_URL = os.getenv('OLLAMA_URL', 'http://localhost:11434/v1/completions')


prom = PrometheusConnect(url=PROM_URL, disable_ssl=True)




def build_context(alert):
# alert is the payload from alertmanager for a single alert
labels = alert.get('labels', {})
namespace = labels.get('namespace')
pod = labels.get('pod') or labels.get('instance')


# Example PromQL queries to get recent metrics around the pod
metrics = {}
try:
if pod and namespace:
q = f"increase(kube_pod_container_status_restarts_total{{pod=\"{pod}\",namespace=\"{namespace}\"}}[30m])"
r = prom.custom_query(query=q)
metrics['restarts_30m'] = r


# node metric example
# add more queries as needed
except Exception as e:
metrics['prometheus_error'] = str(e)


logs = ''
try:
if pod and namespace:
logs = query_loki(pod=pod, namespace=namespace)
except Exception as e:
logs = f"Loki query error: {e}"


return {
'labels': labels,
'metrics': metrics,
'logs': logs
}




def analyze_alert(payload):
# payload contains 'alerts' (list)
responses = []
for alert in payload.get('alerts', []):
ctx = build_context(alert)
prompt = make_prompt(alert, ctx)
llm_resp = call_llm(prompt)
responses.append({
'alert': alert,
'context': ctx,
'analysis': llm_resp
})
return {'results': responses}




def make_prompt(alert, ctx):
summary = alert.get('annotations', {}).get('summary') or alert.get('annotations', {}).get('description') or str(alert.get('labels', {}))
prompt = f"You are a Kubernetes SRE assistant.\nAlert: {summary}\nLabels: {ctx['labels']}\nMetrics:\n{ctx['metrics']}\nRecent logs:\n{ctx['logs'][:4000]}\n\nPlease produce:\n1) Short root cause explanation (1-2 lines)\n2) Concrete remediation steps (ordered, copy-paste where possible)\n3) Confidence (low/medium/high) and what further data to collect."
return prompt




def call_llm(prompt):
# Ollama example
try:
data = {
"model": "gemma:2b",
"prompt": prompt,
"max_tokens": 800
}
r = requests.post(OLLLAMA_URL, json=data, timeout=30)
r.raise_for_status()
return r.json()
except Exception as e:
return {"error": str(e), "prompt": prompt[:1000]}
