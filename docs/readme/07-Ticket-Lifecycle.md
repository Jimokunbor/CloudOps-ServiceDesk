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
| `app/core/ticket_authorization.py` | Centralized ticket authorization |
| `app/api/dependencies.py` | Current authenticated user dependency |
| `app/models/user.py` | User identity and role model |

## 4. Ticket Data Model

I use PostgreSQL and SQLAlchemy to maintain persistent ticket records. UUID identifiers connect each ticket to its creator and, where applicable, its assigned technician.

| Field | Purpose |
| --- | --- |
| `id` | Unique ticket UUID |
| `title` | Short description of the support request |
| `description` | Detailed description of the issue |
| `priority` | Low, Medium, High or Critical; defaults to Medium |
| `status` | Current ticket status enumeration |
| `created_by` | Required reference to the creating user |
| `assigned_to` | Optional reference to the assigned user |
| `created_at` | Creation timestamp |
| `updated_at` | Last update timestamp |

The creator and assignee are separate relationships. Assigning a ticket does not change the identity of the user who created it. An unassigned ticket can have a null `assigned_to` value.

## 5. Current Ticket Workflow

I implemented the controlled ticket lifecycle:

    New -> Assigned -> In Progress -> Resolved -> Closed

### 5.1 New

The authenticated creator submits a new support request.

### 5.2 Assigned

An authorized manager or administrator assigns the request to an
active technician.

### 5.3 In Progress

The assigned technician or management user begins resolution work.

### 5.4 Resolved

The technical work is completed through the dedicated status endpoint.

### 5.5 Closed

The dedicated workflow permits closure from Resolved. Closed tickets
cannot be reassigned or transitioned to another status. Management
editing and administrative deletion remain subject to the authorization
policy. Retention and controlled reopening remain planned.

## 6. Ticket Creation

POST /tickets/ accepts a JSON request containing a title, description
and optional priority.

    {
      "title": "Printer not working",
      "description": "The office printer is unavailable.",
      "priority": "Medium"
    }

I implemented title validation from 1 to 200 characters, description
validation from 1 to 10,000 characters, and priority validation using
Low, Medium, High and Critical.

Unexpected fields are rejected. The server assigns the authenticated
creator and initial New status.

## 7. Ticket Retrieval and Dashboard

### 7.1 All tickets

Users see their own tickets. Technicians see tickets they own or
are assigned. Managers and administrators can view all tickets.

### 7.2 Personal tickets

GET /tickets/my returns authorized tickets created by or assigned
to the caller.

### 7.3 Individual ticket

GET /tickets/{ticket_id} enforces the caller's resource scope.
Missing and inaccessible tickets return HTTP 404.

### 7.4 Personal ticket dashboard

GET /tickets/my/dashboard calculates Assigned, In Progress,
Resolved and Closed totals within the authorized personal collection.
Organization-wide management dashboards remain planned.

## 8. Technician Assignment and Reassignment

Only managers and administrators can assign tickets to active
technicians. Assignment advances New tickets to Assigned.
Resolved and Closed tickets cannot be reassigned.

Assignment history remains planned.

## 9. Status Transition Validation

| Current status | Permitted operation |
| --- | --- |
| New | Dedicated assignment operation |
| Assigned | In Progress |
| In Progress | Resolved |
| Resolved | Closed |
| Closed | None |

Managers, administrators and assigned technicians can perform
authorized transitions. Missing assignments and invalid transitions
are rejected.

## 10. General Update and Deletion

The general editing endpoint updates title, description and priority
under the centralized authorization policy.

Direct status updates, creator modification and assignee modification
through general editing are rejected.

Only administrators can delete tickets. Explicit response schemas
control returned ticket fields.

## 11. Roles and Responsibilities

### 11.1 User

Users create tickets, view their own records and edit their own
New tickets.

### 11.2 Technician

Technicians view tickets they own or are assigned, edit their own
New tickets and assigned tickets, and perform authorized transitions
on assigned tickets.

### 11.3 Manager

Managers view and edit tickets, assign active technicians and
perform valid status transitions.

### 11.4 Administrator

Administrators have comprehensive ticket management permissions,
including deletion, subject to the established workflow rules.

Inactive accounts and unknown roles receive no ticket permissions.

## 12. Current Controls and Remediation Priorities

I implemented centralized RBAC, resource ownership checks,
active-account enforcement, assignment restrictions, workflow
protection, request validation and explicit response models.

Pagination, audit history, retention, transactional concurrency
protection, database consistency and production acceptance remain
further development activities.

## 13. Artificial Intelligence and Background Processing

AI classification, summarization and priority recommendation
require authenticated active technician, manager or administrator
accounts and validated JSON requests.

Provider implementations remain placeholders. Live model inference,
automatic ticket assignment and automatic AI-driven changes are not
established.

Celery and Redis provide the background processing foundation.
Actual email delivery and automatic ticket notifications remain planned.

## 14. Validation and Delivery Status

I locally validated 25 centralized authorization tests, 20 ticket
visibility tests, 32 ticket write security tests and 117 HTTP ticket
security tests.

These 194 ticket tests form part of 299 successful application tests.
The 47 documentation automation tests also passed.

Remote CI/CD validation of the current security changes completed successfully. Production deployment acceptance remains outstanding.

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
| 1.3 | Added centralized ticket authorization, workflow enforcement, API validation and 194 successful local ticket tests. |

## 18. Document Status

Actively maintained. Ticket security and workflow controls have passed local regression validation. Production acceptance remains outstanding.
