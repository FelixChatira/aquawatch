# AquaWatch — Software Requirements Specification

## 1. Introduction

### 1.1 Purpose

This document defines the functional and non-functional requirements for AquaWatch, a community water supply outage reporting and monitoring platform.

It establishes the initial scope and expected behaviour of the application and serves as a reference during development, testing, and deployment.

### 1.2 Project Scope

AquaWatch will initially serve a single community.

The platform will allow residents to submit water outage reports and view reported incidents. Administrators will manage reports, update their statuses, and publish progress updates.

### 1.3 Intended Users

- **Residents:** Community members who submit and view outage reports.
- **Administrators:** Authorized users responsible for managing reports and publishing updates.

## 2. Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | Residents shall be able to submit water outage reports. |
| FR-02 | Residents shall be able to view submitted outage reports. |
| FR-03 | Residents shall be able to view individual outage details. |
| FR-04 | Administrators shall be able to authenticate securely. |
| FR-05 | Administrators shall be able to view and manage outage reports. |
| FR-06 | Administrators shall be able to update report statuses. |
| FR-07 | Administrators shall be able to publish progress updates on reports. |

## 3. Non-Functional Requirements

| ID | Requirement |
|---|---|
| NFR-01 | The user interface shall be responsive on desktop and mobile browsers. |
| NFR-02 | User passwords shall be stored using secure password hashing. |
| NFR-03 | User input shall be validated before processing. |
| NFR-04 | Administrative functions shall require authentication and appropriate authorization. |
| NFR-05 | The application shall be maintainable, modular, and testable. |
| NFR-06 | The application shall support containerized deployment using Docker. |

## 4. Report Status Lifecycle

An outage report shall move through the following statuses:

1. REPORTED
2. ACKNOWLEDGED
3. IN PROGRESS
4. RESOLVED

Administrators shall be responsible for updating report statuses.

## 5. Out of Scope

The initial release will not include:

- Native Android or iOS applications.
- SMS or automated messaging notifications.
- GPS-based location tracking or interactive maps.
- Integration with municipal water management systems.
- Automated verification of reported outages.

## 6. Assumptions and Constraints

- The initial deployment will serve one community.
- Residents will access the platform through a web browser.
- Administrators will manage reports through a protected administrative interface.
- The application will use Flask and Jinja for its web application layer.
- PostgreSQL will be used for persistent data storage.

## 7. Acceptance Criteria

The initial release will be considered functionally complete when:

- A resident can submit an outage report.
- A resident can view submitted reports and their details.
- An administrator can log in.
- An administrator can update report statuses.
- An administrator can publish progress updates.
- Unauthorized users cannot access administrative functions.
- The core application functionality passes its automated tests.
