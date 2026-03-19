from flask import Flask
from prometheus_client import start_http_server, Counter, Gauge, Histogram
import time

app = Flask(__name__)

REQUEST_COUNT = Counter('app_requests_total', 'Total App Requests')
REQUEST_LATENCY = Histogram('app_request_latency_seconds', 'Request latency')

cloud_cost = Gauge('cloud_estimated_cost', 'Estimated Cloud Cost')
cloud_cost.set(35.2)

compute_cost = Gauge('compute_cost', 'Compute Cost')
storage_cost = Gauge('storage_cost', 'Storage Cost')
network_cost = Gauge('network_cost', 'Network Cost')

compute_cost.set(6.0)
storage_cost.set(10.0)
network_cost.set(0.8)

@app.route("/")
def home():
    start_time = time.time()
    REQUEST_COUNT.inc()
    response = "Cloud Service Running"
    REQUEST_LATENCY.observe(time.time() - start_time)
    return response

if __name__ == "__main__":
    start_http_server(8000)
    app.run(host="0.0.0.0", port=5000)
