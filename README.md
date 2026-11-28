# Kubernetes Microservices: Product & Order Services

A containerized Python Flask microservices project deployed on Kubernetes (`k3s` / Minikube), demonstrating internal **CoreDNS service discovery**, **ClusterIP networking**, and **horizontal Pod scaling**.

## Architecture
- **Product Service (`product-service/`, port `5001`):** Internal catalog microservice returning product details (`/products/1`) as JSON. Exposed solely via an internal `ClusterIP` Service (`product-service`).
- **Order Service (`order-service/`, port `5002`):** Consumer-facing microservice (`/orders/101`) that queries `http://product-service:5001/products/1` over Kubernetes internal DNS, calculates order totals, and returns the order payload.
- **Kubernetes Manifests (`k8s/`):** Isolated `mini-app` namespace containing Deployments (`imagePullPolicy: Never` for local builds) and `ClusterIP` Services.

## Quick Start
```bash
# 1. Build local container images
docker build -t product-service:v1 ./product-service
docker build -t order-service:v1 ./order-service

# 2. Deploy to Kubernetes
kubectl create namespace mini-app
kubectl apply -f k8s/product.yaml
kubectl apply -f k8s/order.yaml

# 3. Expose and test
kubectl port-forward service/order-service 8080:80 -n mini-app
curl http://localhost:8080/orders/101
```
