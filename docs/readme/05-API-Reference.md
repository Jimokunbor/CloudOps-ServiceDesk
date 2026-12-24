# API Reference

## 1. Introduction

I developed the CloudOps ServiceDesk REST API using FastAPI to separate client communication, authentication, ticket management, AI services and operational health reporting. This reference describes the current implementation rather than the intended production architecture.

## 2. API conventions

The API uses HTTP methods, JSON responses, UUID resource identifiers, Pydantic validation and JWT bearer authentication for protected routes. Login uses form-encoded credentials instead of JSON. The local development base URL is `http://127.0.0.1:8000`; the Docker reverse proxy URL is `http://localhost` when the corresponding services are running.

Swagger UI is available at `/docs`, with the generated OpenAPI schema at `/openapi.json`. The 18 application routes below exclude automatically generated documentation routes. Examples use fictional data and do not contain real credentials.

## 3. Application home

`GET /` is public and returns the welcome message, running status, environment, version and debug flag. Environment, version and debug values come from application configuration.

## 4. Authentication API

| Method | Path | Access | Purpose |
| --- | --- | --- | --- |
| POST | `/auth/register` | Public | Create an account |
| POST | `/auth/login` | Public | Obtain an access token |
| GET | `/auth/me` | Authenticated | Retrieve current user |
| GET | `/auth/admin` | Administrator | Verify administrator access |

### 4.1 User registration

The JSON request requires three string fields:

```json
{
  "full_name": "Test User",
  "email": "test@example.com",
  "password": "<test-password>"
}
```

The service hashes the password using Passlib and bcrypt before storing the account. The model defaults to the `user` role and an active account. The response contains `id` and `email`, with HTTP 200 on success. Email is unique at database level, but explicit duplicate-email error handling and email-format validation are not established in the inspected registration code.

### 4.2 User login

Send `application/x-www-form-urlencoded` data with `username` containing the email address and `password` containing the password. The endpoint uses `OAuth2PasswordRequestForm`, not the separate `LoginRequest` schema.

A successful response has the following structure:

```json
{
  "access_token": "<access-token>",
  "token_type": "bearer"
}
```

Invalid credentials return HTTP 401 with `Invalid email or password`. Token expiry and signing algorithm are controlled by application settings.

### 4.3 Protected requests

```text
Authorization: Bearer <access-token>
```

The token validation dependency verifies the signature and configured algorithm, requires `exp` and `sub`, and rejects an empty or invalid subject. The current-user dependency retrieves the user by email. Invalid tokens and missing users return HTTP 401.

### 4.4 Current user response

`GET /auth/me` returns `id`, `full_name`, `email`, `role` and `is_active`. It does not return the password hash.

### 4.5 Administrator access

`GET /auth/admin` uses `require_roles("admin")`. A permitted request returns `message` and `user`; a role mismatch returns HTTP 403.

The role enumeration defines `user`, `technician`, `manager` and `admin`. Defining a role does not automatically grant or restrict access to every endpoint.

## 5. Ticket management API

All ticket routes require a valid authenticated user through a router-level dependency. The following table describes actual additional authorization checks, not a proposed permission policy.

| Method | Path | Current behaviour |
| --- | --- | --- |
| POST | `/tickets/` | Create a ticket for the current user |
| GET | `/tickets/` | Retrieve all tickets |
| GET | `/tickets/my` | Retrieve tickets assigned to the current user |
| GET | `/tickets/my/dashboard` | Count assigned tickets by status |
| GET | `/tickets/{ticket_id}` | Retrieve a ticket by UUID |
| PUT | `/tickets/{ticket_id}` | Update ticket fields |
| POST | `/tickets/{ticket_id}/assign` | Assign a ticket to a technician |
| PATCH | `/tickets/{ticket_id}/status` | Change status as administrator or assignee |
| DELETE | `/tickets/{ticket_id}` | Delete a ticket |

### 5.1 Create a ticket

```json
{
  "title": "Printer not working",
  "description": "The office printer is unavailable.",
  "priority": "Medium"
}
```

Title and description are required strings. Priority is a string defaulting to `Medium`. The service sets `created_by` from the authenticated user's UUID and initializes the status to `New`. Priority is not currently restricted by an enumeration.

### 5.2 Retrieve tickets

The collection endpoint returns all tickets without ownership filtering or pagination in the inspected service. The individual endpoint returns a ticket by UUID or HTTP 404 if it does not exist. The `/my` route filters by `assigned_to`, not `created_by`.

### 5.3 Assigned-ticket dashboard

The dashboard counts tickets assigned to the current user. Its response schema is:

```json
{
  "assigned": 0,
  "in_progress": 0,
  "resolved": 0,
  "closed": 0
}
```

These counts do not represent all tickets across the organisation and do not include a separate count for `New`.

### 5.4 Update a ticket

The PUT request requires `title`, `description`, `priority` and `status`.

