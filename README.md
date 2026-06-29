# 🚀 BPCL 3-Tier Application Deployment on Azure Kubernetes Service (AKS)

A complete end-to-end 3-Tier Application deployed on Azure Kubernetes Service using Docker, Kubernetes, NGINX Ingress Controller, MySQL and Flask.

---

# 📌 Project Overview

This project demonstrates how a real-world three-tier application can be deployed on Kubernetes.

The application consists of:

✅ Frontend (HTML, CSS, JavaScript, NGINX)

✅ Backend (Python Flask REST API)

✅ Database (MySQL)

All components are containerized with Docker, pushed to Docker Hub and deployed on Azure Kubernetes Service (AKS).

---

# 🏗️ Architecture

```

```
                   Internet
                       │
                       ▼
                DuckDNS Domain
                       │
                       ▼
          Azure Load Balancer (Public IP)
                       │
                       ▼
          NGINX Ingress Controller
                       │
                       ▼
             Frontend Service (ClusterIP)
                       │
                       ▼
               Frontend Pods (NGINX)
                       │
             REST API (/api/station)
                       │
                       ▼
             Backend Service (ClusterIP)
                       │
                       ▼
              Backend Pods (Flask)
                       │
                  MySQL Service
                       │
                       ▼
                  MySQL Database
```

---

# 📁 Project Structure

```
bpcl-3tier-project/

│

├── frontend/

│ ├── Dockerfile

│ ├── index.html

│ └── nginx.conf

│

├── backend/

│ ├── Dockerfile

│ ├── app.py

│ └── requirements.txt

│

├── database/

│ ├── Dockerfile

│ └── init.sql

│

└── kubernetes/

├── frontend-deployment.yaml

├── frontend-service.yaml

├── backend-deployment.yaml

├── backend-service.yaml

├── mysql-deployment.yaml

├── mysql-service.yaml

└── ingress.yaml

```

---

# ⚙️ Technologies Used

- Azure Kubernetes Service (AKS)
- Kubernetes
- Docker
- Docker Hub
- Python
- Flask
- MySQL
- HTML
- CSS
- JavaScript
- NGINX
- NGINX Ingress Controller
- DuckDNS

---

# 🐳 Docker Images

Frontend

```
shivamdevops123/bpcl-frontend:v2
```

Backend

```
shivamdevops123/bpcl-backend:v2
```

Database

```
shivamdevops123/bpcl-mysql:v2
```

---

# 🚀 Build Docker Images

Frontend

```
docker build -t shivamdevops123/bpcl-frontend:v2 .
```

Backend

```
docker build -t shivamdevops123/bpcl-backend:v2 .
```

Database

```
docker build -t shivamdevops123/bpcl-mysql:v2 .
```

---

# 📤 Push Images

```
docker push shivamdevops123/bpcl-frontend:v2

docker push shivamdevops123/bpcl-backend:v2

docker push shivamdevops123/bpcl-mysql:v2
```

---

# ☸ Kubernetes Deployment

Deploy all resources

```
kubectl apply -f .
```

Verify

```
kubectl get pods

kubectl get svc

kubectl get ingress
```

---

# 🌍 Public Access

The application is exposed through:

NGINX Ingress Controller

DuckDNS Domain

Azure Load Balancer

---

# 🔄 Request Flow

```
User

↓

DuckDNS

↓

Azure Load Balancer

↓

NGINX Ingress Controller

↓

Frontend Service

↓

Frontend Pod

↓

Backend Service

↓

Backend Pod

↓

MySQL Service

↓

