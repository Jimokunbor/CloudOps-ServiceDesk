# CloudOps ServiceDesk

Enterprise-style IT Service Management (ITSM) platform integrating
Backend Engineering, Cloud Engineering, DevOps, Infrastructure as Code,
Cloud Security, Configuration Management and Cloud-Native Technologies.

## Project Overview

CloudOps ServiceDesk is an enterprise-style IT Service Management
platform that I designed and developed to demonstrate the complete
engineering lifecycle of a modern software application.

The platform provides a structured environment for managing IT support
requests, incidents, users, ticket assignments and service desk operations.

Beyond application development, the project incorporates database
engineering, authentication, authorization, artificial intelligence,
containerization, AWS infrastructure, infrastructure automation,
cloud security, cost management and automated application delivery.

I developed the project incrementally, implementing and validating
individual components before integrating them into the wider platform.

Each development milestone is supported by technical documentation,
implementation evidence, testing results and version-controlled
source code.

## Current Project Status

| Component                             | Status                    |
| ------------------------------------- | ------------------------- |
| Project Foundation                    | Completed                 |
| Backend Engineering                   | Completed                 |
| Authentication and Authorization | Implemented and locally validated |
| Core ticket management                | Implemented               |
| Database Engineering | Foundation implemented; consistency remediation planned |
| Enterprise Backend Platform           | Completed                 |
| Docker Containerization               | Completed                 |
| Docker Compose                        | Completed                 |
| Nginx Reverse Proxy                   | Completed                 |
| Redis Integration                     | Completed                 |
| Celery Background Processing          | Completed                 |
| AI Service Layer | Architecture implemented; API security validated; live inference planned |
| Terraform Infrastructure as Code      | Completed                 |
| Core AWS Enterprise Infrastructure    | Implemented and Validated |
| AWS Cost Management and FinOps        | Completed                 |
| Ansible Configuration Management      | Completed                 |
| Automated Application Testing | 299 regression tests passed locally |
| Documentation as Code | 47 regression tests; GitHub Actions validation implemented |
| Application Security Remediation | Validated in development and GitHub Actions CI/CD |
| Docker Security Hardening             | Completed                 |
| GitHub Actions Continuous Integration | Completed                 |
| GitHub Container Registry             | Completed                 |
| GitHub Actions Continuous Delivery    | Completed                 |
| Amazon ECR and GitHub OIDC | Validated development-stage delivery |
| Kubernetes                            | Application deployment validated locally |
| Helm                                  | Planned                   |
| Argo CD                               | Planned                   |
| Additional AWS Enterprise Services    | Planned                   |
| Observability and Monitoring          | Planned                   |
| Advanced Enterprise ITSM              | Planned                   |
| Final Production Deployment           | Planned                   |

**Development Status:** Active Development

**Application Version:** v1.0.0 (configured version; not a production release claim)

**Roadmap:** [Engineering Development Roadmap](16-Roadmap.md)

**Verified Engineering Milestone:** Local Kubernetes reliability and scalability validation (PLT-003), building on locally validated Kubernetes application deployment and previously verified GHCR and Amazon ECR delivery using GitHub OIDC.

**Latest Application Engineering Milestone:** I implemented centralized RBAC, resource-level ticket authorization, secure authentication and registration, active-account enforcement, protected AI APIs and validated ticket workflows. All 299 application tests and 47 documentation regression tests passed locally. GitHub Actions application validation, documentation validation and container delivery also passed for commit `47bb089`.

**Development Checkpoint:** [Current Project Status](15-Project-Status.md)

**Documentation as Code:** [Documentation Synchronisation Guide](../../scripts/documentation/README.md)

**Evidence Revision History:** Maintained in the dedicated screenshot register.

**Implementation Evidence:** [Technical Evidence Register](19-Screenshots.md)

Previously validated AWS resources are not necessarily continuously
running. Temporary infrastructure has been decommissioned where
appropriate as part of the project's FinOps strategy.

## 1. Project Foundation

Status: Completed

The project foundation establishes the application structure,
development environment, database configuration and version
control required for subsequent engineering milestones.

### Implemented Components

- Modular project directory structure.
- Git repository initialization.
- GitHub repository integration.
- GitHub Desktop integration.
- Python virtual environment.
- FastAPI installation and configuration.
- Application configuration management.
- Environment variable management.
- PostgreSQL database integration.
- SQLAlchemy ORM configuration.
- Alembic migration configuration.
- User database model.
- Database schema creation.
- Project documentation.
- Git ignore configuration.

## 2. Backend Engineering

Status: Completed

The application is developed using Python and FastAPI, with
a modular architecture that separates API endpoints, application
configuration, database models, validation schemas and business logic.

### Backend Engineering - Implemented Components

- Python application development.
- FastAPI framework.
- RESTful API endpoints.
- Modular application architecture.
- SQLAlchemy Object-Relational Mapping.
- Pydantic data validation.
- Request and response schemas.
- Dependency injection.
- Application service layer.
- Database session management.
- Application configuration management.
- OpenAPI specification.
- Swagger UI.
- Structured logging.
- Health Check API.
- Automated application testing.

## 3. Authentication and Authorization

Status: Completed

The authentication and authorization implementation provides
controlled access to application resources through secure
authentication mechanisms and role-based permissions.

### Authentication and Authorization - Implemented Components

- User registration.
- User login.
- Secure password hashing.
- BCrypt password protection.
- JWT access token generation.
- JWT access token validation.
- JWT expiration management.
- OAuth2 bearer authentication.
- Current authenticated user endpoint.
- Protected API endpoints.
- Role-Based Access Control (RBAC).
- Administrator access restrictions.
- Authentication dependency management.
- PyJWT authentication security remediation.
- Automated authentication regression testing.
- End-to-end authentication integration testing.

### Application Roles

| Role          | Responsibility                                            |
| ------------- | --------------------------------------------------------- |
| User          | Access IT support services and manage support requests.   |
| Technician    | Support ticket handling and technical service operations. |
| Manager       | Support service management and operational oversight.     |
| Administrator | Perform authorized administrative operations.             |

### Authentication Validation

The containerized authentication workflow was successfully
validated through:

- User registration.
- User login.
- JWT generation.
- Authenticated API access.
- User identity verification.
- Administrator access restriction.

Unauthorized administrator access was successfully rejected
with an HTTP 403 response.

## 4. IT Service Management

Status: Core Implementation Completed

The platform implements the foundational capabilities required
to support enterprise IT service desk operations.

### User Management

- User registration.
- User authentication.
- User profile retrieval.
- User role management.
- Administrative access control.

### Ticket Management

- Ticket creation.
- Ticket retrieval.
- Ticket updates.
- Ticket deletion.
- Ticket assignment.
- Ticket priority management.
- Ticket status management.
- Ticket lifecycle management.
- Ticket dashboard APIs.

### Ticket Lifecycle

```text
New
  |
Assigned
  |
In Progress
  |
Resolved
  |
Closed
```

### Incident Management

