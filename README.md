# Linux Ops Pipeline

A small system-health monitoring API, built to learn and demonstrate a real DevOps pipeline: containerization, image registries, and Kubernetes deployment — with CI/CD and observability tooling being added incrementally.

## Architecture

The app is a lightweight Flask API reporting live CPU, memory, and disk usage. It's intentionally simple — the focus of this project is the *pipeline* around it, not the application logic.

## Progress

- **Stage 0 — Git & Repo Structure**: Established a version-controlled project layout to house each stage of the pipeline as it's added.
- **Stage 1 — Docker**: Built a Flask system-health API and containerized it with a multi-layer Dockerfile (dependency caching, slim base image).
- **Stage 2 — Docker Hub**: Pushed the built image to a public registry (`subhojit07das/linux-ops-pipeline:v1`), verified retrievability via a local remove-and-repull test.
- **Stage 3 — Kubernetes**: Wrote Deployment and Service manifests, deployed to a real multi-node Kubernetes cluster (kubeadm-based home lab), verified 2 replicas scheduled across separate worker nodes and externally reachable via NodePort.

## Tech Stack

- **Language**: Python (Flask, psutil)
- **Containerization**: Docker
- **Registry**: Docker Hub
- **Orchestration**: Kubernetes (kubeadm cluster)
- **CI/CD**: _coming soon_
- **Monitoring**: _coming soon_

## Running Locally

```bash
cd app
docker build -t linux-ops-pipeline:v1 .
docker run -d -p 5000:5000 --name ops-app linux-ops-pipeline:v1
curl http://localhost:5000/health
```

## Deploying to Kubernetes

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl get svc ops-app-svs
```

Access the app via `http://<any-node-ip>:<NodePort>/health`.