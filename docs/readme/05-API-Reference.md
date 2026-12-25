# API Reference

## 1. Introduction

I developed the CloudOps ServiceDesk REST API using FastAPI to separate client communication, authentication, ticket management, AI services and operational health reporting. This reference describes the current implementation rather than the intended production architecture.

## 2. API conventions

The API uses HTTP methods, JSON responses, UUID resource identifiers, Pydantic validation and JWT bearer authentication for protected routes. Login uses form-encoded credentials instead of JSON. The local development base URL is `http://127.0.0.1:8000`; the Docker reverse proxy URL is `http://localhost` when the corresponding services are running.

Swagger UI is available at `/docs`, with the generated OpenAPI schema at `/openapi.json`. The 18 application routes below exclude automatically generated documentation routes. Examples use fictional data and do not contain real credentials.

## 3. Application home

`GET /` is public and returns the welcome message, running status, environment, version and debug flag. Environment, version and debug values come from application configuration.

## 4. Authentication API

| Method | Path | Access |
| --- | --- | --- |
| POST | /auth/register | Public |
| POST | /auth/login | Public |
| GET | /auth/me | Authenticated active account |
| GET | /auth/admin | Active administrator |

### 4.1 User registration

Registration accepts a JSON request:

    {
      "full_name": "Test User",
      "email": "test@example.com",
      "password": "<test-password>"
    }

I implemented full name validation from 1 to 100 characters,
email format validation with a maximum length of 255 characters,
and a minimum password length of 15 characters.

The existing bcrypt implementation supports a maximum of 72 UTF-8
password bytes. Unexpected request fields are rejected.

The server assigns the standard user role, hashes the password and
returns the user ID and email with HTTP 200.

Duplicate email conflicts return HTTP 409. Database conflicts trigger
transaction rollback. Authentication validation responses exclude
submitted credentials.

### 4.2 User login

Login uses application/x-www-form-urlencoded data with username
containing the email address and password containing the password.

Successful authentication returns:

    {
      "access_token": "<access-token>",
      "token_type": "bearer"
    }

Invalid credentials and inactive accounts return HTTP 401.
Login rejects unsupported password byte lengths and supports
normalized email lookup while preserving existing exact addresses.

### 4.3 Protected requests

Clients supply the following authorization header:

    Authorization: Bearer <access-token>

The current-user dependency validates the JWT signature, algorithm,
expiration and subject, then retrieves an active account.

### 4.4 Current user response

GET /auth/me returns id, full_name, email, role and is_active.
Password hashes are excluded.

### 4.5 Administrator access

GET /auth/admin requires an active administrator account.
Unauthorized roles receive HTTP 403.

## 5. Ticket management API

All nine ticket routes require authentication and enforce the
centralized role and resource authorization policy.

| Method | Path | Access and operation |
| --- | --- | --- |
| POST | /tickets/ | Authorized active users create tickets |
| GET | /tickets/ | Retrieve tickets within the caller's scope |
| GET | /tickets/my | Retrieve authorized personal tickets |
| GET | /tickets/my/dashboard | Authorized personal status counts |
| GET | /tickets/{ticket_id} | Retrieve an authorized ticket |
| PUT | /tickets/{ticket_id} | Update according to role and ownership |
| POST | /tickets/{ticket_id}/assign | Manager or administrator |
| PATCH | /tickets/{ticket_id}/status | Assigned technician, manager or administrator |
| DELETE | /tickets/{ticket_id} | Administrator only |

### 5.1 Create a ticket

    {
      "title": "Printer not working",
      "description": "The office printer is unavailable.",
      "priority": "Medium"
    }

Titles must contain 1 to 200 characters and descriptions 1 to
10,000 characters. Priority accepts Low, Medium, High and Critical.
Medium is the default.

The server assigns the authenticated creator and New status.
Unexpected fields are rejected.

### 5.2 Retrieve tickets

Users retrieve their own records. Technicians retrieve records they
own or are assigned. Managers and administrators may retrieve all
tickets.

The personal endpoint returns authorized tickets created by or
assigned to the caller. Missing and inaccessible individual
tickets return HTTP 404. Pagination remains planned.

### 5.3 Personal ticket dashboard

    {
      "assigned": 0,
      "in_progress": 0,
      "resolved": 0,
      "closed": 0
    }

The dashboard counts statuses within the authorized personal
collection. These illustrative values are not live ticket counts.

