# AquaWatch — Deployment and CI/CD

## 1. Overview

AquaWatch uses GitHub Actions to automate application testing and Docker image publishing.

The application has two deployment environments:

- **Local:** Docker Compose running inside an Alpine Linux virtual machine.
- **Production:** Render hosting the Flask application, with Neon providing PostgreSQL storage.

## 2. Continuous Integration and Delivery

GitHub Actions runs the workflow defined in:

`.github/workflows/ci.yml`

### 2.1 Workflow Trigger

The workflow is triggered when code is pushed to the `main` branch.

### 2.2 Job 1: Test

The `test` job runs on an Ubuntu GitHub-hosted runner.

Its steps are:

1. Check out the repository.
2. Set up Python 3.13.
3. Install dependencies from `requirements.txt`.
4. Start a PostgreSQL 17 service container.
5. Initialize the database schema using `db/init/01-schema.sql`.
6. Run automated tests using pytest.

The PostgreSQL service uses dedicated test credentials and is separate from the production database.

### 2.3 Job 2: Build and Push

The `build-and-push` job depends on the successful completion of the `test` job.

It performs the following tasks:

1. Check out the repository.
2. Set up Docker Buildx.
3. Authenticate with GitHub Container Registry using the GitHub Actions token.
4. Generate Docker image tags.
5. Build the application image.
6. Publish the image to GHCR.

The workflow publishes two tags:

- A commit-specific SHA tag, which identifies the exact source revision.
- `latest`, which identifies the most recently published image.

The commit-specific tag helps identify and reproduce previous application versions.

## 3. Container Registry

AquaWatch images are published to:

`ghcr.io/felixchatira/aquawatch`

GitHub Container Registry stores the published Docker images separately from the source repository.

The image publishing workflow uses `GITHUB_TOKEN` with package write permissions.

## 4. Production Deployment

The production application is hosted on Render.

Render is connected to the GitHub repository and configured to deploy when CI tests pass.

The production deployment process is:

1. A change is pushed to the `main` branch.
2. GitHub Actions runs the CI workflow.
3. Automated tests execute.
4. If the workflow succeeds, the configured image publishing job runs.
5. Render's GitHub integration initiates the production deployment after successful CI tests.
6. The updated application becomes available through its HTTPS endpoint.

Render builds the application from the connected repository using the configured Dockerfile. It is not configured to pull the GHCR image as its deployment source.

## 5. Production Configuration

The following environment variables are configured through Render's environment settings:

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | Neon PostgreSQL connection string |
| `SECRET_KEY` | Flask application secret |
| `PORT` | Port supplied by the hosting platform |

The application uses `DATABASE_URL` for its production database connection.

The database connection uses the Neon pooled endpoint with SSL required.

Production secrets must not be committed to Git or included in the Docker image.

## 6. Local Deployment

The local environment uses Docker Compose to run the application stack.

The stack includes:

- Nginx reverse proxy.
- Gunicorn and Flask application.
- PostgreSQL database.

The local development override allows Docker Compose to build the application image from the local Dockerfile.

Start the application:

```bash
docker compose up -d --build
```

Check the services:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs web
```

Access the local application:

`http://localhost:5000`

## 7. Production Rollback

A previous application version can be redeployed through Render by selecting a specific commit.

The rollback procedure used for AquaWatch was:

1. Identify the previously working commit.
2. Open the Render service deployment history.
3. Select deployment of a specific commit.
4. Supply or select the required commit SHA.
5. Wait for the deployment to complete.
6. Verify that the expected application version is live.
7. Confirm that existing reports remain available.

Application rollback does not automatically reverse database schema changes.

Database recovery must be handled separately when required.

## 8. Deployment Verification

After deployment, verify:

- The Render deployment reports a successful live status.
- The public HTTPS endpoint loads.
- Existing reports are displayed.
- New reports can be submitted.
- Submitted reports remain available after refreshing the page.
- Application logs do not show unexpected errors.

## 9. Important Operational Considerations

- A successful CI workflow does not guarantee that every production dependency is healthy.
- Application deployment and database availability are separate concerns.
- GHCR image publishing and Render source-based deployment are separate workflow outputs.
- Commit-specific image tags make image versions identifiable.
- Production secrets must remain outside source control.
- Database backups should be maintained independently of application deployments.
