# Kubernetes Chat App

Real-time chat application using Flask + Socket.IO deployed on Kubernetes.

## Features
- Real-time messaging
- Kubernetes deployment
- Docker containerization

## Run Steps

docker build -t chat-app:latest -f docker/Dockerfile .
kind load docker-image chat-app:latest --name chat-cluster
kubectl apply -f k8s/
kubectl delete pods -l app=chat
kubectl port-forward svc/chat-service 5001:5001
ngrok http 5001