### 5.4 Update a ticket

    {
      "title": "Printer not working",
      "description": "The printer requires investigation.",
      "priority": "High"
    }

The PUT endpoint requires title, description and priority.

Users can edit their own New tickets. Technicians can edit their
own New tickets and assigned tickets. Managers and administrators
can edit tickets under the centralized authorization policy.

Status, creator and assignee cannot be changed through general editing.

### 5.5 Assign a ticket

    {
      "technician_id": "00000000-0000-4000-8000-000000000001"
    }

The UUID is fictional. Only managers and administrators can assign
tickets to active technicians.

New tickets become Assigned. Resolved and Closed tickets cannot
be reassigned.

### 5.6 Change ticket status

    {
      "status": "In Progress"
    }

The permitted lifecycle is:

    New -> Assigned -> In Progress -> Resolved -> Closed

The first transition occurs through assignment. Subsequent
transitions occur through the dedicated status endpoint.

Assigned technicians, managers and administrators can perform
authorized transitions. Missing assignments and invalid transitions
are rejected.

### 5.7 Delete a ticket

Only administrators can delete tickets.

Successful deletion returns:

    {"message": "Ticket deleted successfully"}

### 5.8 Ticket response schema

The TicketResponse model controls ticket creation, retrieval,
editing, assignment and status responses.

| Field | Type |
| --- | --- |
| id | UUID |
| title | String |
| description | String |
| status | TicketStatus enumeration |
| priority | String |
| created_by | UUID |
| assigned_to | UUID or null |
| created_at | Datetime |
| updated_at | Datetime |

Collection endpoints return lists of TicketResponse objects.
Dashboard and deletion endpoints use their corresponding
explicit response schemas.

## 6. Artificial Intelligence API

| Method | Path | Intended purpose |
| --- | --- | --- |
| POST | `/ai/classify` | Construct a classification prompt |
| POST | `/ai/summarize` | Construct a summarization prompt |
| POST | `/ai/priority` | Construct a priority recommendation prompt |

### 6.1 AI request parameters

All three AI endpoints require authenticated active technician,
manager or administrator accounts.

Requests use the AITicketRequest JSON body:

    {
      "title": "Printer unavailable",
      "description": "The printer is not responding."
    }

Titles permit 1 to 200 characters and descriptions 1 to 10,000
characters. Unexpected fields and empty values are rejected.

The providers remain placeholders; live inference is not established.

### 6.2 AI response and provider status

The service returns an `AIResponse` containing `provider`, `model`, `response` and `success`. With the current default configuration, the response is:

```json
{
  "provider": "openai",
  "model": "gpt-4.1-mini",
  "response": "OpenAI integration will be implemented in a later milestone.",
  "success": true
}
```

The provider abstraction and selection logic are implemented. OpenAI, Azure OpenAI, Ollama and AWS Bedrock provider classes currently return placeholder strings. The configured model and success flag do not demonstrate a successful external AI inference request. Exception classes exist, but comprehensive provider error handling is not established.

## 7. Health API

`GET /health/` is public. It dispatches `send_notification.delay("Health endpoint checked successfully.")` before returning a response.

```json
{
  "status": "healthy",
  "application": "CloudOps ServiceDesk",
  "version": "1.0.0",
  "environment": "development",
  "timestamp": "2026-08-18T15:40:00+00:00"
}
```

The timestamp is generated in UTC. The application name, version and environment in this handler are currently hardcoded. The endpoint does not independently verify database readiness or worker availability, and broker dispatch failure may prevent a successful response. It should not be described as a comprehensive production readiness probe.

## 8. Background processing

I introduced Celery and Redis to separate background processing from synchronous application work. The registered `send_notification` task logs the supplied message and returns a processing confirmation. It does not currently deliver email, SMS or external notifications. Task dispatch and worker execution are separate operations.

## 9. Request validation and HTTP responses

I implemented reusable Pydantic request validation, including
required fields, lengths, email format, password restrictions,
UUIDs, priority values and status enumerations.

| Code | Meaning |
| --- | --- |
| 200 | Successful operation |
| 400 | Invalid assignment or status transition |
| 401 | Invalid or missing authentication, or inactive account |
| 403 | Insufficient permissions |
| 404 | Missing or inaccessible resource |
| 409 | Registration conflict |
| 422 | Invalid request data |
| 500 | Internal operation failure |