Support incidents are handled through the ticket workflow. A separate incident-specific API and service are not verified in the current repository inventory.

### Operational Support

- Dashboard APIs.
- Application logging.
- API documentation.
- Application testing.

Advanced enterprise ITSM capabilities are maintained separately
within the future development roadmap.

## 5. Database Engineering

Status: Completed

PostgreSQL provides the relational database foundation for
the application.

### Database Engineering - Implemented Components

- PostgreSQL database installation and configuration.
- PostgreSQL database creation.
- SQLAlchemy ORM integration.
- Database connection management.
- Database session configuration.
- User database model.
- Ticket database model.
- Database schema management.
- UUID-based record identification.
- Relational database integration.
- Alembic migration management.
- Database migration execution.
- PostgreSQL connectivity verification.
- Docker-based PostgreSQL integration.
- Persistent database storage.
- Containerized database schema migrations.

### AWS Database Integration

- Amazon RDS PostgreSQL provisioning.
- Database security configuration.
- Database connectivity validation.
- Database configuration verification.
- Encrypted database recovery snapshot.
- Controlled database infrastructure decommissioning.

## 6. Enterprise Backend Platform

Status: Completed

The enterprise backend platform integrates the application
with containerized infrastructure, background processing,
reverse proxy services and application health monitoring.

### 6.1 Docker

I containerized the application to provide a consistent and
repeatable application execution environment.

Implemented components:

- Docker installation and configuration.
- Docker Desktop environment.
- Dockerfile configuration.
- Application image construction.
- Container creation and execution.
- Container networking.
- Environment configuration.
- Docker health checks.
- Container startup verification.
- Docker image security hardening.
- Docker runtime security hardening.
- Isolated Docker testing environment.
- Dedicated application testing image.
- Sensitive file exclusion.
- Linux container regression testing.
- Containerized application validation.

### 6.2 Docker Compose

Docker Compose coordinates the application and supporting
services within a multi-container environment.

Implemented services:

- FastAPI application.
- PostgreSQL database.
- Redis.
- Celery worker.
- Nginx reverse proxy.

Implemented capabilities:

- Multi-container orchestration.
- Container service networking.
- Service configuration.
- Persistent database storage.
- Container health checks.
- Service startup verification.
- Docker Compose service recovery.
- Application and database connectivity validation.

### 6.3 Nginx Reverse Proxy

Implemented components:

- Nginx reverse proxy configuration.
- Application request forwarding.
- Reverse proxy integration.
- Container-to-container connectivity.
- Swagger UI access through Nginx.
- Application endpoint verification.

### 6.4 Health Check API

Implemented components:

- FastAPI health endpoint.
- Application health response.
- Health response timestamp.
- Docker container health checks.
- Application startup validation.
- Automated health endpoint testing.
- Background notification invocation testing.

### 6.5 Structured Logging

Implemented components:

- Structured application logging.
- Application runtime logging.
- Service execution logging.
- Container log inspection.
- Operational troubleshooting support.

Centralized log aggregation remains a future observability
milestone.

### 6.6 Environment Configuration

Implemented components:

- Environment-based application configuration.
- Database connection configuration.
- Authentication configuration.
- Supporting service configuration.
- Sensitive configuration exclusion.
- Isolated testing configuration.
- Secure test secret generation.

### 6.7 Redis

Implemented components:

- Redis container deployment.
- Redis service configuration.
- Redis connectivity verification.
- Redis message broker integration.
- Celery integration.
- Multi-container service communication.

### 6.8 Celery

Implemented components:

- Celery worker configuration.
- Redis broker integration.
- Background task registration.
- Background notification processing.
- Worker connectivity verification.
- Celery worker inspection.
- Background task submission.
- Background task execution.
- Successful task completion verification.

The Celery worker was successfully validated within the
containerized application environment.

## 7. Artificial Intelligence Integration

Status: Initial AI Service Layer Completed

The application includes an AI service layer that establishes
the foundation for intelligent IT service management.

### Artificial Intelligence Integration - Implemented Components

- Modular AI service layer.
- Intelligent ticket analysis.
- AI application service integration.
- AI API documentation.
- AI module import verification.
- AI runtime verification.
- AI service testing.

### Planned AI Extensions

- AI-powered automatic ticket assignment.
- External AI provider integration.
- OpenAI or Azure OpenAI integration.
- Further AI prompt and configuration enhancements.

External AI provider integration is not classified as completed.

## 8. Infrastructure as Code — Terraform

Status: Completed

I implemented Terraform to define, provision, validate and
manage AWS infrastructure through version-controlled
configuration files.

### Infrastructure as Code — Terraform - Implemented Components

- Terraform installation.
- Terraform project structure.
- AWS CLI installation.
- AWS CLI configuration.
- AWS provider configuration.
- Terraform variables.
- Terraform local values.
- Terraform outputs.
- Terraform initialization.
- Terraform configuration validation.
- Terraform formatting.
- Terraform execution planning.
- Terraform infrastructure provisioning.
- Terraform state management.
- Infrastructure consistency verification.
- Controlled infrastructure modification.
- Controlled infrastructure decommissioning.

### Infrastructure Management Workflow

```text
Terraform Configuration
          |
Terraform Initialization
          |
Terraform Formatting
          |
Terraform Validation
          |
Terraform Execution Plan
          |
Infrastructure Provisioning
          |
Infrastructure Verification
          |
Infrastructure State Management
```

Remote Terraform state and collaborative state locking require separate configuration and operational verification.

## 9. AWS Enterprise Infrastructure

Status: Core Infrastructure Implemented and Validated

I designed and provisioned AWS infrastructure using Terraform
to demonstrate enterprise cloud networking, security, compute,
load balancing, storage, database management, systems
administration and secure application access.

The infrastructure was provisioned and validated incrementally.

### 9.1 Enterprise Networking

Implemented and validated:

- Amazon Virtual Private Cloud (VPC).
- Public subnets.
- Private subnets.
- Internet Gateway.
- NAT Gateway.
- Public route tables.
- Private route tables.
- Security Groups.
- Network routing configuration.
- Network connectivity verification.

### 9.2 Enterprise Security and Identity Management

Implemented and validated:

- AWS Identity and Access Management (IAM).
- IAM roles.
- IAM instance profiles.
- EC2 IAM role integration.
- AWS-managed IAM policy integration.
- Security Group configuration.
- Public and private network separation.
- Controlled infrastructure access.
- AWS resource tagging.

### 9.3 Enterprise Compute

Implemented and validated:

- Amazon EC2.
- EC2 instance provisioning.
- EC2 configuration.
- Terraform-managed compute resources.
- EC2 User Data automation.
- Automated web server provisioning.
- CloudOps ServiceDesk demonstration website deployment.
- Application access verification.

### 9.4 Enterprise Load Balancing

Implemented and validated:

- Application Load Balancer (ALB).
- Application Target Groups.
- HTTP listener.
- HTTPS listener.
- Target registration.
- Target Group health checks.
- Load Balancer DNS verification.
- Application Load Balancer verification.
- Listener verification.
- Target Group health verification.

