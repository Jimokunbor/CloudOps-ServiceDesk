# Software Requirements Specification (SRS)

# CloudOps ServiceDesk

Version: 1.0.0

Author: Okunbor James Ehigiamusoe

Status: Active Development

---

# 1. Introduction

## 1.1 Purpose

This Software Requirements Specification (SRS) defines the functional, non-functional, technical, and business requirements for CloudOps ServiceDesk.

The document serves as the primary reference for the design, implementation, testing, deployment, maintenance, and future enhancement of the platform throughout its software development lifecycle.

It establishes a common understanding of the system's expected behaviour, architecture, quality standards, and long-term objectives while providing a foundation for future development and project maintenance.

---

## 1.2 Project Scope

CloudOps ServiceDesk is an enterprise-style Information Technology Service Management (ITSM) platform developed to simulate the operational environment of a modern enterprise service desk.

The application enables users to submit IT support requests, technicians to manage assigned incidents, and administrators to oversee users, system operations, and platform configuration.

Beyond delivering service management functionality, the project demonstrates enterprise software engineering practices including secure authentication, RESTful API development, relational database management, Infrastructure as Code (IaC), DevOps automation, containerization, orchestration, monitoring, and cloud deployment.

The project also serves as a professional engineering portfolio demonstrating the complete software delivery lifecycle expected within enterprise cloud environments.

---

## 1.3 Intended Audience

This document is intended for:

- Software Developers
- Backend Engineers
- Cloud Engineers
- DevOps Engineers
- Platform Engineers
- Site Reliability Engineers (SREs)
- System Administrators
- Technical Reviewers
- Project Supervisors
- Technical Recruiters
- Future Project Contributors

---

## 1.4 Document Structure

This Software Requirements Specification is organised into the following sections:

- Introduction
- Functional Requirements
- Non-Functional Requirements
- User Roles
- Enterprise Roadmap
- Technology Constraints
- Success Criteria
- Document Maintenance

Each section defines a specific aspect of the platform to ensure development remains aligned with the project's architectural goals, enterprise roadmap, and software engineering standards.

---

## 1.5 Definitions, Acronyms and Abbreviations

| Term | Description |
|------|-------------|
| API | Application Programming Interface |
| CI/CD | Continuous Integration and Continuous Deployment |
| DevOps | Development and Operations |
| IaC | Infrastructure as Code |
| ITSM | Information Technology Service Management |
| JWT | JSON Web Token |
| ORM | Object Relational Mapping |
| RBAC | Role-Based Access Control |
| REST | Representational State Transfer |
| SLA | Service Level Agreement |
| SRE | Site Reliability Engineering |
| VPC | Virtual Private Cloud |

---

## 1.6 References

This specification should be read together with the following project documentation.

- docs/PROJECT_OVERVIEW.md
- docs/readme/
- OpenAPI (Swagger) Documentation
- GitHub Repository
- Project Roadmap

---

# 2. Functional Requirements

This section defines the business functionality provided by CloudOps ServiceDesk. Each requirement has a unique identifier to improve traceability throughout development, testing, deployment, and future maintenance.

---

## 2.1 Authentication

### Purpose

The authentication module provides secure identity verification before allowing access to protected resources within the platform.

### Current Capabilities

**AUTH-001**

The system shall allow new users to register an account.

**AUTH-002**

The system shall securely authenticate registered users.

**AUTH-003**

The system shall hash user passwords before storing them.

**AUTH-004**

The system shall generate JWT access tokens after successful authentication.

**AUTH-005**

The system shall support OAuth2 Password Flow.

**AUTH-006**

The system shall protect secured API endpoints.

**AUTH-007**

The system shall return the authenticated user's profile information.

### Enterprise Roadmap

The authentication module will later support:

- Password Reset
- Refresh Tokens
- Multi-Factor Authentication (MFA)
- Single Sign-On (SSO)
- Password Expiration
- Login History
- Security Audit Logging

---

## 2.2 User Management

### Purpose

The user management module controls user accounts, permissions, and access across the platform.

### Current Capabilities

**USER-001**

The system shall create user accounts.

**USER-002**

The system shall assign application roles.

**USER-003**

The system shall enforce Role-Based Access Control (RBAC).

