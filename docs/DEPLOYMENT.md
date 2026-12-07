# 🚀 LifeOS — Production Deployment & DevOps Infrastructure Guide

## 1. Production Architecture Overview

LifeOS is live in production using a decoupled cloud deployment architecture:

```mermaid
graph TD
    Client([🌐 Client Browser / User]) -->|HTTPS| RenderStatic[🎨 Render Static Site - Frontend SPA]
    Client -->|HTTPS / REST API| RenderDocker[⚙️ Render Docker Web Service - Backend REST API]
    Clipper([✂️ Chrome Extension]) -->|REST API| RenderDocker
    RenderDocker -->|JDBC SSL Port 12513| AivenMySQL[(💾 Aiven Cloud Managed MySQL 8.0)]
    RenderDocker -->|HTTPS API| GroqCloud[🤖 Groq Cloud Llama 3.3 API]
```

---

## 2. Infrastructure Component Matrix

| Infrastructure Layer | Cloud Provider | Deployment Service Type | Production URL |
| :--- | :--- | :--- | :--- |
| **Frontend Application** | Render | Static Site | `https://lifeos-frontend-qxsy.onrender.com` |
| **Backend REST API** | Render | Docker Web Service | `https://lifeos-backend-sh92.onrender.com` |
| **Relational Database** | Aiven Cloud | Managed MySQL 8.0 (`sslmode=REQUIRED`) | `mysql-30c0d936-iamcoolhimanshu-3f13.d.aivencloud.com:12513` |

---

## 3. Environment Variable Configurations

### Backend Service Environment Variables (Render Docker Web Service)

```properties
# Database Connectivity
SPRING_DATASOURCE_URL=jdbc:mysql://mysql-30c0d936-iamcoolhimanshu-3f13.d.aivencloud.com:12513/lifeos?sslmode=REQUIRED
SPRING_DATASOURCE_USERNAME=avnadmin
SPRING_DATASOURCE_PASSWORD=<AIVEN_DB_PASSWORD>

# JWT Security
JWT_SECRET=404E635266556A586E3272357538782F413F4428472B4B6250645367566B5970

# Server Port
PORT=8080
```

### Frontend Service Environment Variables (Render Static Site)

```properties
# API Gateway Target
VITE_API_URL=https://lifeos-backend-sh92.onrender.com/api
```

---

## 4. Docker Container Configuration (`backend/Dockerfile`)

```dockerfile
FROM maven:3.9.6-eclipse-temurin-17 AS build
WORKDIR /app
COPY pom.xml .
COPY src ./src
RUN mvn clean package -DskipTests

FROM eclipse-temurin:17-jre-alpine
WORKDIR /app
COPY --from=build /app/target/*.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "app.jar"]
```

---

## 5. Local Docker & Multi-Container Build Setup

To launch the full stack locally via Docker:

```bash
# Navigate to backend directory
cd backend
# Build Docker image
docker build -t lifeos-backend .
# Run Container
docker run -p 8080:8080 \
  -e SPRING_DATASOURCE_URL="jdbc:mysql://host.docker.internal:3306/lifeos" \
  -e SPRING_DATASOURCE_USERNAME="root" \
  -e SPRING_DATASOURCE_PASSWORD="password" \
  -e JWT_SECRET="404E635266556A586E3272357538782F413F4428472B4B6250645367566B5970" \
  lifeos-backend
```
