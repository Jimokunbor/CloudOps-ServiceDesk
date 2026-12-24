# Ticket Lifecycle

## 1. Introduction

I developed the ticket lifecycle in CloudOps ServiceDesk to provide a structured process for recording, assigning and resolving IT support requests. The workflow establishes a foundation for enterprise Information Technology Service Management (ITSM), with authenticated API access, persistent ticket records and controlled status transitions through a dedicated endpoint.

This document distinguishes the implemented workflow from the additional authorization, automation and operational controls required before production deployment.

## 2. Objectives

- Standardize the processing of support requests.
- Identify the user responsible for creating each ticket.
- Assign support requests to technicians.
- Track progress from creation to closure.
- Provide assigned-ticket summaries.
- Establish consistent status transition rules.
- Prepare the platform for future enterprise ITSM capabilities.

## 3. Source Code Organisation

| File | Responsibility |
| --- | --- |
| `app/api/ticket.py` | Ticket API routes and request handling |
| `app/services/ticket_service.py` | Ticket management operations |
| `app/models/ticket.py` | Persistent ticket model and relationships |
| `app/schemas/ticket.py` | Ticket request and response schemas |
| `app/core/status.py` | Ticket status enumeration |
| `app/core/roles.py` | User role enumeration |
| `app/api/dependencies.py` | Current authenticated user dependency |
| `app/models/user.py` | User identity and role model |

## 4. Ticket Data Model

I use PostgreSQL and SQLAlchemy to maintain persistent ticket records. UUID identifiers connect each ticket to its creator and, where applicable, its assigned technician.

| Field | Purpose |
| --- | --- |
| `id` | Unique ticket UUID |
| `title` | Short description of the support request |
| `description` | Detailed description of the issue |
| `priority` | Priority string, defaulting to Medium |
| `status` | Current ticket status enumeration |
| `created_by` | Required reference to the creating user |
| `assigned_to` | Optional reference to the assigned user |
| `created_at` | Creation timestamp |
| `updated_at` | Last update timestamp |

The creator and assignee are separate relationships. Assigning a ticket does not change the identity of the user who created it. An unassigned ticket can have a null `assigned_to` value.

## 5. Current Ticket Workflow

The dedicated status endpoint implements the following forward-only sequence:

```text
New -> Assigned -> In Progress -> Resolved -> Closed
```

The assignment operation also changes a New ticket to Assigned when a valid technician is selected. The general update endpoint currently permits direct status changes outside this sequence. Therefore, the transition rules are not yet enforced consistently across every write operation.

### 5.1 New

A support request has been created by an authenticated user. Its initial status is New, and it can remain unassigned until a technician is selected.

### 5.2 Assigned

A support request has entered the assignment stage. The assignment endpoint records a technician UUID and advances a New ticket to Assigned. The status value alone does not guarantee that an assignee exists because other update paths can change the status.

### 5.3 In Progress

This status represents active investigation or resolution work. The dedicated status endpoint permits the transition from Assigned to In Progress.

### 5.4 Resolved

This status represents completion of the technical work. The dedicated status endpoint permits the transition from In Progress to Resolved.

### 5.5 Closed

This is the terminal state in the dedicated transition workflow. No further transition is permitted through that endpoint. General updates, reassignment and deletion are not currently prevented solely because a ticket is Closed. Comprehensive closure protection remains outstanding.

## 6. Ticket Creation

The authenticated user submits a title, description and optional priority through `POST /tickets/`.

```json
{
  "title": "Printer not working",
  "description": "The office printer is unavailable.",
  "priority": "Medium"
}
```

The application obtains the creator UUID from the current user dependency, rather than trusting a creator identifier supplied by the client. It initializes the ticket to New and persists the record in the database.

Title and description are required strings. Priority defaults to Medium but is not yet restricted to a defined set of values. Explicit request length validation remains an improvement area.

## 7. Ticket Retrieval and Dashboard

### 7.1 All tickets

`GET /tickets/` retrieves all tickets. The current implementation does not restrict this collection by caller role or ownership and does not provide pagination.

### 7.2 Assigned tickets

