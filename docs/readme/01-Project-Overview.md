# Project Overview

## 1. Introduction

CloudOps ServiceDesk is an enterprise-style Information Technology Service Management (ITSM) platform that I am developing to demonstrate practical software engineering, cloud engineering and DevOps skills.

I designed the platform around a service desk workflow in which users submit IT support requests, technicians manage assigned tickets and administrators oversee support operations through role-based access control.

My approach extends beyond backend development. I am building and validating the application, database, container environment, cloud infrastructure and software delivery pipeline as connected parts of the same engineering project.

## 2. Business Problem

Organisations depend on reliable IT support to maintain business continuity. Fragmented support processes, manual ticket assignment, inconsistent access controls and limited operational visibility can make incidents difficult to manage.

CloudOps ServiceDesk addresses these problems through a structured ticket management API, controlled access to application resources and a consistent approach to infrastructure provisioning and software delivery.

## 3. Project Objectives

- Develop a maintainable REST API with secure authentication and authorization.
- Implement ticket management and role-based support workflows.
- Maintain a relational database with version-controlled schema migrations.
- Integrate background processing, caching, health checks and application logging.
- Introduce AI-assisted ticket management through a dedicated service layer.
- Build reproducible container environments and automate application testing.
- Provision AWS infrastructure using Terraform and automate server configuration using Ansible.
- Establish secure, traceable container delivery through GitHub Actions.
- Manage infrastructure costs throughout development and testing.
- Extend the platform towards container orchestration, observability and production deployment.

## 4. Application Foundation

### 4.1 Backend Engineering

I developed the backend using Python and FastAPI, separating API routes, business services, database models, request and response schemas, security dependencies and application configuration.

The API uses OpenAPI and Swagger UI for documentation and interactive testing. Dedicated health endpoints support application availability checks.

### 4.2 Authentication and Authorization

The authentication layer supports user registration, login, password hashing, JWT access tokens, bearer authentication and retrieval of the authenticated user's profile.

Role-Based Access Control (RBAC) separates application permissions through defined user roles and protected API endpoints. Authentication and access restrictions are included in automated security testing.

### 4.3 Ticket Management

The ticket management layer provides the foundation for creating and retrieving support tickets, assigning tickets to technicians, tracking ownership and managing ticket status. Ticket models, schemas and services separate data persistence from application workflows.

Further service desk capabilities are maintained in the project roadmap.

### 4.4 Database Engineering

I integrated PostgreSQL with SQLAlchemy ORM and Alembic to manage relational data and database schema changes. The user and ticket models use UUID identifiers and relationships for ticket ownership and assignment.

Database migrations support repeatable schema initialization and controlled changes across application environments.

### 4.5 Background Processing and Logging

Redis provides the supporting in-memory service and message broker for Celery. Background task processing allows work to be handled outside the main API request cycle.

Structured application logging, environment-specific configuration and health checks support development, troubleshooting and runtime verification.

### 4.6 Artificial Intelligence Integration

I introduced a modular AI service layer with provider abstraction, configuration, prompts, schemas and dedicated API endpoints for ticket classification, summarization and priority recommendation.

The internal service layer has been tested through Swagger UI. Integration with an external large language model provider remains a future extension.

## 5. Containerization and Security

I packaged the application using Docker and Docker Compose to provide a reproducible multi-container environment containing FastAPI, PostgreSQL, Redis, Celery and Nginx.

Nginx provides reverse proxy routing, while container networking, persistent storage and health checks support the local application environment.

The container hardening phase included dependency remediation, sensitive-file exclusion, image vulnerability scanning, isolated Linux container testing and runtime verification. Separate application and testing Dockerfiles support delivery and automated testing requirements.

Database migration, application health and authentication integration were verified as part of the hardened container validation process.

## 6. AWS Infrastructure Engineering

I used Terraform to define, provision and manage AWS infrastructure in a repeatable manner. The following capabilities were implemented and exercised during the infrastructure development phases. Historical deployment evidence does not imply that every resource remains running today.

### 6.1 Networking and Access Control

- Amazon VPC with public and private subnets.
- Internet Gateway, NAT Gateway and route tables.
- Security groups, IAM roles and instance profiles.
- Amazon S3 gateway VPC endpoint and VPC peering configuration.
- AWS Systems Manager and Session Manager integration.

### 6.2 Compute and Traffic Management

- Amazon EC2 and Apache web server provisioning.
- Application Load Balancer, listeners and target group health checks.
- Launch templates and Auto Scaling Group configuration.
- Public access verification of the CloudOps ServiceDesk landing page.

### 6.3 Storage and Database Services

- Amazon S3 with versioning, encryption and lifecycle configuration.
- Amazon RDS PostgreSQL with private networking and security controls.
- AWS Secrets Manager integration for database credentials.
- RDS recovery snapshot creation and preservation during database decommissioning.

### 6.4 DNS and HTTPS

I configured Amazon Route 53 hosted zones and DNS records, integrated AWS Certificate Manager (ACM) and verified HTTPS access through the Application Load Balancer, including HTTP-to-HTTPS redirection.

This phase validated the cloud web infrastructure and landing page. It did not establish a permanent production deployment of the complete FastAPI platform.

### 6.5 FinOps and Infrastructure Lifecycle

I introduced Terraform-managed AWS budgets, cost alerts and Cost Explorer reviews to monitor infrastructure expenditure.

After completing selected infrastructure tests, I decommissioned resources where appropriate, preserved database recovery snapshots and verified the resulting Terraform state. This approach allows infrastructure capabilities to be tested without unnecessarily maintaining all resources continuously.

## 7. Configuration Management

I used Ansible to demonstrate automated system verification, Apache provisioning and deployment of the CloudOps ServiceDesk website.