### Enterprise Roadmap

Future enhancements include:

- User Profiles
- Profile Editing
- Password Change
- User Activation
- User Deactivation
- Department Assignment
- User Search
- Last Login Tracking

---

## 2.3 Ticket Management

### Purpose

Ticket management is the primary business function of CloudOps ServiceDesk. It enables users to submit requests while technicians and administrators manage the complete incident lifecycle.

### Current Capabilities

**TICKET-001**

The system shall create tickets.

**TICKET-002**

The system shall retrieve tickets.

**TICKET-003**

The system shall update tickets.

**TICKET-004**

The system shall delete tickets.

**TICKET-005**

The system shall assign tickets to technicians.

**TICKET-006**

The system shall update ticket status.

**TICKET-007**

The system shall display tickets assigned to the authenticated technician.

**TICKET-008**

The system shall display technician dashboard statistics.

### Enterprise Roadmap

Future functionality will include:

- Ticket Categories
- Priority Levels
- Due Dates
- SLA Management
- Attachments
- Ticket Tags
- Escalation Rules
- Ticket Merge
- Ticket Archive
- Ticket Reopening

---

## 2.4 Ticket Workflow

### Purpose

The workflow module controls how support tickets progress through predefined lifecycle stages.

### Current Workflow

```text
New
↓
Assigned
↓
In Progress
↓
Resolved
↓
Closed
```

### Future Enterprise Workflow

```text
New
↓
Assigned
↓
Acknowledged
↓
In Progress
↓
Pending Customer
↓
Pending Vendor
↓
Resolved
↓
Closed
↑
Reopened
```

### Requirements

**WORKFLOW-001**

The system shall enforce valid workflow transitions.

**WORKFLOW-002**

The system shall reject invalid workflow transitions.

---

## 2.5 Dashboard and Reporting

### Purpose

Dashboards provide operational insight into users, tickets, technicians, and platform activity.

### Current Capabilities

**DASH-001**

The system shall display assigned tickets.

**DASH-002**

The system shall display dashboard statistics.

### Enterprise Roadmap

Future dashboards will include:

Administrator

- User Statistics
- Ticket Statistics
- Critical Incidents
- Resolution Metrics

Technician

- Assigned Tickets
- Due Today
- Pending Work
- Daily Performance

End User

- My Open Tickets
- My Closed Tickets
- Recent Activity

---

## 2.6 Search and Reporting

### Purpose

Search and reporting features improve operational visibility and data analysis.

### Future Requirements

**REPORT-001**

Search tickets by title.

**REPORT-002**

Search tickets by status.

**REPORT-003**

Search tickets by priority.

**REPORT-004**

Generate technician reports.

**REPORT-005**

Generate SLA reports.

**REPORT-006**

Generate management reports.

---

# 3. Non-Functional Requirements

## Security

The platform shall:

- Protect user credentials using secure password hashing.
- Authenticate users using JWT.
- Enforce Role-Based Access Control.
- Protect sensitive configuration using environment variables.
- Follow the Principle of Least Privilege.

---

## Performance

The application shall provide responsive API performance under normal operating conditions.

---

## Scalability

The application shall support horizontal scaling through containerized deployment.

---

## Reliability

The platform shall provide reliable operation with consistent database integrity.

---

## Availability

The application shall support highly available deployment within a cloud environment.

---

## Maintainability

The source code shall follow modular architecture, clean coding principles, version control best practices, and comprehensive documentation.

---

## Observability

The application shall support:

- Logging
- Monitoring
- Metrics Collection
- Health Checks
- Alerting

---

# 4. User Roles

## Guest

- Register
- Login

---

## End User

- Create Tickets
- View Own Tickets
- Update Own Tickets
- Close Own Tickets

---

## Technician

- View Assigned Tickets
- Update Ticket Status
- Resolve Tickets

---

## IT Manager

- Assign Tickets
- Reassign Tickets
- View Operational Reports

---

## Administrator

- Manage Users
- Manage Roles
- Manage Platform Configuration
- View System Reports
- Delete Tickets

---

# 5. Enterprise Roadmap

The enterprise roadmap includes the following implemented and planned technologies and capabilities. Current implementation status is maintained in the [engineering roadmap](readme/16-Roadmap.md).

