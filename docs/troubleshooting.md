# AquaWatch — Troubleshooting Guide

## 1. Overview

This document provides common troubleshooting procedures for the AquaWatch application and its infrastructure.

The objective is to identify where a failure occurs, inspect the relevant logs, and verify the health of the affected component.

## 2. Local Environment

The local environment runs inside an Alpine Linux virtual machine using QEMU and Docker Compose.

### 2.1 Check Container Status

```bash
docker compose ps
```

This displays the running application services and their current status.

If a container is not running, inspect its logs.

### 2.2 Inspect Application Logs

```bash
docker compose logs web
```

Follow application logs in real time:

```bash
docker compose logs -f web
```

### 2.3 Inspect Nginx Logs

```bash
docker compose logs nginx
```

Nginx logs help investigate reverse proxy errors and failed upstream connections.

### 2.4 Inspect Database Logs

```bash
docker compose logs db
```

Database logs help identify startup failures, authentication problems, and database errors.

### 2.5 Restart a Service

To restart the application service:

```bash
docker compose restart web
```

To restart the complete stack:

```bash
docker compose restart
```

### 2.6 Rebuild the Application Image

If local source code changes are not reflected in the running application, rebuild and recreate the application container:

```bash
docker compose up -d --build --force-recreate web
```

Docker images contain the application files copied during the build. Changes on the host are not automatically reflected inside the container unless a bind mount is configured.

## 3. Common Problems

### 3.1 Application Returns HTTP 500

Possible causes include:

- Database connection failure.
- Missing environment variables.
- Database table does not exist.
- Application configuration problems.

Investigation:

```bash
docker compose logs web
```

Check database health:

```bash
docker compose ps db
```

Verify the database tables:

```bash
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c "\dt"'
```

### 3.2 Application Cannot Connect to PostgreSQL

Check whether the database container is running:

```bash
docker compose ps db
```

Inspect database logs:

```bash
docker compose logs db
```

Verify that the application uses the correct database service name and port:

- Service name: `db`
- Internal port: `5432`

Containers on the same Docker network communicate through service names rather than the host's `localhost`.

### 3.3 Nginx Returns a 502 Bad Gateway

A 502 response may indicate that Nginx cannot communicate with its upstream application server.

Check:

```bash
docker compose ps
```

Inspect the Nginx logs:

```bash
docker compose logs nginx
```

Inspect the application logs:

```bash
docker compose logs web
```

Verify that Gunicorn is running and listening on the expected internal port.

### 3.4 Local Changes Do Not Appear in the Browser

The running container may still use an older Docker image.

Rebuild and recreate the application:

```bash
docker compose up -d --build --force-recreate web
```

Refresh the browser after the container has restarted.

### 3.5 Database Data Disappears After Container Recreation

Check whether the PostgreSQL service uses its named persistent volume.

List Docker volumes:

```bash
docker volume ls
```

Inspect the Compose configuration:

```bash
cat compose.yaml
```

A normal `docker compose down` does not remove named volumes.

However, `docker compose down -v` removes Compose-managed named volumes and can permanently delete locally stored database data.

Do not use `-v` unless you intentionally want to remove the database volume and have considered the recovery implications.

## 4. Networking Troubleshooting

### 4.1 Check Published Ports

```bash
docker compose ps
```

Confirm that the Nginx service publishes the expected application port.

### 4.2 Test the Local Application Endpoint

```bash
curl -I http://localhost:5000
```

A successful HTTP response indicates that the local endpoint is responding.

### 4.3 Validate Nginx Configuration

```bash
docker compose exec nginx nginx -t
```

This checks the Nginx configuration for syntax errors.

### 4.4 Inspect Docker Networks

```bash
docker network ls
```

Inspect the AquaWatch network:

```bash
docker network inspect aquawatch_default
```

This helps identify connected containers, assigned IP addresses, subnet information, and gateway configuration.

## 5. CI/CD Troubleshooting

The CI/CD workflow is defined in:

`.github/workflows/ci.yml`

If a workflow fails:

1. Open the repository on GitHub.
2. Navigate to the Actions tab.
3. Select the failed workflow run.
4. Identify the failed job and step.
5. Inspect the error messages.
6. Correct the issue locally.
7. Run the relevant tests.
8. Commit and push the correction.

### Common CI Failures

| Problem | Investigation |
|---|---|
| Dependency installation fails | Check `requirements.txt` and package compatibility. |
| Tests fail | Inspect pytest output and test configuration. |
| Database initialization fails | Check the PostgreSQL service health and schema SQL. |
| Docker image build fails | Inspect the Dockerfile and build logs. |
| GHCR publishing fails | Check workflow permissions and registry authentication configuration. |

The image publishing job depends on the successful completion of the test job.

## 6. Production Troubleshooting

The production application is hosted on Render and uses Neon PostgreSQL.

### 6.1 Application Unavailable

- Check the Render service status.
- Inspect the deployment history.
- Review application logs.
- Confirm that the latest deployment completed successfully.
- Check the public HTTPS endpoint.

### 6.2 Database Connection Problems

- Check the Neon project status.
- Verify the Render `DATABASE_URL` environment variable is configured.
- Confirm that the connection string uses the correct Neon endpoint.
- Verify that SSL is required.
- Inspect the Render application logs for database connection errors.

Never paste production database credentials into logs, GitHub issues, or public support requests.

### 6.3 Deployment Failure

- Inspect the Render deployment logs.
- Identify the failing build or startup step.
- Check the GitHub Actions workflow result.
- Confirm that the required environment variables are configured.
- Correct the issue and initiate a new deployment when appropriate.

## 7. Troubleshooting Principles

A structured troubleshooting process helps avoid random changes.

1. **Identify:** Establish what is failing and what still works.
2. **Locate:** Determine which component is responsible.
3. **Inspect:** Review container status, logs, configuration and connectivity.
4. **Isolate:** Narrow the issue to the application, proxy, database, network, or deployment pipeline.
5. **Resolve:** Apply the smallest appropriate correction.
6. **Verify:** Confirm that the service works as expected.
7. **Document:** Record the cause, resolution and any preventive action.

## 8. Security Considerations

- Never expose `.env` contents or production secrets.
- Avoid sharing unredacted logs containing credentials or personal information.
- Do not delete Docker volumes as a troubleshooting shortcut.
- Preserve database backups before destructive recovery operations.
- Restrict production environment settings and logs to authorized operators.
