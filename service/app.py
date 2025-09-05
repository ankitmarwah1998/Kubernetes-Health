from flask import Flask, request, jsonify
from model_integration import analyze_alert


app = Flask(__name__)


@app.route('/alert', methods=['POST'])
def receive_alert():
payload = request.get_json() or {}
# Prometheus Alertmanager sends a batch of alerts in payload['alerts']
result = analyze_alert(payload)
return jsonify(result)


@app.route('/health')
def health():
return 'ok'


if __name__ == '__main__':
app.run(host='0.0.0.0', port=5000)