- Terraform
- Ansible
- Docker Compose
- Kubernetes
- GitHub Actions
- Prometheus
- Grafana
- Loki
- Redis
- Celery
- Amazon S3
- Amazon EC2
- Amazon VPC
- Application Load Balancer
- Nginx
- Audit Logs
- Email Notifications
- Knowledge Base
- Asset Management
- Incident Management
- Change Management


## Platform Engineering Requirements

I maintain the following platform engineering requirements to align the original project roadmap with practical Kubernetes, DevOps, GitOps, observability and reliability engineering objectives.

Each requirement is linked to a registered implementation stage in the [project metadata](metadata/project.json) and the [engineering roadmap](readme/16-Roadmap.md).

Implementation status is maintained in the project metadata. The requirements below define planned acceptance criteria and do not establish that the capabilities are already implemented.

| Identifier | Engineering requirement | Roadmap phases |
| --- | --- | --- |
| PLT-001 | Kubernetes Foundations | 7 |
| PLT-002 | CloudOps ServiceDesk Kubernetes Deployment | 7 |
| PLT-003 | Kubernetes Reliability and Scalability | 7, 10 |
| PLT-004 | Kubernetes Security and Policy Controls | 7, 10 |
| PLT-005 | Helm Packaging and Release Management | 7 |
| PLT-006 | Argo CD and GitOps | 7 |
| PLT-007 | Observability and Monitoring | 8 |
| PLT-008 | Site Reliability Engineering | 10, 13 |
| PLT-009 | Advanced Platform Engineering | 7, 9, 10, 13 |

### Platform Engineering Acceptance Criteria

#### PLT-001 - Kubernetes Foundations

- Local cluster topology documented.
- Required Kubernetes tools operational.
- Cluster nodes healthy.
- Basic workload and internal DNS validated.

**Validation status:** Validated for local development.

All four acceptance criteria were satisfied through Kind cluster
provisioning, Calico integration, workload deployment, cross-node
communication and internal DNS testing. Additional persistent storage,
automatic pod replacement and resource cleanup validation also passed.

Implementation evidence: Figures 183-185 in the
[Technical Evidence Register](readme/19-Screenshots.md).

Remote repository CI/CD validation for source commit `d1c8296`
passed successfully. Kubernetes-specific automated CI testing and
production deployment acceptance remain separate activities.

#### PLT-002 - CloudOps ServiceDesk Kubernetes Deployment

- Application workloads healthy.
- Application and database connectivity verified.
- Database persistence and migration execution verified.
- Sensitive configuration excluded from version control.

**Local acceptance status:** Validated on a three-node Kind
development cluster on 29 December 2026.

All four acceptance criteria were satisfied. Six operational workloads
were healthy, database migrations and persistent storage were validated,
application authentication and ticket workflows passed, and the targeted
credential audit detected no known credential values in pending repository
changes.

Supporting implementation evidence: Figures 186-200. Figure 192 is a
technical architecture illustration.

Remote repository CI/CD acceptance passed for commit dac2c9b (CI/CD run 28 and Documentation CI run 11). Production acceptance remains outstanding.

#### PLT-003 - Kubernetes Reliability and Scalability

- Unhealthy workloads detected.
- Scaling behaviour demonstrated.
- Failed workload recovery verified.
- Rolling update and rollback tested.
- Reliability findings recorded without production SLA claims.

**Local acceptance: PASSED**

I validated all five PLT-003 acceptance criteria through controlled
Kubernetes development tests covering workload health detection,
resource enforcement, horizontal scaling, automatic recovery,
rolling updates and rollback.

I configured trusted kubelet serving certificates, secured the
Metrics Server aggregation connection and validated automatic
scaling between two and four FastAPI replicas.

I investigated a transient HTTP 502 failure during controlled
Pod eviction. The initial availability test completed 2,399 of
2,400 requests successfully. After introducing graceful termination,
the comparative test completed all 2,400 requests without failure,
with observed workload recovery within 7.18 seconds.

Evidence: Figures 201-211.

Remote repository CI/CD acceptance passed for implementation commit `5ee2b61`. Application CI/CD run 30 and Documentation CI run 13 completed successfully. Automated Kubernetes CI, production reliability acceptance and production SLA establishment remain outstanding.