`GET /tickets/my` filters records using `assigned_to` and the current user's UUID. It retrieves tickets assigned to that user, not tickets created by that user. A separate creator-based view remains a proposed improvement.

### 7.3 Individual ticket

`GET /tickets/{ticket_id}` retrieves a ticket by UUID. A missing ticket returns HTTP 404. Caller ownership is not currently checked.

### 7.4 Assigned-ticket dashboard

`GET /tickets/my/dashboard` counts tickets assigned to the current user by status.

```json
{
  "assigned": 0,
  "in_progress": 0,
  "resolved": 0,
  "closed": 0
}
```

These illustrative values represent the response structure, not live ticket counts. The dashboard does not include a separate New count or provide an organization-wide management summary.

## 8. Technician Assignment and Reassignment

`POST /tickets/{ticket_id}/assign` accepts a technician UUID. The application checks that the ticket and target user exist and that the target user has the technician role.

The assignment operation sets `assigned_to`. If the ticket is New, its status becomes Assigned. Other existing statuses are preserved. Replacing the assignee is possible, but assignment history and a dedicated reassignment policy are not implemented.

The current endpoint validates the target technician's role, not the caller's authority to assign tickets. Restricting assignment to authorized management roles and checking technician eligibility are outstanding security requirements.

## 9. Status Transition Validation

`PATCH /tickets/{ticket_id}/status` accepts a ticket status enumeration value.

| Current status | Permitted next status |
| --- | --- |
| New | Assigned |
| Assigned | In Progress |
| In Progress | Resolved |
| Resolved | Closed |
| Closed | None |

The caller must be an administrator or the assigned user. The endpoint does not separately require the assigned user to hold the technician role.

A missing ticket returns HTTP 404, an unauthorized caller receives HTTP 403, and a disallowed transition returns HTTP 400. Invalid request data can produce HTTP 422.

## 10. General Update and Deletion

`PUT /tickets/{ticket_id}` requires title, description, priority and status. The service updates these fields directly. It does not currently enforce the dedicated transition rules or caller ownership restrictions.

`DELETE /tickets/{ticket_id}` removes the selected record. It returns a success message or HTTP 404 when the ticket is missing. Role-specific deletion restrictions, retention rules and soft deletion are not implemented in the inspected route.

I intend to consolidate these write operations under a consistent authorization and lifecycle policy before production use.

## 11. Roles and Responsibilities

The application defines four roles: User, Technician, Manager and Administrator. All ticket routes require authentication, but role definitions alone do not enforce a complete permission policy.

### 11.1 User

The intended responsibility is to submit support requests and monitor personally created tickets. The current creation route records the authenticated creator, but creator-only retrieval and modification restrictions are not yet enforced.

### 11.2 Technician

The intended responsibility is to investigate and resolve assigned tickets. Assigned-ticket retrieval, dashboard counts and assignee-based status authorization provide the foundation for this workflow.

### 11.3 Manager

The intended responsibility is to oversee workload, assignment and escalation. The role exists in the enumeration, but dedicated manager ticket permissions and management dashboards remain planned.

### 11.4 Administrator

The dedicated status endpoint allows administrators to perform valid transitions on tickets regardless of assignment. Administrator-only assignment, general editing and deletion are not yet enforced across the ticket API.

## 12. Current Controls and Remediation Priorities

The current implementation provides authenticated ticket access, UUID-based record identification, ticket existence checks, target technician role validation, Pydantic request validation and dedicated status transition checks.

Before production deployment, I need to:

- Enforce creator, assignee and management permissions consistently across ticket routes.
- Prevent general updates from bypassing status transition rules.
- Restrict assignment, reassignment and deletion to authorized roles.
- Enforce closure protection and define reopening rules.
- Reject inactive accounts through the authentication dependency.
- Introduce explicit priority and request length validation.
- Standardize ticket response schemas and introduce pagination.
- Record assignment changes, status changes and administrative actions in an audit history.

These are identified implementation gaps, not completed security controls. Authentication-specific remediation, including removal of credential logging, is documented separately in the Authentication document.

## 13. Artificial Intelligence and Background Processing

I introduced an AI service layer with classification, summarization and priority recommendation endpoints. Prompt construction, provider selection and response structures establish the integration foundation.