### 9.5 Enterprise High Availability

Implemented and validated:

- EC2 Launch Template.
- Launch Template configuration.
- Auto Scaling Group.
- Auto Scaling instance provisioning.
- Application Load Balancer integration.
- Target Group integration.
- Launch Template verification.
- Auto Scaling Group verification.
- Auto Scaling instance verification.
- Auto Scaling Target Group health verification.

The infrastructure establishes the foundation for highly
available application deployment.

Complete production workload resilience testing remains planned.

### 9.6 Enterprise Object Storage

Implemented and validated:

- Amazon Simple Storage Service (Amazon S3).
- Terraform-managed S3 bucket.
- S3 bucket versioning.
- Server-side encryption (SSE-S3).
- S3 lifecycle policies.
- S3 infrastructure execution planning.
- S3 bucket deployment.
- S3 bucket verification.
- S3 versioning verification.
- S3 encryption verification.

### 9.7 Enterprise Database Infrastructure

Implemented and validated:

- Amazon RDS PostgreSQL.
- Terraform-managed database deployment.
- Database network configuration.
- Database security configuration.
- Database connectivity verification.
- Database configuration verification.
- Database deployment verification.
- Terraform database outputs verification.
- Encrypted RDS recovery snapshot creation.
- Recovery snapshot verification.
- Terraform-managed RDS decommissioning.
- Post-decommission recovery verification.

The RDS database was provisioned and validated before being
decommissioned to reduce unnecessary cloud expenditure.

### 9.8 Enterprise Secrets Management

Implemented and validated:

- AWS Secrets Manager.
- Terraform-managed secret resources.
- Secret resource deployment.
- Secret version management.
- Secret configuration verification.
- Secret version verification.
- Secret value verification.
- Terraform outputs verification.

Sensitive secret values are not intended for publication
within the repository or its implementation evidence.

### 9.9 Enterprise Systems Management

Implemented and validated:

- AWS Systems Manager (SSM).
- Terraform-managed SSM integration.
- EC2 IAM role configuration.
- AmazonSSMManagedInstanceCore policy integration.
- Managed node registration.
- Managed node verification.
- AWS Session Manager.
- Session Manager connectivity verification.

This implementation demonstrates controlled infrastructure
administration without relying exclusively on traditional
SSH access.

### 9.10 Enterprise Private Networking

Implemented and validated:

- Amazon S3 Gateway VPC Endpoint.
- Terraform-managed VPC Endpoint deployment.
- VPC Endpoint verification.
- Amazon VPC Peering.
- Terraform-managed VPC Peering deployment.
- VPC Peering connectivity configuration.
- VPC Peering verification.
- VPC Peering route table configuration.
- Route table verification.

### 9.11 Enterprise DNS Management

Implemented and validated:

- Amazon Route 53.
- Terraform-managed Route 53 deployment.
- Route 53 Hosted Zone.
- DNS Alias records.
- Name Server (NS) records.
- Start of Authority (SOA) records.
- Hosted Zone verification.
- Alias record verification.
- Name Server record verification.
- Start of Authority record verification.
- Domain access verification.

### 9.12 Enterprise Certificate Management

Implemented and validated:

- AWS Certificate Manager (ACM).
- Terraform-managed ACM certificate deployment.
- Certificate DNS validation.
- Successful ACM certificate verification.
- Route 53 DNS integration.
- Application Load Balancer certificate attachment.
- ACM certificate attachment verification.

### 9.13 Secure HTTPS Infrastructure

Implemented and validated:

- Terraform-managed HTTPS infrastructure.
- Application Load Balancer HTTPS listener.
- HTTP-to-HTTPS redirection.
- ACM certificate integration.
- Secure HTTPS application access.
- Application Load Balancer target health verification.
- HTTP-to-HTTPS redirect verification.
- HTTPS application access verification.
- Post-HTTPS infrastructure shutdown.
- Final Terraform infrastructure consistency verification.

Temporary HTTPS testing infrastructure was decommissioned
after successful validation as part of the project's
cost management strategy.

## 10. AWS Cost Management and FinOps

Status: Completed and Maintained

I incorporated cloud financial management into the project
to control infrastructure expenditure while developing
and validating AWS services.

The objective is to provision infrastructure when required,
validate its functionality, preserve necessary recovery
resources and remove unnecessary running infrastructure.

### AWS Cost Management and FinOps - Implemented Components

- AWS cost management.
- Terraform-managed monthly AWS Budget.
- AWS Budget configuration.
- Budget threshold alerts.
- Budget notification emails.
- Billing notifications.
- Forecasted cost alerts.
- AWS Cost Explorer.
- AWS service cost analysis.
- Resource cost monitoring.
- Resource cost analysis.
- Infrastructure cost optimization.
- Encrypted RDS recovery snapshot creation.
- Recovery snapshot verification.
- Controlled RDS infrastructure decommissioning.
- Post-decommission recovery verification.
- Post-optimization AWS cost analysis.
- Controlled post-HTTPS infrastructure shutdown.
- Final Terraform infrastructure consistency verification.

### FinOps Validation

The FinOps implementation demonstrated:

- Successful AWS Budget deployment.
- Successful budget notification delivery.
- Successful forecasted cost threshold notification.
- Identification of AWS service expenditure.
- Preservation of an encrypted database recovery snapshot.
- Controlled removal of unnecessary database infrastructure.
- Controlled removal of temporary HTTPS testing infrastructure.
- Verification of the resulting cost-optimized infrastructure state.

### Ongoing Cost Management

The project continues to prioritize:

- AWS Free Tier eligibility assessment.
- Service pricing verification.
- Cost-aware infrastructure provisioning.
- Local development where practical.
- Infrastructure lifecycle management.
- Removal of unnecessary cloud resources.
- Preservation of necessary recovery resources.

AWS Budgets provide cost visibility and notifications;
they are not treated as automatic spending limits.

## 11. Configuration Management — Ansible

Status: Completed

I implemented Ansible to demonstrate automated infrastructure
configuration and repeatable server provisioning.

### Configuration Management — Ansible - Implemented Components

- Ansible installation and configuration.
- Ansible inventory configuration.
- Localhost connectivity.
- Localhost connectivity verification.
- System information verification.
- Ansible playbook development.
- Automated Apache web server provisioning.
- Automated web server configuration.
- CloudOps ServiceDesk website deployment.
- HTTP response verification.
- Provisioning idempotency validation.
- Automated website deployment verification.

The implementation demonstrates repeatable configuration
management and reduces reliance on manual server configuration.

## 12. Automated Application Testing

Status: Completed for Current Application Scope

Automated testing is integrated into the application
development and delivery lifecycle.

### Health API Testing

- Successful health check response validation.
- Health response timestamp validation.
- Background notification invocation validation.

### Authentication Testing

- JWT generation testing.
- JWT validation testing.
- JWT expiration testing.
- Invalid token validation.
- Authentication security regression testing.
- Protected application access testing.
- Administrator access restriction testing.

### Application Integration Testing