Connectivity checks, HTTP response verification and repeated playbook execution were used to validate configuration consistency and idempotency.

## 8. Continuous Integration and Continuous Delivery

### 8.1 Continuous Integration

I configured GitHub Actions to validate application changes through an isolated Ubuntu-based testing environment. The workflow runs on pushes and pull requests targeting the main branch and supports manual execution.

The validation job uses Python, an in-memory SQLite database and a temporary authentication secret. It installs development dependencies, checks dependency consistency, compiles Python source files and runs automated Pytest tests.

### 8.2 Container Build and Security Validation

The delivery job runs after successful application validation and is restricted to main-branch pushes and manual executions on the main branch.

Docker Buildx builds the Linux application image once for security validation. Trivy reports high and critical vulnerabilities, including those without available fixes. A separate security gate prevents publication when fixable high or critical vulnerabilities are detected.

Passing this gate does not mean that the image contains no vulnerabilities.

### 8.3 Dual-Registry Container Delivery

I extended the delivery pipeline to publish the same validated application image to GitHub Container Registry (GHCR) and Amazon Elastic Container Registry (ECR), without rebuilding the image between publications.

GHCR uses latest and source-commit tags. ECR uses a unique tag containing the source commit, workflow run identifier and run attempt.

The workflow verifies each registry image digest, compares the published image ID with the locally validated image ID and checks the source revision recorded in the image metadata.

### 8.4 AWS Federated Authentication

GitHub Actions uses OpenID Connect (OIDC) to assume a dedicated AWS IAM role and obtain temporary credentials instead of relying on permanent AWS access keys in GitHub.

The delivery workflow requests a 900-second role session and verifies the assumed role identity before authenticating with Amazon ECR.

### 8.5 Amazon ECR Configuration

I defined the private ECR repository in Terraform in the Europe (Ireland) region, `eu-west-1`.

The repository configuration includes immutable image tags, AES-256 encryption, vulnerability scanning on push, resource tagging and a lifecycle policy configured to retain the two most recently pushed images.

I verified application validation, container security checks, AWS OIDC authentication and dual-registry publication. I subsequently completed the development-stage ECR vulnerability assessment and recorded the remaining security risks. Production security acceptance remains outstanding.

## 9. Current Development Status

The application foundation, container environment, AWS infrastructure exercises, configuration management, automated testing and secure container delivery workflow have been implemented.

The latest implementation checkpoint is commit `72cb8ac`, which hardens the container runtime and finalizes the AWS OIDC delivery workflow. The subsequent documentation formatting commit does not introduce new application capabilities.

The project remains under active development. The current delivery pipeline publishes validated images to container registries; it does not automatically deploy the complete application to a live production environment.

## 10. Planned Development

The remaining roadmap includes:

- Extended user administration, ticket workflows, SLA management, reporting, search, notifications and audit capabilities.
- Additional authentication and security enhancements, including MFA, SSO and refresh-token support.
- Application integration with cloud storage and managed database services for production use.
- Kubernetes orchestration, including workload resilience and scaling, with Amazon EKS as a planned AWS option.
- Prometheus, Grafana and Loki integration for metrics, dashboards and centralized logging.
- Further AWS monitoring, audit and security controls, including CloudWatch, CloudTrail and AWS WAF.
- Automated production deployment, operational recovery and end-to-end production validation.

## 11. Development Approach

I follow a milestone-based engineering process:

1. Analyse requirements and define the implementation scope.
2. Review the existing architecture and source code.
3. Design and implement the required changes.
4. Test functionality, integration and security.
5. Verify the results and capture relevant evidence.
6. Review infrastructure costs and resource lifecycle requirements.
7. Update technical documentation.
8. Commit and push validated changes to GitHub.

This process keeps implementation, verification and documentation aligned throughout development.

## 12. Intended Audience

CloudOps ServiceDesk is an engineering portfolio project intended for technical recruiters, hiring managers, software engineers, cloud engineers, DevOps engineers and other infrastructure and platform engineering professionals.

It also provides a practical reference for developers studying the relationship between application engineering, cloud infrastructure and software delivery.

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

### Registered milestone status

| Milestone | Roadmap phases | Status | Outstanding |
| --- | --- | --- | --- |
| Amazon Elastic Container Registry | 7 | accepted with residual risk | Continued vulnerability monitoring and remediation; Production security acceptance |
| Enterprise Documentation Reconstruction | 11 | in progress | Ongoing confidentiality review of remaining historical evidence |
| Automated Documentation Synchronisation | 7, 11 | validated | Not specified |
| Application Security Remediation | 2, 10 | validated | Not specified |
| Database Consistency Remediation | 3, 10 | validated | Not specified |
| Kubernetes, Helm and Argo CD | 7 | in progress | Kubernetes environment and cluster validation; CloudOps ServiceDesk Kubernetes deployment; Workload reliability and security validation; Helm packaging and release validation; Argo CD, GitOps and CI/CD integration |
| AWS Cost Management and FinOps | 10 | validated | Ongoing cloud cost review; Production cost forecasting and validation |

<!-- END GENERATED: documentation-sync -->

## 13. Related Documentation

- [System Architecture](03-System-Architecture.md)
- [Project Structure](04-Project-Structure.md)
- [Security](09-Security.md)
- [DevOps](10-DevOps.md)
- [Infrastructure](11-Infrastructure.md)
- [Deployment](12-Deployment.md)
- [Project Status](15-Project-Status.md)
- [Roadmap](16-Roadmap.md)
- [Implementation Evidence](19-Screenshots.md)
- [AWS Enterprise Infrastructure](20-CloudOps-ServiceDesk-AWS-Enterprise.md)