Authentication validation errors return controlled messages
without submitted credential values.

## 10. Automated API validation

I locally validated 299 application regression tests, comprising
9 JWT tests, 3 health tests, 3 secure logging tests, 8 account
security tests, 28 registration and login security tests,
194 ticket security tests and 54 AI HTTP security tests.

The 47 documentation automation tests also passed.

The tests cover isolated HTTP requests, controlled database
fixtures, role restrictions, request validation, workflow enforcement
and mocked AI provider execution.

GitHub Actions runs application validation before eligible
container delivery. Remote validation of the current security changes completed successfully in GitHub Actions CI/CD Run 21.

## 11. Production readiness and security improvements

The current remediation has implemented secure authentication
logging, active-account enforcement, centralized authorization,
ticket workflow protection, registration validation, AI access
control and explicit ticket response models.

Further activities include database consistency, health readiness,
rate limiting, account lifecycle management, operational audit
history, live AI provider integration and production acceptance.

Local validation does not establish a production deployment.

## 12. Future API expansion

Planned extensions include user administration, reporting, notifications, attachments, audit logging, asset management, knowledge base and advanced analytics. The existing assigned-ticket dashboard is already implemented; broader administrative reporting remains a future extension.

## 13. Related documentation

- [System Architecture](03-System-Architecture.md)
- [Authentication](06-Authentication.md)
- [Ticket Lifecycle](07-Ticket-Lifecycle.md)
- [Database Design](08-Database-Design.md)
- [Security](09-Security.md)
- [DevOps](10-DevOps.md)
- [AI Integration](14-AI-Integration.md)
- [Project Status](15-Project-Status.md)
- [Implementation Evidence](19-Screenshots.md)

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### API declarations

| Method | Declared path | Handler | Source |
| --- | --- | --- | --- |
| POST | /ai/classify | classify_ticket | app/api/ai.py |
| POST | /ai/summarize | summarize_ticket | app/api/ai.py |
| POST | /ai/priority | recommend_priority | app/api/ai.py |
| POST | /auth/register | register | app/api/auth.py |
| POST | /auth/login | login | app/api/auth.py |
| GET | /auth/me | get_me | app/api/auth.py |
| GET | /auth/admin | admin_only | app/api/auth.py |
| GET | /health/ | health_check | app/api/health.py |
| POST | /tickets/ | create_new_ticket | app/api/ticket.py |
| GET | /tickets/ | read_all_tickets | app/api/ticket.py |
| GET | /tickets/my | read_my_tickets | app/api/ticket.py |
| GET | /tickets/my/dashboard | read_dashboard_summary | app/api/ticket.py |
| GET | /tickets/{ticket_id} | read_ticket | app/api/ticket.py |
| PUT | /tickets/{ticket_id} | edit_ticket | app/api/ticket.py |
| POST | /tickets/{ticket_id}/assign | assign_ticket_to_technician | app/api/ticket.py |
| PATCH | /tickets/{ticket_id}/status | change_ticket_status | app/api/ticket.py |
| DELETE | /tickets/{ticket_id} | remove_ticket | app/api/ticket.py |
| GET | / | home | app/main.py |

This inventory represents static route declarations. Runtime OpenAPI validation remains a separate activity.

<!-- END GENERATED: documentation-sync -->

## 14. Revision history

| Version | Description |
| --- | --- |
| 1.0 | Initial API Reference documentation created. |
| 1.1 | Authentication and Ticket Management APIs documented. |
| 1.2 | Health API documented and enterprise monitoring endpoints added. |
| 1.3 | Added Docker Health Checks, Structured Logging, Environment Separation, Redis Integration and Celery Background Processing. |
| 1.4 | Added the Artificial Intelligence API, AI provider abstraction, ticket classification, ticket summarization and priority recommendation endpoints. |
| 1.5 | Added Terraform Infrastructure as Code foundation and AWS CLI integration to the enterprise platform documentation. |
| 1.6 | Reconstructed the reference against the current source, clarified permissions and schemas, documented testing and delivery, and recorded outstanding production-readiness improvements. |

| 1.7 | Added validated authentication, registration, ticket and AI API contracts and expanded regression coverage. |

Historical entries describe the documentation milestones at the time. The current implementation details and limitations are stated in the preceding sections.

## 15. Document status

Actively maintained. The current API security improvements have passed local regression validation. Remote delivery has been validated. Production acceptance remains outstanding.