- Application startup verification.
- PostgreSQL connectivity verification.
- Database schema migration verification.
- Docker Compose service recovery.
- User registration validation.
- User login validation.
- Authenticated API access validation.
- User identity verification.
- Celery background task execution verification.

### Containerized Regression Testing

A dedicated Docker testing image was introduced to isolate
application testing from the production-oriented delivery image.

The isolated Linux container test suite successfully completed:

| Test Category        | Result    |
| -------------------- | --------- |
| Authentication Tests | 9 Passed  |
| Health API Tests     | 3 Passed  |
| Total Tests          | 12 Passed |

Advanced load testing, chaos testing and final production
workload validation remain planned.

## 13. Docker Security Hardening

Status: Completed and Validated

Before implementing Continuous Delivery, I performed
container vulnerability assessments and security remediation
to improve the security of the application delivery image.

### Implemented Security Activities

- Initial Docker application image construction.
- Sensitive file exclusion verification.
- Docker Scout vulnerability assessments.
- Container dependency vulnerability analysis.
- PyJWT authentication security remediation.
- Automated authentication regression testing.
- Docker image reconstruction.
- Post-remediation vulnerability scanning.
- Operating system package updates.
- Container security hardening.
- Application runtime hardening.
- Fixable vulnerability verification.
- Post-remediation regression testing.
- Dedicated Docker testing image.
- Isolated Linux container testing.
- Hardened application startup verification.
- Health API validation.
- PostgreSQL connectivity verification.
- Docker Compose service recovery.
- Alembic database schema migration verification.
- Final Docker delivery image construction.
- Final sensitive file exclusion verification.
- Final delivery image vulnerability scanning.
- Final fixable vulnerability verification.
- Isolated application runtime verification.
- End-to-end authentication integration verification.

### Security Validation

The hardened application was successfully validated through
automated regression testing, database connectivity,
application startup, authentication and background task execution.

Residual vulnerabilities without available upstream security
patches are acknowledged.

The application image is not represented as completely
vulnerability-free.

## 14. Continuous Integration — GitHub Actions

Status: Completed and Validated

I implemented Continuous Integration using GitHub Actions
to automatically validate application changes before
container delivery.

### Continuous Integration — GitHub Actions - Implemented Components

- GitHub Actions workflow configuration.
- Main branch push triggers.
- Pull request validation triggers.
- Manual workflow execution.
- Isolated Ubuntu execution environment.
- Python environment configuration.
- Development dependency installation.
- Dependency consistency verification.
- Python source code syntax validation.
- Automated Pytest execution.
- Health API unit testing.
- Authentication security testing.
- Automated regression testing.
- Isolated test database configuration.
- Dynamic test secret generation.
- Continuous Integration execution reporting.

Continuous Delivery is dependent on successful completion
of the Continuous Integration job.

## 15. Continuous Delivery — GitHub Actions

Status: Completed and Validated

I implemented Continuous Delivery to automatically construct,
security-scan, validate and publish the CloudOps ServiceDesk
application container image.

### Continuous Delivery — GitHub Actions - Implemented Components

- Continuous Integration dependency enforcement.
- Secure Docker Hub authentication.
- Dedicated read-only Docker Hub access token.
- Encrypted GitHub Actions repository secrets.
- Docker Buildx configuration.
- Automated Docker image construction.
- Container image metadata generation.
- Container image tagging.
- Trivy vulnerability scanning.
- Container vulnerability reporting.
- Container security gate enforcement.
- Secure GitHub Container Registry authentication.
- Restricted package publication permissions.
- Automated container image publication.
- Published container image digest verification.
- Image integrity verification.
- Application source commit traceability.
- Continuous Delivery execution reporting.

### GitHub Container Registry

The validated application container image is published to:

```text
ghcr.io/jimokunbor/cloudops-servicedesk
```

The pipeline associates published container images with
their corresponding application source commits.

This establishes traceability between source code,
automated validation and container image publication.

### Successful CI/CD Execution

| Validation                      | Result              |
| ------------------------------- | ------------------- |
| GitHub Actions Workflow Run     | 8                   |
| Source Commit                   | 2ac5bac             |
| Application Validation          | Passed              |
| Automated Application Testing   | Passed              |
| Docker Hub Authentication       | Passed              |
| Docker Buildx Configuration     | Passed              |
| Docker Image Construction       | Passed              |
| Trivy Vulnerability Scanning    | Completed           |
| Container Security Gate         | Passed              |
| GHCR Authentication             | Passed              |
| Container Image Publication     | Successful          |
| Image Integrity Verification    | Passed              |
| Continuous Integration Duration | 26 seconds          |
| Continuous Delivery Duration    | 1 minute 22 seconds |
| Total Workflow Duration         | 1 minute 55 seconds |
| Overall Workflow Status         | Successful          |

### Continuous Delivery Execution Evidence

![Successful Continuous Delivery Pipeline](../../screenshots/01-backend/162-Successful-Continuous-Delivery-Pipeline.png)

*Figure 162: Successful GitHub Actions Continuous Delivery
execution, demonstrating application validation, container
security gate enforcement, GHCR image publication and
image integrity verification.*