```json
{
  "title": "Printer not working",
  "description": "The printer requires investigation.",
  "priority": "Medium",
  "status": "Assigned"
}
```

The service updates these fields directly and returns HTTP 404 for a missing ticket. This route does not currently enforce the dedicated status-transition rules or caller ownership restrictions.

### 5.5 Assign a ticket

```json
{
  "technician_id": "00000000-0000-4000-8000-000000000001"
}
```

The example UUID is fictional and must be replaced with an existing technician UUID when testing. The service verifies that the ticket and target user exist and that the target user has the technician role. It sets `assigned_to` and changes a `New` ticket to `Assigned`. Other existing statuses are preserved. Missing resources return HTTP 404; a target user who is not a technician produces HTTP 400. Caller role restrictions are not currently enforced by this route.

### 5.6 Change ticket status

```json
{
  "status": "In Progress"
}
```

The dedicated PATCH route permits the administrator or assigned user to change the status. The allowed sequence is:

```text
New -> Assigned -> In Progress -> Resolved -> Closed
```

Closed tickets have no outgoing transition. Missing tickets return HTTP 404, unauthorized callers return HTTP 403 and invalid transitions return HTTP 400. This transition enforcement applies to the dedicated status route, not the general PUT route.

### 5.7 Delete a ticket

The DELETE route removes the selected ticket and returns `{"message": "Ticket deleted successfully"}`. Missing tickets return HTTP 404. The inspected implementation does not restrict deletion to a particular role or owner.

### 5.8 Ticket response schema

The explicit `TicketResponse` model used by assignment and status updates contains:

| Field | Type |
| --- | --- |
| `id` | UUID |
| `title` | String |
| `description` | String |
| `status` | TicketStatus enumeration |
| `priority` | String |
| `created_by` | UUID |
| `assigned_to` | UUID or null |
| `created_at` | Datetime |
| `updated_at` | Datetime |

Other ticket retrieval, creation and update handlers return ORM objects without an explicit route response model. Uniform response-model enforcement remains an improvement area.

## 6. Artificial Intelligence API

| Method | Path | Intended purpose |
| --- | --- | --- |
| POST | `/ai/classify` | Construct a classification prompt |
| POST | `/ai/summarize` | Construct a summarization prompt |
| POST | `/ai/priority` | Construct a priority recommendation prompt |

### 6.1 AI request parameters

Each route accepts required string query parameters named `title` and `description`, rather than a JSON request body. The separate `AIRequest` model is defined but is not used by these handlers. No explicit authentication dependency is attached to these routes in the inspected implementation.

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

Pydantic validates required fields, types, UUIDs and ticket status enumeration values where declared. Database column constraints and application request validation are distinct. Explicit length, email-format and priority validation remain improvement areas.

| Code | Current meaning |
| --- | --- |
| 200 | Successful operations, including registration and ticket creation |
| 400 | Invalid technician role or disallowed status transition |
| 401 | Missing or invalid authentication credentials |
| 403 | Administrator or assigned-ticket permission failure |
| 404 | Ticket or technician not found |
| 422 | FastAPI request validation failure |
| 500 | Unhandled server error; not a normal successful response |

The inspected creation routes do not explicitly declare HTTP 201. Application HTTP exceptions generally return a JSON `detail` field; validation errors use FastAPI's validation error structure.

## 10. Automated API validation

The repository contains nine JWT tests in `tests/test_authentication.py` and three health tests in `tests/test_health.py`.

The authentication tests cover token generation, valid payloads, expired tokens, malformed tokens, invalid signatures, missing expiration, missing subject, empty subject and unauthorized signing algorithms. Health tests cover response content, UTC timestamp and expected notification dispatch. The health tests mock Celery dispatch and call the handler directly; they do not establish live broker connectivity or HTTP integration coverage.

GitHub Actions runs the automated test suite before container delivery. The latest verified delivery workflow also includes container security scanning and delivery to GHCR and Amazon ECR. Registry delivery does not establish that the API is deployed to a live production environment.

## 11. Production readiness and security improvements

During the documentation audit, I identified application-level controls that require further implementation and validation before production deployment:

- Remove credential and password-hash logging before further authentication testing.
- Review existing logs and rotate credentials if actual credentials were exposed.
- Enforce account activation checks during authentication and protected requests.
- Apply consistent role and resource-level authorization to ticket operations.
- Enforce status-transition rules across all ticket mutation paths.
- Protect AI routes and establish provider integration and error handling before live use.
- Separate health reporting from notification dispatch and implement meaningful readiness checks.
- Expand automated coverage for registration, login, account status, ticket permissions and AI behaviour.
- Improve request constraints, error handling and explicit response models.

These are outstanding remediation items, not completed security controls. No application source changes were made as part of this documentation revision.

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

Historical entries describe the documentation milestones at the time. The current implementation details and limitations are stated in the preceding sections.

## 15. Document status

Actively maintained. I preserve the verified API implementation and distinguish it from outstanding application security remediation and production deployment requirements.
