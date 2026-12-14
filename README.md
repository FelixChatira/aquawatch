# AquaWatch

**A Community Water Supply Outage Reporting and Monitoring Platform**

## Overview

AquaWatch is a community-focused web application designed to help residents report water supply outages, view reported incidents, and follow their progress.

The platform provides administrators with tools to manage outage reports, update incident statuses, and communicate progress to the community.

## Problem Statement

Water supply interruptions can leave communities without timely information about outages, affected areas, and restoration progress.

AquaWatch aims to provide a simple, centralized platform where residents can report incidents and access available updates.

## Project Objectives

- Provide a simple way for residents to submit water outage reports.
- Allow community members to view reported incidents.
- Enable administrators to manage reports and publish progress updates.
- Demonstrate the end-to-end Software Development Life Cycle (SDLC) and DevOps practices through a practical application.

## Planned Technologies

- **Backend:** Python and Flask
- **Frontend:** HTML, CSS and Jinja
- **Database:** PostgreSQL
- **Testing:** pytest
- **Version Control:** Git and GitHub
- **CI/CD:** GitHub Actions
- **Containerization:** Docker and Docker Compose

## Project Scope

The initial release will focus on a single community.

Features such as mobile applications, SMS notifications, GPS integration, and municipal system integration are outside the initial scope.

## Project Documentation

- [Requirements](docs/requirements.md)
- [System Architecture](docs/architecture.md)

## Project Status

<text>## Deployment

AquaWatch is containerized and deployed using Docker Compose.
Production images are published to GitHub Container Registry (GHCR)
through GitHub Actions using commit-specific tags.</text>

## Learning Focus

AquaWatch is also a practical DevOps learning project covering:

- Requirements gathering and software planning.
- Application development and testing.
- Git-based collaboration and version control.
- Continuous Integration and Continuous Delivery.
- Docker containerization and orchestration.
- Deployment, monitoring, and maintenance.