The current provider implementations return placeholder responses rather than performing external model inference. AI routes are separate from ticket creation and assignment; automatic AI routing and priority changes are not established. Authentication and appropriate handling of ticket data must be addressed before external AI integration.

Celery and Redis provide the background processing foundation. The existing notification task logs a message and returns a processing confirmation. Actual email delivery and automatic ticket lifecycle notifications remain future enhancements.

## 14. Validation and Delivery Status

The current GitHub Actions workflow runs application compilation and the automated test suite before container delivery. The inspected suite contains authentication and health tests, not dedicated ticket lifecycle regression tests.

The container delivery workflow builds and scans the application image and delivers it to GitHub Container Registry and Amazon ECR using AWS OIDC authentication. This delivery milestone does not independently establish ticket authorization correctness or live production deployment.

Dedicated ticket tests remain necessary for creation, retrieval, assignment, role restrictions, ownership, valid and invalid transitions, closure protection and dashboard calculations. This documentation revision does not introduce new tests or modify the application.

## 15. Enterprise Workflow Roadmap

The proposed enterprise workflow extends the existing lifecycle with acknowledgement, waiting states and controlled reopening.

```text
New -> Assigned -> Acknowledged -> In Progress -> Resolved -> Closed
                              In Progress -> Pending Customer
                              In Progress -> Pending Vendor
                              Closed -> Reopened
```

This is a conceptual roadmap, not an implemented transition map. Return paths from waiting states and reopening permissions must be defined before implementation.

Planned improvements include:

- Service Level Agreement (SLA) tracking and escalation.
- Priority-based routing and workload management.
- Assignment history, internal notes and activity timelines.
- Email notifications and controlled ticket reopening.
- Security audit logging and retention policies.
- AI-assisted routing, resolution suggestions and knowledge recommendations.
- Dedicated incident management and reporting capabilities.

## 16. Related Documentation

- [Project Overview](01-Project-Overview.md)
- [System Architecture](03-System-Architecture.md)
- [API Reference](05-API-Reference.md)
- [Authentication](06-Authentication.md)
- [Database Design](08-Database-Design.md)
- [Security](09-Security.md)
- [DevOps](10-DevOps.md)
- [AI Integration](14-AI-Integration.md)
- [Screenshots](19-Screenshots.md)

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Ticket workflow declarations

| Enum | Member | Declared value |
| --- | --- | --- |
| TicketStatus | NEW | New |
| TicketStatus | ASSIGNED | Assigned |
| TicketStatus | IN_PROGRESS | In Progress |
| TicketStatus | RESOLVED | Resolved |
| TicketStatus | CLOSED | Closed |

| Method | Declared path | Handler | Source |
| --- | --- | --- | --- |
| POST | /tickets/ | create_new_ticket | app/api/ticket.py |
| GET | /tickets/ | read_all_tickets | app/api/ticket.py |
| GET | /tickets/my | read_my_tickets | app/api/ticket.py |
| GET | /tickets/my/dashboard | read_dashboard_summary | app/api/ticket.py |
| GET | /tickets/{ticket_id} | read_ticket | app/api/ticket.py |
| PUT | /tickets/{ticket_id} | edit_ticket | app/api/ticket.py |
| POST | /tickets/{ticket_id}/assign | assign_ticket_to_technician | app/api/ticket.py |
| PATCH | /tickets/{ticket_id}/status | change_ticket_status | app/api/ticket.py |
| DELETE | /tickets/{ticket_id} | remove_ticket | app/api/ticket.py |

Declared statuses are not proof that every workflow transition has been validated.

<!-- END GENERATED: documentation-sync -->

## 17. Revision History

| Version | Description |
| --- | --- |
| 1.0 | Initial ticket lifecycle documentation created. |
| 1.1 | Added role-based responsibilities, workflow validation, Artificial Intelligence integration and expanded enterprise workflow planning. |
| 1.2 | Reconstructed the lifecycle documentation to reflect current API behaviour, data relationships, authorization limitations, AI integration status and delivery validation scope. |

## 18. Document Status

Actively maintained. The ticket management foundation is implemented. Comprehensive authorization, workflow enforcement, dedicated regression testing and production readiness remain outstanding.
