# AquaWatch — System Architecture

## 1. Architecture Overview

AquaWatch will use a modular monolithic architecture built with Python and Flask.

The application will combine its backend logic and server-rendered frontend within a single deployable application.

Jinja will be used as the template engine, HTML and CSS will provide the user interface, and PostgreSQL will handle persistent data storage.

## 2. Architectural Components

### 2.1 Frontend

The frontend will be responsible for presenting information and collecting user input.

Technologies:
- HTML
- CSS
- Jinja templates
- Basic JavaScript where necessary

Responsibilities:
- Display outage reports.
- Provide report submission forms.
- Display report details and progress updates.
- Provide administrative pages.

### 2.2 Backend

The backend will be developed using Python and Flask.

Responsibilities:
- Handle incoming HTTP requests.
- Process submitted outage reports.
- Apply application business rules.
- Authenticate administrators.
- Manage report statuses.
- Retrieve and update database records.
- Render HTML templates using Jinja.

### 2.3 Database

PostgreSQL will provide persistent data storage.

The initial data model will include:

- **Users:** Administrator account information.
- **Outage Reports:** Information submitted by residents.
- **Progress Updates:** Updates associated with individual outage reports.

### 2.4 Testing

pytest will be used to automate application tests.

Testing will cover:
- Application routes.
- Report submission and retrieval.
- Administrative authentication.
- Report status updates.
- Input validation and access control.

## 3. Application Request Flow

The application will follow this general request lifecycle:

1. A user accesses a page through a web browser.
2. Flask receives the HTTP request.
3. The appropriate application route processes the request.
4. Business logic validates and processes the information.
5. PostgreSQL is queried or updated when necessary.
6. Flask passes the resulting data to a Jinja template.
7. The generated HTML is returned to the browser.

## 4. Report Status Lifecycle

Outage reports will follow this status progression:

REPORTED → ACKNOWLEDGED → IN PROGRESS → RESOLVED

Administrators will manage status changes and publish progress updates.

## 5. Security Considerations

The application will implement the following security measures:

- Secure password hashing for administrator credentials.
- Authentication for administrative access.
- Authorization checks on administrative operations.
- Server-side validation of submitted information.
- Protection against common web application vulnerabilities.
- Sensitive configuration values will be kept outside source control.

## 6. Deployment Architecture

The initial application will be developed locally.

Docker will be used to package the application, while Docker Compose will coordinate the application and PostgreSQL services during containerized deployment.

GitHub will host the source code and documentation.

GitHub Actions will be used to automate testing and validation through a CI pipeline.

## 7. Architectural Decisions

| Decision | Choice | Reason |
|---|---|---|
| Application architecture | Modular monolith | Simple to develop and maintain |
| Backend framework | Flask | Lightweight Python framework |
| Template engine | Jinja | Server-side HTML rendering |
| Database | PostgreSQL | Relational data storage |
| Testing framework | pytest | Automated Python testing |
| Containerization | Docker | Consistent application packaging |
| Container orchestration | Docker Compose | Manage application services |
| CI platform | GitHub Actions | Automate validation and testing |

## 8. Initial Architectural Constraints

- The application will serve one community initially.
- The frontend and backend will remain part of one application.
- The initial deployment will not use microservices.
- External municipal integrations are excluded.
- The application will prioritize simplicity and the agreed Version 1 requirements.

## 9. Future Considerations

The architecture may evolve if future requirements justify additional capabilities.

Potential future improvements include:
- Automated notifications.
- Interactive outage maps.
- Additional administrative roles.
- Integration with external water service systems.

These improvements are not part of the initial release.
