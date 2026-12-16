# AquaWatch — Software Requirements Specification

**Document version:** 1.0
**Project status:** Initial release deployed

## 1. Introduction

### 1.1 Purpose

This document defines the implemented functional and non-functional requirements of AquaWatch, a community water supply outage reporting platform.

It provides a reference for the application's scope, expected behaviour, testing and operational requirements.

### 1.2 Project Scope

AquaWatch allows community members to submit water outage reports and view previously submitted reports through a web browser.

The initial release focuses on core reporting functionality and a simple, responsive interface.

Administrative report management, status tracking and progress updates are not included in the current release.

### 1.3 Intended Users

- **Residents:** Submit water outage reports and view reports submitted by the community.
- **Application operators:** Maintain the application, infrastructure, database and deployment environment.

## 2. Functional Requirements

| ID | Requirement | Status |
|---|---|---|
| FR-01 | Residents shall be able to submit water outage reports. | Implemented |
| FR-02 | Residents shall be able to view submitted reports on the homepage. | Implemented |
| FR-03 | The application shall require a location and description when submitting a report. | Implemented |
| FR-04 | Submitted reports shall be stored persistently in PostgreSQL. | Implemented |
| FR-05 | The application shall display feedback following successful report submission. | Implemented |

## 3. Non-Functional Requirements

| ID | Requirement | Status |
|---|---|---|
| NFR-01 | The interface shall support desktop and mobile browsers. | Implemented |
| NFR-02 | The application shall use PostgreSQL for persistent storage. | Implemented |
| NFR-03 | The application shall support containerized deployment using Docker. | Implemented |
| NFR-04 | The application shall be testable using automated pytest tests. | Implemented |
| NFR-05 | Sensitive configuration shall be supplied through environment variables rather than hardcoded credentials. | Implemented |
| NFR-06 | The production application shall be accessible over HTTPS. | Implemented |
| NFR-07 | The application shall support automated CI/CD workflows. | Implemented |

## 4. Application Data

The initial database schema contains the following report fields:

- **ID:** Unique report identifier.
- **Location:** Location associated with the reported outage.
- **Description:** Description supplied by the resident.

The current release does not implement report status tracking or progress-update records.

## 5. Out of Scope

The following capabilities are not included in the initial release:

- Administrator authentication and protected administrative pages.
- Administrative report management.
- Report status changes and lifecycle tracking.
- Progress updates associated with individual reports.
- Native Android or iOS applications.
- SMS or automated messaging notifications.
- GPS-based location tracking or interactive maps.
- Integration with municipal water management systems.
- Automated verification of reported outages.

## 6. Assumptions and Constraints

- Residents access the platform through a web browser.
- The application initially serves a single community.
- Flask and Jinja provide the application and presentation layers.
- PostgreSQL provides persistent data storage.
- Docker and Docker Compose support local containerized operation.
- The production application is hosted on Render.
- Neon provides the production PostgreSQL database.
- GitHub Actions automates testing and deployment workflows.

## 7. Acceptance Criteria

The initial release is considered functionally complete when:

1. A resident can submit a report with a location and description.
2. The application rejects submissions with missing required fields.
3. Submitted reports appear on the homepage.
4. Submitted reports remain available after the application is restarted or the page is refreshed.
5. Automated application tests pass.
6. The application can be deployed and accessed through its production HTTPS endpoint.

## 8. Future Considerations

Potential future enhancements include:

- Administrator authentication and authorization.
- Report status tracking.
- Progress updates and incident history.
- Individual report detail pages.
- Automated notifications.
- Interactive outage maps.
- Integration with external water service systems.

These capabilities require additional requirements and implementation work before they can be considered part of the application