MySQL Database
```

---

# 📷 Screenshots

## Azure Kubernetes Service

(Add Screenshot)

---

## Docker Hub Images

(Add Screenshot)

---

## kubectl get pods

(Add Screenshot)

---

## kubectl get svc

(Add Screenshot)

---

## kubectl get ingress

(Add Screenshot)

---

## Application Dashboard

(Add Screenshot)

---

# 📚 Learning Outcomes

✔ Docker Image Creation

✔ Docker Hub

✔ Kubernetes Deployments

✔ ReplicaSets

✔ ClusterIP Services

✔ NGINX Ingress

✔ Reverse Proxy

✔ Azure Load Balancer

✔ DuckDNS

✔ Flask REST API

✔ MySQL Integration

✔ Service Discovery

✔ Multi-tier Application Deployment

---
# 🔐 Production Grade HTTPS Security (TLS Implementation)

To simulate a real-world production environment, this application was upgraded from **HTTP to HTTPS** using **NGINX Ingress Controller + cert-manager + Let's Encrypt** on Azure Kubernetes Service (AKS).

This ensures that all communication between users and the application is fully encrypted and secure.

---

# 🚀 Why HTTPS?

Initially, the application was exposed over HTTP using DuckDNS and NGINX Ingress.

This was enhanced to HTTPS to achieve:

✔ End-to-end encryption (TLS/SSL)  
✔ Secure data transmission  
✔ Production-grade cloud deployment standard  
✔ Trusted browser access (🔒 Secure Lock Icon)  
✔ Compliance with modern DevOps practices  

---

# ⚙️ Implementation Architecture

```
User
↓
https://bpcl-india-petroleum.duckdns.org
↓
NGINX Ingress Controller (TLS Termination)
↓
Kubernetes Services (Frontend / Backend)
↓
Pods (React + Flask)
↓
MySQL Database
```

---

# 🚀 Key Components Used

- cert-manager (Automated certificate management)
- Let's Encrypt (Free SSL provider)
- NGINX Ingress Controller (TLS termination)
- Kubernetes Secrets (Certificate storage)
- DuckDNS (Dynamic domain mapping)

---

# 🔧 Deployment Flow

## 1️⃣ Install cert-manager

```bash
kubectl apply -f https://github.com/cert-manager/cert-manager/releases/latest/download/cert-manager.yaml
```

---

## 2️⃣ Create ClusterIssuer (Let's Encrypt)

```yaml
apiVersion: cert-manager.io/v1
kind: ClusterIssuer
metadata:
  name: letsencrypt-prod
spec:
  acme:
    email: your-email@gmail.com
    server: https://acme-v02.api.letsencrypt.org/directory
    privateKeySecretRef:
      name: letsencrypt-prod
    solvers:
    - http01:
        ingress:
          class: nginx
```

---

## 3️⃣ Enable HTTPS in Ingress

```yaml
metadata:
  annotations:
    cert-manager.io/cluster-issuer: letsencrypt-prod
    nginx.ingress.kubernetes.io/ssl-redirect: "true"

spec:
  tls:
  - hosts:
    - bpcl-india-petroleum.duckdns.org
    secretName: bpcl-tls
```

---

## 4️⃣ Apply Configuration

```bash
kubectl apply -f ingress.yml
```

---

## 5️⃣ Verify Certificate

```bash
kubectl get certificate
kubectl describe certificate bpcl-tls
```

---

# 🌍 Final Result

After successful deployment:

✔ Application accessible via HTTPS  
✔ Secure TLS encryption enabled  
✔ Let’s Encrypt certificate issued automatically  
✔ NGINX Ingress handling SSL termination  

👉 Final URL:
```
https://bpcl-india-petroleum.duckdns.org
```

---

# 💡 DevOps Impact

This upgrade demonstrates real-world DevOps capabilities:

🚀 Cloud-native security implementation  
🚀 Automated SSL certificate management  
🚀 Production-grade Kubernetes networking  
🚀 Real-world Ingress TLS termination  
🚀 End-to-end secure microservices architecture  

---

# 🚀 Future Improvements

- GitHub Actions CI/CD

- Azure DevOps Pipeline

- Helm Charts

- Argo CD (GitOps)

- Prometheus

- Grafana

- Horizontal Pod Autoscaler

- Persistent Volumes

- TLS using Let's Encrypt

- Secrets Management

---

## 👨‍💻 Author

**Shivam Prajapati**

DevOps Engineer

GitHub: https://github.com/Billy-devops

LinkedIn: www.linkedin.com/in/shivam-prajapati011