[View Successful GitHub Actions Workflow](https://github.com/Jimokunbor/CloudOps-ServiceDesk/actions/runs/49910528503)

### CI/CD Architecture and Workflow

![CloudOps ServiceDesk CI/CD Architecture](../../screenshots/01-backend/163-GitHub-Actions-CICD-Pipeline-Architecture.png)

*Figure 163: CloudOps ServiceDesk Continuous Integration
and Continuous Delivery architecture and workflow.*

The original pipeline delivered validated images to GitHub Container Registry. I subsequently extended the same workflow to Amazon ECR without rebuilding the validated image.

### Amazon ECR and AWS OIDC Integration

I provisioned a private ECR repository in `eu-west-1` using Terraform and configured GitHub OIDC federation to obtain temporary AWS role credentials rather than storing permanent AWS access keys in GitHub.

- Private repository named `cloudops-servicedesk`.
- Immutable tags incorporating the source SHA, workflow run ID and attempt.
- AES-256 encryption and basic scanning on push.
- Lifecycle policy retaining the two most recently pushed images.
- Temporary AWS role sessions lasting 900 seconds, with caller identity verification.
- Main-branch-only image delivery for push and manual workflow events.
- Trivy reporting of high and critical vulnerabilities, including unfixed findings.
- Publication blocked when fixable high or critical vulnerabilities are detected.
- Registry digest, local image ID and source revision verification for both published images.

The workflow verifies each registry independently against the validated local image. It does not explicitly compare the two registry manifest digests for equality.

### Historical Delivery Validation

Workflow run 14, source commit `72cb8ac`, completed successfully in 2 minutes 34 seconds. Application validation, the container security gate, AWS OIDC authentication and temporary credentials were verified. The private ECR repository was observed with two images.

[View workflow run 14](https://github.com/Jimokunbor/CloudOps-ServiceDesk/actions/runs/50705667650)

Figures 164–178 document ECR provisioning, repository security, IAM and OIDC integration, dual-registry delivery, container hardening and vulnerability assessment. I accepted the ECR milestone at development stage with residual security risks. Passing the security gate does not establish that an image is vulnerability-free, and production security acceptance remains outstanding.

At that delivery checkpoint, Kubernetes orchestration, GitOps and production deployment remained planned.

I subsequently completed local Kubernetes Foundations and CloudOps ServiceDesk application deployment validation. FastAPI, PostgreSQL, Redis, Celery, Nginx and Traefik are operational on a three-node Kind development cluster.

I then validated Kubernetes reliability and scalability under PLT-003, including health probes, resource enforcement, automatic workload recovery, secure Metrics Server integration, Horizontal Pod Autoscaling, disruption protection, rolling updates and rollback. I investigated a transient request failure during controlled Pod eviction and validated a graceful termination improvement through a comparative test of 2,400 successful HTTP requests with no failures. I validated these results within the local development cluster. Remote repository CI/CD acceptance passed for PLT-003 implementation commit `5ee2b61`. Advanced security, Helm, GitOps and production deployment remain outstanding.

## 16. Security Engineering

Security is integrated across application development,
database management, AWS infrastructure, containerization
and automated application delivery.

### Application Security

- Password hashing.
- BCrypt.
- JWT authentication.
- PyJWT security remediation.
- OAuth2 bearer authentication.
- Role-Based Access Control.
- Protected API endpoints.
- Administrator access restrictions.
- Authentication regression testing.

### AWS Infrastructure Security

- IAM roles.
- IAM instance profiles.
- AWS-managed IAM policies.
- Security Groups.
- Public and private network separation.
- VPC Endpoints.
- VPC Peering.
- AWS Secrets Manager.
- AWS Systems Manager.
- Amazon S3 server-side encryption.
- Encrypted RDS recovery snapshots.
- AWS Certificate Manager.
- HTTPS.
- HTTP-to-HTTPS redirection.

### Container Security

- Docker Scout.
- Container vulnerability assessment.
- Dependency security remediation.
- Operating system package updates.
- Docker image hardening.
- Runtime security hardening.
- Sensitive file exclusion.
- Isolated application testing.
- Trivy vulnerability scanning.
- Container security gate enforcement.

### CI/CD Security

- Encrypted GitHub Actions repository secrets.
- Read-only Docker Hub access token.
- Restricted GitHub Actions permissions.
- Secure GHCR authentication.
- Dynamic test secret generation.
- Automated application security validation.
- Container image digest verification.
- Source commit traceability.
- AWS OIDC federation and temporary IAM credentials.
- ECR immutable tags, encryption and scanning on push.

## 17. Technology Stack

### Implemented Technologies

| Engineering Area         | Technologies                          |
| ------------------------ | ------------------------------------- |
| Backend Development      | Python, FastAPI                       |
| Data Validation          | Pydantic                              |
| Database Engineering     | PostgreSQL, SQLAlchemy, Alembic       |
| API Development          | REST API, OpenAPI, Swagger UI         |
| Authentication           | JWT, PyJWT, OAuth2                    |
| Password Security        | Passlib, BCrypt                       |
| Authorization            | RBAC                                  |
| Containerization         | Docker, Docker Compose, Docker Buildx |
| Reverse Proxy            | Nginx                                 |
| Container Orchestration | Kubernetes, Kind, Calico, CoreDNS |
| Ingress Controller | Traefik |
| Message Broker           | Redis                                 |
| Background Processing    | Celery                                |
| Web Server Automation    | Apache HTTP Server                    |
| Infrastructure as Code   | Terraform, HCL                        |
| Cloud Administration     | AWS CLI                               |
| Configuration Management | Ansible                               |
| Application Testing      | Pytest                                |
| Container Security       | Docker Scout, Trivy                   |
| CI/CD                    | GitHub Actions                        |
| Container Registry       | GitHub Container Registry, Amazon ECR |
| Version Control          | Git, GitHub, GitHub Desktop           |
| Development Environment  | Visual Studio Code                    |
| Technical Documentation  | Markdown, YAML, Architecture Diagrams |

### Implemented AWS Services and Components

| Engineering Area          | AWS Services and Components                              |
| ------------------------- | -------------------------------------------------------- |
| Networking                | Amazon VPC, Public Subnets, Private Subnets              |
| Internet Connectivity     | Internet Gateway, NAT Gateway                            |
| Network Routing           | Public and Private Route Tables                          |
| Network Security          | Security Groups                                          |
| Private Networking        | VPC Endpoints, VPC Peering                               |
| Identity Management       | IAM Roles, IAM Instance Profiles, GitHub OIDC federation |
| Compute                   | Amazon EC2                                               |
| Compute Automation        | EC2 User Data                                            |
| Load Balancing            | Application Load Balancer, Target Groups                 |
| High Availability         | Launch Templates, Auto Scaling Groups                    |
| Object Storage            | Amazon S3                                                |
| Managed Database          | Amazon RDS PostgreSQL                                    |
| Secrets Management        | AWS Secrets Manager                                      |
| Systems Administration    | AWS Systems Manager, Session Manager                     |
| DNS Management            | Amazon Route 53                                          |
| Certificate Management    | AWS Certificate Manager                                  |
| Secure Application Access | HTTPS, HTTP-to-HTTPS Redirect                            |
| Financial Management      | AWS Budgets, AWS Cost Explorer                           |
| Recovery                  | Encrypted RDS Recovery Snapshots                         |
| Container Delivery        | Amazon ECR                                               |

### Planned Technologies

The following technologies are included in the development
roadmap but are not classified as implemented:

- Kubernetes.
- Helm.
- Argo CD.
- Amazon CloudWatch.
- Amazon SNS integration.
- Amazon CloudTrail.
- AWS X-Ray.
- AWS WAF.
- Amazon Inspector.
- Amazon ElastiCache.
- Amazon EFS.
- AWS Backup.
- Terraform remote state.
- Collaborative Terraform state locking.
- Prometheus.
- Grafana.
- Loki.
- Alertmanager.
- OpenTelemetry.
- OpenAI or Azure OpenAI integration.

## 18. Project Structure

```text
CloudOps-ServiceDesk/
|
|-- .github/
|   `-- workflows/
|       `-- ci.yml
|
|-- app/
|   |-- ai/
|   |-- api/
|   |-- celery/
|   |-- core/
|   |-- db/
|   |-- logging/
|   |-- models/
|   |-- schemas/
|   |-- services/
|   |-- settings/
|   `-- utils/
|
|-- alembic/
|-- database/
|-- diagrams/
|-- docker/
|   |-- app/
|   |   |-- Dockerfile
|   |   |-- Dockerfile.test
|   |   `-- Dockerfile.test.dockerignore
|   |-- nginx/
|   `-- redis/
|
|-- docs/
|   |-- readme/
|   |-- PROJECT_OVERVIEW.md
|
|-- kubernetes/
|-- monitoring/
|-- nginx/
|-- screenshots/
|-- scripts/
|-- terraform/
|-- tests/
|
|-- .dockerignore
|-- .gitignore
|-- alembic.ini
|-- docker-compose.yml
|-- requirements.txt
|-- requirements-dev.txt
|-- LICENSE
`-- README.md
```

The structure separates application development, database
management, infrastructure configuration, containerization,
automation, testing and technical documentation.

Directories reserved for future implementation do not
indicate completed functionality.

## 19. Project Documentation

The project maintains dedicated technical documentation
for its architecture, application services, infrastructure,
security, automation, development roadmap and implementation
evidence.

### Documentation Index

| Document                                                                        | Description                                            |
| ------------------------------------------------------------------------------- | ------------------------------------------------------ |
| [01 — Project Overview](01-Project-Overview.md)                                 | Project background, purpose and objectives.            |
| [02 — README Master Draft](02-README-Master-Draft.md)                           | Master project documentation.                          |
| [03 — System Architecture](03-System-Architecture.md)                           | Application and infrastructure architecture.           |
| [04 — Project Structure](04-Project-Structure.md)                               | Repository organization and application structure.     |
| [05 — API Reference](05-API-Reference.md)                                       | Application API endpoints and services.                |
| [06 — Authentication](06-Authentication.md)                                     | Authentication, authorization and access control.      |
| [07 — Ticket Lifecycle](07-Ticket-Lifecycle.md)                                 | Ticket management and lifecycle workflow.              |
| [08 — Database Design](08-Database-Design.md)                                   | Database architecture and schema management.           |
| [09 — Security](09-Security.md)                                                 | Application, infrastructure and platform security.     |
| [10 — DevOps](10-DevOps.md)                                                     | Containerization, automation and CI/CD.                |
| [11 — Infrastructure](11-Infrastructure.md)                                     | Infrastructure architecture and provisioning.          |
| [12 — Deployment](12-Deployment.md)                                             | Application and infrastructure deployment.             |
| [13 — Enterprise Technologies](13-Enterprise-Technologies.md)                   | Enterprise technology integration.                     |
| [14 — AI Integration](14-AI-Integration.md)                                     | Artificial intelligence service integration.           |
| [15 — Project Status](15-Project-Status.md)                                     | Current development and implementation status.         |
| [16 — Roadmap](16-Roadmap.md)                                                   | Completed and planned development milestones.          |
| [17 — Getting Started](17-Getting-Started.md)                                   | Application setup and execution guidance.              |
| [18 — License](18-License.md)                                                   | Project licensing information.                         |
| [19 — Screenshots](19-Screenshots.md)                                           | Implementation evidence and revision history.          |
| [20 — AWS Enterprise Infrastructure](20-CloudOps-ServiceDesk-AWS-Enterprise.md) | Detailed AWS enterprise infrastructure implementation. |

### Additional Project Documentation

[Project Overview](../PROJECT_OVERVIEW.md)

[Complete Documentation Directory](../)

## 20. Implementation Evidence

The project maintains numbered implementation evidence
covering application development, infrastructure deployment,
security assessments, automated testing, configuration
management and Continuous Delivery.

I preserve revision 2.15 as a historical evidence baseline. Subsequent implementation evidence and revision history are maintained through the dedicated screenshot register and central metadata.

### Evidence Coverage

| Revision | Implementation Evidence                                                                                                                                                                                                                                                                                                                                              |
| -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1.0      | Initial screenshot documentation.                                                                                                                                                                                                                                                                                                                                    |
| 1.1      | Backend Foundation.                                                                                                                                                                                                                                                                                                                                                  |
| 1.2      | Docker Compose, Docker Desktop, PostgreSQL, Swagger and Nginx reverse proxy.                                                                                                                                                                                                                                                                                         |
| 1.3      | Health API and FastAPI health endpoint.                                                                                                                                                                                                                                                                                                                              |
| 1.4      | Docker health checks, structured logging, environment configuration, Redis, Celery and multi-container platform.                                                                                                                                                                                                                                                     |
| 1.5      | AI module imports, AI API documentation, runtime verification and AI service testing.                                                                                                                                                                                                                                                                                |
| 1.6      | Terraform project structure, installation, AWS CLI, initialization, validation, formatting and execution planning.                                                                                                                                                                                                                                                   |
| 1.7      | Terraform provider, variables, local values, VPC, subnets, gateways, route tables, Security Groups, EC2 and website deployment.                                                                                                                                                                                                                                      |
| 1.8      | Application Load Balancer, DNS, Target Groups, listeners, Launch Templates, Auto Scaling Groups and instance health verification.                                                                                                                                                                                                                                    |
| 1.9      | Amazon S3 deployment, bucket verification, versioning and server-side encryption.                                                                                                                                                                                                                                                                                    |
| 2.0      | Amazon RDS PostgreSQL deployment, database connectivity, security, configuration and Terraform outputs.                                                                                                                                                                                                                                                              |
| 2.1      | AWS Secrets Manager deployment, secret configuration, secret version verification and Terraform outputs.                                                                                                                                                                                                                                                             |
| 2.2      | AWS Systems Manager, EC2 IAM roles, managed IAM policies, managed nodes and Session Manager.                                                                                                                                                                                                                                                                         |
| 2.3      | Amazon S3 Gateway VPC Endpoint, VPC Peering and route table verification.                                                                                                                                                                                                                                                                                            |
| 2.4      | Amazon Route 53, Hosted Zone, Alias records, NS records and SOA records.                                                                                                                                                                                                                                                                                             |
| 2.5      | AWS Certificate Manager deployment, DNS certificate validation and Route 53 domain access.                                                                                                                                                                                                                                                                           |
| 2.6      | Terraform-managed AWS monthly Budget, budget configuration and notification emails.                                                                                                                                                                                                                                                                                  |
| 2.7      | AWS Cost Explorer, encrypted RDS recovery snapshots, database decommissioning, recovery verification, cost optimization and infrastructure consistency.                                                                                                                                                                                                              |
| 2.8      | AWS Budget forecasted cost alert verification.                                                                                                                                                                                                                                                                                                                       |
| 2.9      | Terraform HTTPS infrastructure, Load Balancer target health, HTTP-to-HTTPS redirect, secure application access and ACM certificate attachment.                                                                                                                                                                                                                       |
| 2.10     | Post-HTTPS FinOps shutdown and final infrastructure consistency verification.                                                                                                                                                                                                                                                                                        |
| 2.11     | Ansible connectivity, system verification, Apache provisioning, HTTP response, idempotency and website deployment.                                                                                                                                                                                                                                                   |
| 2.12     | Automated Health API unit testing using Pytest.                                                                                                                                                                                                                                                                                                                      |
| 2.13     | GitHub Actions Continuous Integration, isolated testing configuration, dependency validation, syntax validation and automated application testing.                                                                                                                                                                                                                   |
| 2.14     | Docker image construction, sensitive file exclusion, Docker Scout assessments, PyJWT remediation, regression testing, operating system updates, container and runtime hardening, isolated Linux testing, application startup, Health API validation, PostgreSQL connectivity, Docker Compose recovery, Alembic migrations and end-to-end authentication integration. |
| 2.15     | Successful Continuous Delivery, Docker Hub authentication, Docker Buildx, Trivy vulnerability scanning, security gate enforcement, GHCR publication, image tagging, digest verification, source commit traceability and CI/CD architecture.                                                                                                                          |
| 2.16 | Recorded locally validated Kubernetes Foundations and application deployment, including PostgreSQL, Redis, Celery, FastAPI, Nginx, Traefik, persistent storage, application functionality and targeted network isolation. |

Additional evidence (Figures 164–178) covers ECR deployment, repository configuration, lifecycle management, GitHub OIDC, IAM policies, dual-registry delivery, container hardening and the development-stage vulnerability assessment.

The complete evidence descriptions and individual figures
are maintained in the dedicated screenshot documentation.

[View Complete Implementation Evidence](19-Screenshots.md)

[Browse Screenshot Directory](../../screenshots/)

## 21. Getting Started

### Prerequisites

For local application development:

- Git.
- Python.
- PostgreSQL.
- Python virtual environment.

For containerized application development:

- Docker.
- Docker Compose.

For infrastructure development:

- Terraform.
- AWS CLI.
- Configured AWS account.
- Ansible in a supported execution environment.

### Clone the Repository

```bash
git clone https://github.com/Jimokunbor/CloudOps-ServiceDesk.git
```

Navigate to the project:

```bash
cd CloudOps-ServiceDesk
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Install development dependencies when running automated tests:

```bash
python -m pip install -r requirements-dev.txt
```

### Application Configuration

Configure the required database connection, authentication
settings and supporting service environment variables.

Sensitive credentials must be generated and maintained
securely outside version-controlled source code.

Refer to the project configuration documentation before
starting the application.

### Database Migrations

Ensure PostgreSQL is running and the database connection
has been configured correctly.

```bash
alembic upgrade head
```

### Start the Application

```bash
uvicorn app.main:app --reload
```

### Swagger API Documentation

```text
http://127.0.0.1:8000/docs
```

### Run the Containerized Platform

Ensure Docker is running and the required environment
configuration has been completed.

```bash
docker compose up -d --build
```

Verify the container services:

```bash
docker compose ps
```

Inspect application and service logs:

```bash
docker compose logs
```

Stop the containerized platform:

```bash
docker compose down
```

### Automated Application Testing

Configure the required test environment before executing:

```bash
python -m pytest -v
```

### Build the Application Docker Image

```bash
docker build -f docker/app/Dockerfile -t cloudops-servicedesk:local .
```

### Published Container Image

Authorized users can retrieve the published application image
subject to GitHub package visibility and access permissions.

```bash
docker pull ghcr.io/jimokunbor/cloudops-servicedesk:latest
```

The application image requires its supporting services
and appropriate environment configuration.

### Infrastructure Provisioning

Terraform infrastructure configuration is maintained under:

```text
terraform/
```

Review the infrastructure documentation, AWS account
configuration, IAM permissions, execution plan and
potential cloud expenditure before provisioning resources.

[Complete Getting Started Guide](17-Getting-Started.md)

## 22. Development Roadmap

The project follows a structured 14-phase enterprise
development roadmap.

### Phase 1 — Project Foundation

Status: Completed

- Project structure.
- GitHub repository.
- Python virtual environment.
- FastAPI installation.
- Application configuration.
- PostgreSQL integration.
- SQLAlchemy ORM.
- Alembic migrations.
- User model.
- Database schema.
- Project documentation.

### Phase 2 — Authentication and Authorization

Status: Completed

- Password hashing.
- JWT authentication.
- OAuth2 security.
- Login API.
- User registration API.
- Current user endpoint.
- Role-Based Access Control.
- Protected API endpoints.
- Swagger API documentation.

### Phase 3 — IT Service Management

Status: Completed

- User management.
- Ticket management.
- Incident handling through the ticket workflow.
- Dashboard APIs.
- Logging.
- Testing.

### Phase 4 — Enterprise Backend Platform

Status: Completed

- Docker.
- Docker Compose.
- Nginx reverse proxy.
- Health Check API.
- Docker health checks.
- Structured logging.
- Environment configuration.
- Redis.
- Celery background tasks.
- AI service layer.
- Intelligent ticket analysis.

### Phase 5 — Infrastructure as Code

Status: Completed

- Terraform installation.
- AWS CLI.
- AWS provider.
- Variables.
- Local values.
- Outputs.
- Terraform initialization.
- Validation.
- Formatting.
- Execution planning.

### Phase 6 — AWS Enterprise Infrastructure

Status: Core Infrastructure Implemented and Validated

Completed:

- Enterprise networking.
- Enterprise security.
- Enterprise compute.
- Enterprise load balancing.
- Enterprise high availability infrastructure.
- Enterprise object storage.
- Enterprise database infrastructure.
- Enterprise secrets management.
- Enterprise systems management.
- Enterprise private networking.
- Enterprise DNS management.
- Enterprise certificate management.
- HTTPS infrastructure.

Planned enterprise infrastructure extensions:

- Amazon CloudWatch.
- Amazon SNS integration.
- Amazon CloudTrail.
- AWS X-Ray.
- AWS Web Application Firewall.
- Amazon Inspector.
- Amazon ElastiCache.
- Amazon EFS.
- AWS Backup strategy.
- Terraform remote state using Amazon S3.
- Collaborative Terraform state locking.

### Phase 7 — DevOps and Platform Engineering

Status: In Progress

Completed:

- Ansible.
- GitHub Actions Continuous Integration.
- Automated application testing.
- Docker security hardening.
- Docker Scout vulnerability assessments.
- Trivy vulnerability scanning.
- Container security gate enforcement.
- GitHub Container Registry.
- GitHub Actions Continuous Delivery.
- Container image publication.
- Container image integrity verification.
- CI/CD architecture and workflow documentation.
- Amazon ECR and GitHub OIDC integration.
- Verified dual-registry container delivery.

Development checkpoint: [Current Project Status](15-Project-Status.md).

Planned:

- Kubernetes.
- Helm.
- Argo CD (GitOps).
- Production deployment.

### Phase 8 — Observability and Monitoring

Status: Planned

- Prometheus.
- Grafana.
- Loki.
- Alertmanager.
- Infrastructure dashboards.
- Application metrics.
- Centralized log management.
- Distributed tracing using OpenTelemetry.

### Phase 9 — Enterprise IT Service Management

Status: Advanced Capabilities Planned

Core ticket management and ticket assignment have already
been implemented.

Remaining enterprise extensions:

- Knowledge base.
- Asset management.
- Change management.
- Problem management.
- Advanced ticket assignment.
- Ticket reassignment.
- Departments.
- Comments.
- Attachments.
- Advanced notifications.
- Email integration.
- SLA management.
- Escalation.
- Audit logs.
- Historical assignment tracking.
- Productivity reports.
- AI automatic assignment.
- AI provider integration.
- OpenAI or Azure OpenAI integration.
- Further AI prompt and configuration enhancements.

### Phase 10 — Production Readiness

Status: Partially Completed

Completed and validated within the current development scope:

- Development environment.
- Secrets management integration.
- Application security hardening.
- Container security hardening.
- Infrastructure validation.
- High availability infrastructure verification.
- Encrypted database recovery snapshot verification.
- AWS cost management and FinOps.
- AWS Budgets.
- Budget threshold alerts.
- Billing notifications.
- Forecasted cost alerts.
- AWS Cost Explorer.
- Cost monitoring.
- Resource cost analysis.
- Cost optimization.

Remaining production readiness activities:

- Complete high availability workload validation.
- Load testing.
- Chaos testing.
- Business continuity validation.
- Staging environment.
- Final production environment.
- Disaster recovery validation.
- Production performance optimization.

### Phase 11 — Repository and Documentation

Status: Ongoing

- Professional README.
- AWS enterprise documentation.
- Infrastructure documentation.
- Deployment documentation.
- Project roadmap.
- Architecture diagrams.
- Architecture Decision Records.
- Screenshot evidence.
- Automation scripts documentation.
- API documentation.

### Phase 12 — Professional Finishing

Status: Planned

- Custom Swagger UI.
- Responsive user dashboard.
- Technician dashboard.
- Administrator dashboard.
- Manager dashboard.
- Notification centre.
- Professional error pages.
- User profile management enhancements.
- Accessibility improvements (WCAG).
- CloudOps branding.
- Professional login screen.
- Company logo integration.
- Custom CSS.
- Custom JavaScript.
- Dark and light themes.
- Custom favicon.
- Enterprise landing page.

### Phase 13 — Enterprise Operations

Status: Planned

- Runbooks.
- Operational playbooks.
- Incident response procedures.
- On-call documentation.
- Maintenance procedures.
- Release management.
- Versioning strategy.
- Operational health dashboard.
- Standard Operating Procedures (SOPs).

### Phase 14 — Portfolio and Career Readiness

Status: Ongoing

- Production demonstration.
- Architecture walkthrough.
- Interview preparation.
- Project presentation.
- Technical portfolio.
- GitHub showcase.
- Project video demonstration.

[View Detailed Development Roadmap](16-Roadmap.md)

## 23. Repository Links

- [GitHub Repository](https://github.com/Jimokunbor/CloudOps-ServiceDesk)
- [GitHub Actions](https://github.com/Jimokunbor/CloudOps-ServiceDesk/actions)
- [Initial successful CI/CD workflow](https://github.com/Jimokunbor/CloudOps-ServiceDesk/actions/runs/49910528503)
- [Latest dual-registry delivery workflow](https://github.com/Jimokunbor/CloudOps-ServiceDesk/actions/runs/50705667650)
- [Project Documentation](../)
- [Implementation Evidence](19-Screenshots.md)
- [Development Roadmap](16-Roadmap.md)
- [AWS Enterprise Infrastructure](20-CloudOps-ServiceDesk-AWS-Enterprise.md)

### Container Registry

```text
ghcr.io/jimokunbor/cloudops-servicedesk
```

Amazon ECR: private repository `cloudops-servicedesk` in `eu-west-1`; authorized AWS access is required.

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Project summary

| Project property | Registered value |
| --- | --- |
| Name | CloudOps ServiceDesk |
| Identifier | cloudops-servicedesk |
| Version | 1.0.0 |
| License | MIT |
| Roadmap phases | 14 |

### Technology and dependency inventory

| Dependency | Pinned version | Requirements file |
| --- | --- | --- |
| alembic | 1.18.5 | requirements.txt |
| annotated-doc | 0.0.5 | requirements.txt |
| annotated-types | 0.8.0 | requirements.txt |
| anyio | 4.14.2 | requirements.txt |
| bcrypt | 4.0.1 | requirements.txt |
| cffi | 2.1.0 | requirements.txt |
| click | 8.4.2 | requirements.txt |
| colorama | 0.4.6 | requirements.txt |
| cryptography | 50.0.0 | requirements.txt |
| fastapi | 0.140.10 | requirements.txt |
| greenlet | 3.5.4 | requirements.txt |
| h11 | 0.16.0 | requirements.txt |
| idna | 3.18 | requirements.txt |
| Mako | 1.4.3 | requirements.txt |
| MarkupSafe | 3.0.3 | requirements.txt |
| passlib | 1.7.4 | requirements.txt |
| psycopg | 3.3.4 | requirements.txt |
| psycopg-binary | 3.3.4 | requirements.txt |
| pycparser | 3.0 | requirements.txt |
| pydantic | 2.13.4 | requirements.txt |
| pydantic_core | 2.46.4 | requirements.txt |
| PyJWT | 2.15.1 | requirements.txt |
| python-dotenv | 1.2.2 | requirements.txt |
| python-multipart | 0.0.32 | requirements.txt |
| six | 1.17.0 | requirements.txt |
| SQLAlchemy | 2.0.51 | requirements.txt |
| starlette | 1.3.1 | requirements.txt |
| typing-inspection | 0.4.2 | requirements.txt |
| typing_extensions | 4.16.0 | requirements.txt |
| tzdata | 2026.3 | requirements.txt |
| uvicorn | 0.51.0 | requirements.txt |
| redis | 6.4.0 | requirements.txt |
| celery | 5.5.3 | requirements.txt |
| email-validator | 2.4.0 | requirements.txt |
| dnspython | 2.9.2 | requirements.txt |
| pytest | 9.2.0 | requirements-dev.txt |
| httpx2 | 2.18.2 | requirements-dev.txt |
| httpcore2 | 2.18.2 | requirements-dev.txt |
| truststore | 0.10.5 | requirements-dev.txt |

### Registered milestone status

| Milestone | Roadmap phases | Status | Outstanding |
| --- | --- | --- | --- |
| Amazon Elastic Container Registry | 7 | accepted with residual risk | Continued vulnerability monitoring and remediation; Production security acceptance |
| Enterprise Documentation Reconstruction | 11 | in progress | Ongoing confidentiality review of remaining historical evidence |
| Automated Documentation Synchronisation | 7, 11 | validated | Not specified |
| Application Security Remediation | 2, 10 | validated | Not specified |
| Database Consistency Remediation | 3, 10 | validated | Not specified |
| Kubernetes, Helm and Argo CD | 7 | in progress | Advanced workload security and policy validation; Helm packaging and release validation; Argo CD, GitOps and CI/CD integration |
| AWS Cost Management and FinOps | 10 | validated | Ongoing cloud cost review; Production cost forecasting and validation |

<!-- END GENERATED: documentation-sync -->

## License

This project is licensed under the MIT License.

See the [LICENSE](../../LICENSE) file for details.

## Author

James Okunbor

Bachelor of Science (Honours) in Computing

Backend Engineering | Cloud Engineering | DevOps |
Infrastructure Engineering | Software Development

[GitHub Profile](https://github.com/Jimokunbor)
