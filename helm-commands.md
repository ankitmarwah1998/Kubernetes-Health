# add repos
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo add grafana https://grafana.github.io/helm-charts
helm repo add grafana-loki https://grafana.github.io/loki/charts
helm repo update


# install kube-prometheus-stack (Prometheus + Alertmanager + Grafana + exporters)
helm install kp-stack prometheus-community/kube-prometheus-stack --namespace monitoring --create-namespace


# install loki + promtail
helm install loki grafana/loki-stack --namespace monitoring


# verify
kubectl get pods -n monitoring
