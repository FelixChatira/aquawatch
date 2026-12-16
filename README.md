# AquaWatch

**A Community Water Supply Outage Reporting Platform**

AquaWatch is a web application that allows community members to report water supply interruptions and view previously submitted reports.

The project demonstrates practical DevOps workflows, from application development and containerization to automated testing, CI/CD, production deployment, and database recovery.

## Features

- Submit water outage reports.
- View previously submitted reports.
- Validate required report fields.
- Store reports persistently in PostgreSQL.
- Responsive web interface.
- Production deployment over HTTPS.

## Technology Stack

| Area | Technology |
|---|---|
| Frontend | HTML, CSS, Jinja |
| Backend | Python, Flask |
| Application Server | Gunicorn |
| Reverse Proxy | Nginx |
| Database | PostgreSQL |
| Testing | pytest |
| Containerization | Docker |
| Local Orchestration | Docker Compose |
| Version Control | Git and GitHub |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry |
| Production Hosting | Render |
| Production Database | Neon |

## Architecture

AquaWatch uses a modular monolithic architecture.

The local environment runs inside an Alpine Linux virtual machine using QEMU, with Docker Compose managing the application containers.

The production environment uses Render for application hosting and Neon for managed PostgreSQL storage.

See [System Architecture](docs/architecture.md) for the architecture diagrams, request flows, database design, and CI/CD workflow.

## Repository Structure

```text
aquawatch/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── static/
│   ├── templates/
│   ├── __init__.py
│   ├── database.py
│   └── routes.py
├── db/
│   └── init/
│       └── 01-schema.sql
├── docs/
│   ├── architecture.md
│   └── requirements.md
├── nginx/
│   └── default.conf
├── tests/
│   └── test_routes.py
├── .dockerignore
├── .env.example
├── .gitignore
├── compose.yaml
├── Dockerfile
├── requirements.txt
└── README.md
```

## Running Locally

### Prerequisites

- Git
- Docker
- Docker Compose

### 1. Clone the repository

```bash
git clone https://github.com/FelixChatira/aquawatch.git
cd aquawatch
```

### 2. Configure environment variables

Create a local `.env` file using `.env.example` as a reference.

```bash
cp .env.example .env
```

Configure the required database credentials and application secret in `.env`.

Do not commit `.env` or expose its contents.

### 3. Start the application

```bash
docker compose up -d --build
```

### 4. Check container status

```bash
docker compose ps
```

### 5. Access the application

Open:

```text
http://localhost:5000
```

The local development override configures Docker Compose to build the application image from the local Dockerfile.

## Running Tests

Run the automated tests inside the application container:

```bash
docker compose exec web python -m pytest -q -p no:cacheprovider
```

## CI/CD

GitHub Actions automates application testing and container image publishing.

The workflow:

1. Runs when configured repository events occur.
2. Executes automated tests.
3. Builds and publishes the application image to GitHub Container Registry when the workflow succeeds.
4. Works alongside Render's GitHub integration, which is configured to deploy when CI tests pass.

Application images use commit-specific tags to help identify versions.

## Production Deployment

The production application is hosted on Render.

The production database is hosted separately on Neon PostgreSQL.

Production configuration and sensitive environment variables are managed through the hosting platform rather than committed to the repository.

The production application is accessible through HTTPS.

## Backup and Recovery

PostgreSQL database backups are created using `pg_dump` in custom format.

The resulting backup can be inspected and restored using `pg_restore`.

A separate restore test was performed to verify the backup.

See the project documentation for the detailed backup and recovery procedure.

## Project Documentation

## Documentation

- [Architecture](docs/architecture.md)
- [Requirements](docs/requirements.md)
- [Deployment](docs/deployment.md)
- [Backup and Recovery](docs/backup-and-recovery.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Monitoring and Observability](docs/monitoring.md)


Additional operational documentation will be added as the project documentation is completed.

## Project Scope

The current release focuses on submitting and viewing water outage reports.

The following features are outside the current implementation:

- Administrator authentication.
- Administrative report management.
- Report status tracking.
- Progress updates.
- Automated notifications.
- Interactive outage maps.

## Learning Objectives

AquaWatch is a practical DevOps learning project covering:

- Git and version control.
- Linux and virtual machine environments.
- Docker and container networking.
- Application testing.
- Continuous Integration and Continuous Delivery.
- Container image management.
- Production deployment.
- Database backup and recovery.
- Infrastructure security and troubleshooting.