#### PLT-004 - Kubernetes Security and Policy Controls

- Unauthorized access denied.
- Network isolation validated.
- Workload security configuration verified.
- Secret confidentiality verified.
- Security limitations and residual risks documented.

#### PLT-005 - Helm Packaging and Release Management

- Chart validation passed.
- Repeatable application installation verified.
- Release upgrade and rollback verified.

#### PLT-006 - Argo CD and GitOps

- Git-managed application deployment verified.
- Configuration drift detected.
- Git-based recovery and rollback demonstrated.
- CI/CD integration validated.

#### PLT-007 - Observability and Monitoring

- Application and infrastructure metrics collected.
- Operational dashboards available.
- Centralized logs and trace correlation verified.
- Controlled alerts successfully triggered.

#### PLT-008 - Site Reliability Engineering

- SLIs and development SLO targets documented.
- Failure response and recovery verified.
- Incident runbooks tested.
- Reliability measurements supported by evidence.

#### PLT-009 - Advanced Platform Engineering

- Custom resource and reconciliation behaviour demonstrated.
- Distributed systems design decisions documented.
- Relevant advanced integrations validated.
- Cost, security and operational limitations recorded.
- Production or compliance claims supported by separate evidence.

### Platform Engineering Implementation Constraints

- Preserve the original fourteen roadmap phases.
- Use local development environments before paid cloud infrastructure.
- Require explicit approval for additional AWS costs.
- Protect credentials, Kubernetes Secrets and configuration data.
- Validate implementation before marking requirements complete.
- Retain meaningful technical evidence and historical documentation.
- Distinguish development validation from production acceptance.
- Do not claim production availability or compliance certification without appropriate independent evidence.

---

# 6. Technology Constraints

The project uses or will use the following technologies.

Backend

- Python
- FastAPI

Database

- PostgreSQL

ORM

- SQLAlchemy

Database Migration

- Alembic

Authentication

- JWT
- OAuth2

Infrastructure as Code

- Terraform

Configuration Management

- Ansible

Containerization

- Docker

Container Orchestration

- Kubernetes

Kubernetes Packaging and GitOps

- Helm (planned)
- Argo CD (planned)

Monitoring and Observability

- Prometheus
- Grafana
- Loki (planned)
- OpenTelemetry (planned)
- Alertmanager (planned)

Cloud Platform

- Amazon Web Services (AWS)

Version Control

- Git
- GitHub

CI/CD

- GitHub Actions

---

# 7. Success Criteria

CloudOps ServiceDesk will be considered production-ready when:

- Authentication is fully implemented.
- RBAC is fully enforced.
- Ticket lifecycle management is complete.
- Dashboard functionality is complete.
- Docker deployment is operational.
- AWS infrastructure is provisioned using Terraform.
- Servers are configured using Ansible.
- Kubernetes deployment is operational.
- CI/CD pipelines are fully automated.
- Monitoring and logging are operational.
- Documentation is complete.
- Production deployment is successful.

---

# 8. Document Maintenance

This Software Requirements Specification shall be reviewed and updated after each completed project milestone to ensure that implementation remains aligned with the project's objectives, architecture, enterprise roadmap, and production readiness goals.

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Documentation automation requirements

| Identifier | Requirement | Validation status | Verification |
| --- | --- | --- | --- |
| DOC-001 | Deterministic documentation synchronisation | validated | Repeated execution and full 24-target consistency validation passed. |
| DOC-002 | Preservation of manually authored content | validated | Controlled reconciliation, historical preservation, revision protection and rollback tests passed. |
| DOC-003 | Screenshot reference validation | validated | Evidence registry, sequential numbering and screenshot reference validation passed. |
| DOC-004 | Sensitive information exclusion | in progress | Sensitive source path exclusion tests passed. Targeted credential-related evidence review completed. Ongoing historical evidence confidentiality review remains required. |
| DOC-005 | Automated documentation consistency checks | validated | 47 local regression tests and pre-commit validation passed. Remote documentation CI workflow run 51640741900 completed successfully on source commit 0d07f5c. |

<!-- END GENERATED: documentation-sync -->
