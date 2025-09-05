import os
import requests


LOKI_URL = os.getenv('LOKI_URL', 'http://loki.monitoring.svc.cluster.local:3100')




def query_loki(pod=None, namespace=None, limit=200):
# Build a simple LogQL instant query for recent logs
selector = ''
if pod and namespace:
selector = f'{{pod="{pod}",namespace="{namespace}"}}'
else:
selector = '{namespace!=""}'


params = {
'query': f'{selector} | line_format "{{.raw}}"',
'limit': str(limit)
}
resp = requests.get(f"{LOKI_URL}/loki/api/v1/query_range", params={
'query': selector,
'limit': limit,
'start': '0001'
})
try:
return resp.text
except:
return ''
