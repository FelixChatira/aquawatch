# AquaWatch — System Architecture

## 1. Overview

AquaWatch is a community water supply outage reporting platform built with Flask, Jinja, and PostgreSQL.

The application follows a modular monolithic architecture. Its backend, frontend, and database work together as one application system, rather than being divided into independently deployed microservices.

The system supports two deployment environments:

- **Local environment:** Docker Compose running inside an Alpine Linux virtual machine hosted through QEMU.
- **Production environment:** Render hosting the application and Neon providing managed PostgreSQL storage.

## 2. Technology Stack

| Component | Technology | Responsibility |
|---|---|---|
| Frontend | HTML, CSS, Jinja | User interface |
| Backend | Python, Flask | Application logic and HTTP requests |
| Application server | Gunicorn | Serves the Flask application |
| Web server / reverse proxy | Nginx | Routes incoming requests to Gunicorn |
| Database | PostgreSQL | Persistent report storage |
| Containerization | Docker | Packages application components |
| Container orchestration | Docker Compose | Runs the local multi-container environment |
| Testing | pytest | Automated application tests |
| Version control | Git and GitHub | Source code management |
| CI/CD | GitHub Actions | Automated testing and image publishing |
| Container registry | GitHub Container Registry | Stores versioned application images |
| Production hosting | Render | Hosts the production application |
| Production database | Neon | Managed PostgreSQL database |

## 3. Local Architecture

The local environment runs inside an Alpine Linux virtual machine managed by QEMU.

### 3.1 Request Flow

A browser request follows this path:

1. The user accesses AquaWatch through a browser on the Windows host.
2. QEMU forwards the request to the Alpine virtual machine.
3. Nginx receives the request through the published application port.
4. Nginx forwards the request to the Gunicorn application container.
5. Gunicorn passes the request to the Flask application.
6. Flask communicates with PostgreSQL when database operations are required.
7. The response travels back through
