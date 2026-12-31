# System Architecture

## 1. Introduction

I designed CloudOps ServiceDesk as a modular IT Service Management platform that separates application development, data management, infrastructure provisioning and automated software delivery.

The architecture has evolved from a Python backend into a containerized application platform supported by Terraform-managed AWS infrastructure and a secure dual-registry delivery pipeline.

This document describes the implemented architecture through the AWS OIDC and Amazon ECR integration milestone. Previously validated cloud infrastructure is distinguished from resources that are currently running. Future production architecture is documented separately.

## 2. Architectural Principles

I adopted the following principles throughout the development process:

- Separation of concerns and modular application design.
- RESTful API communication and validated data contracts.
- Stateless access tokens and role-based authorization.
- Relational data integrity and version-controlled database migrations.
- Asynchronous processing for suitable background workloads.
- Repeatable container builds and isolated testing environments.
- Infrastructure as Code and configuration management.
- Least-privilege access and security validation before image delivery.
- Cost-aware infrastructure lifecycle management.
- Scalability and high availability as architectural objectives.

## 3. Application Architecture

### 3.1 High-Level Request Flow

The application uses a layered architecture. Requests enter through the reverse proxy or the directly exposed development API. FastAPI routes each request to the appropriate endpoint and applies the relevant validation and authorization dependencies.

```text
Client / Swagger UI
    |
Nginx reverse proxy
    |
FastAPI endpoints and request validation
    |
Authentication and authorization where required
    |
Application services and business rules
    |
SQLAlchemy ORM
    |
PostgreSQL
```

AI assistance and asynchronous tasks are separate application paths. Redis is not an intermediary between SQLAlchemy and PostgreSQL.

### 3.2 Client and Reverse Proxy

Swagger UI provides an interactive interface for accessing and testing the REST API. Nginx forwards incoming HTTP requests to the FastAPI service within the container network.

A dedicated browser-based application, mobile interface and additional client integrations remain future extensions.

### 3.3 API and Validation Layer

Python provides the application programming language, while FastAPI implements endpoint routing, dependency injection and OpenAPI documentation. Pydantic schemas define request and response data contracts.

The API modules cover authentication, tickets, health checks and AI assistance. The detailed endpoint inventory is maintained in [API Reference](05-API-Reference.md).

### 3.4 Authentication and Authorization

The authentication architecture uses password hashing through Passlib and bcrypt, JWT access tokens and OAuth2 bearer-token handling. Protected endpoints use authentication dependencies to identify the current user and apply relevant role restrictions.

The role model includes User, Technician, Manager and Administrator. The presence of a role does not imply that every planned permission or management operation has been implemented.

Registration, login, authenticated identity retrieval and administrator access restriction have been validated in the containerized environment. Unauthorized administrator access returned HTTP 403 during integration testing.

### 3.5 Business Services

The service layer separates application operations from API routing and database configuration. Its responsibilities include authentication, ticket management, assignment, lifecycle operations and supporting business rules.

The ticket lifecycle is represented by New, Assigned, In Progress, Resolved and Closed states. Advanced ITSM workflows and complete operational reporting remain extensions of the current application scope.

### 3.6 Data Access and Persistence

SQLAlchemy maps Python models to relational database records and manages database sessions. PostgreSQL stores persistent application data, including users and tickets. UUID identifiers and relational associations support record identification and ownership.

Alembic maintains the database schema through version-controlled migrations. Containerized database migration execution and schema consistency have been validated.

The application uses PostgreSQL for its normal runtime. The GitHub Actions testing job uses an isolated SQLite in-memory database; this does not replace PostgreSQL in the application architecture.

## 4. Artificial Intelligence Architecture

I introduced a modular AI service layer to support ticket classification, summarization and priority recommendations. The architecture separates API integration, service logic, schemas, configuration, prompts and provider abstraction.

```text
AI API endpoint
    |
AI service layer
    |
Provider abstraction and prompt configuration
    |
Configured analysis implementation
```

Module imports, API documentation and initial AI service operation have been validated. External OpenAI or Azure OpenAI connectivity and automated AI-driven ticket assignment are not classified as completed.

The AI service is an application feature and is separate from development editor tooling.

## 5. Background Processing Architecture

Redis and Celery provide asynchronous processing independently of the normal relational database request path.

```text
FastAPI / application service
    |
Task submission
    |
Redis message broker
    |
Celery worker
    |
Background task execution
```

Redis provides message transport for queued tasks. Celery consumes and executes registered tasks outside the synchronous API request flow. Worker connectivity, task registration, submission and successful execution have been validated.

The implementation provides a foundation for background notifications and additional asynchronous workloads. A comprehensive caching strategy and external notification delivery are not assumed to be complete.

## 6. Containerized Runtime Architecture

### 6.1 Docker and Docker Compose

I packaged the application using Docker and integrated the supporting services using Docker Compose. This provides a repeatable local environment with service networking, environment configuration and persistent database storage.

The runtime consists of:

- Nginx for reverse proxy services.
- FastAPI for application execution.
- PostgreSQL for relational data persistence.
- Redis for background task messaging.
- Celery for asynchronous task execution.

The application delivery image and the dedicated testing image serve different purposes. The testing image supports isolated regression testing without adding unnecessary development dependencies to the delivery image.

### 6.2 Service Communication

```text
Client -> Nginx -> FastAPI -> PostgreSQL
                      |
                      +-> Redis -> Celery worker
                      |
                      +-> AI service layer
```

Docker Compose provides the network through which the services communicate. Database operations use the application data-access layer, while queued tasks use Redis. Persistent database storage is managed separately from the application container lifecycle.

### 6.3 Health and Logging

The platform includes a Health API, Docker health checks and structured application logging. These support startup verification, service inspection and operational troubleshooting.

Centralized log aggregation, dedicated metrics dashboards and distributed tracing remain future observability milestones.

## 7. Infrastructure as Code

I use Terraform and the AWS CLI to define and manage AWS infrastructure through version-controlled configuration. The Terraform configuration separates networking, compute, identity, security, storage, database, DNS, certificates, monitoring-related configuration, budgets and container registry resources.

The infrastructure workflow includes initialization, formatting, validation, execution planning, provisioning, verification and state management. Infrastructure changes are reviewed before application to the AWS account.

Ansible complements Terraform by automating server configuration. Apache provisioning, demonstration website deployment and idempotency validation have been completed. This does not constitute deployment of the full containerized ITSM platform to AWS.

Remote state and collaborative locking require separate implementation verification before being classified as operational.

## 8. AWS Infrastructure Architecture

### 8.1 Networking and Security Boundaries

Amazon VPC provides the isolated network foundation. Public and private subnets, Internet Gateway, NAT Gateway, route tables and Security Groups define network connectivity and access boundaries.

The Internet Gateway supports internet connectivity for appropriately configured public resources. The NAT Gateway supports outbound internet access from private networks without requiring direct inbound internet access to private workloads.

The project also includes previously validated S3 Gateway VPC Endpoint and VPC Peering configurations. These demonstrate private service access and connectivity between VPC networks.

### 8.2 Compute and Load Balancing

Amazon EC2 provides virtual compute resources. Terraform User Data and Ansible have been used to demonstrate automated web server provisioning.

The Application Load Balancer, target groups, health checks, launch templates and Auto Scaling Groups establish the foundation for distributing traffic and managing compute capacity.

The following represents the previously validated demonstration website architecture at a logical level:

```text
Client
    |
Route 53 DNS
    |
Application Load Balancer (HTTPS / ACM)
    |
Target group
    |
EC2 web server targets
```

HTTP-to-HTTPS redirection and secure website access were validated. The diagram does not represent a currently running production deployment of the FastAPI platform or a verified production resilience test.

### 8.3 Storage and Database Services

Amazon S3 provides object storage. The implemented infrastructure includes bucket versioning, server-side encryption and lifecycle configuration.

Amazon RDS PostgreSQL was provisioned and validated as a managed relational database foundation. An encrypted recovery snapshot was preserved before controlled database decommissioning for cost management.

The local PostgreSQL container and the previously validated RDS infrastructure are distinct environments. A live production connection between the delivered application image and RDS is not claimed.

### 8.4 Identity, Secrets and Administration

AWS IAM roles, instance profiles and managed policies support controlled infrastructure access. AWS Secrets Manager provides the foundation for managing sensitive configuration independently of source code.

AWS Systems Manager and Session Manager were validated for managed EC2 administration. This reduces reliance on direct SSH access for supported administrative operations.

### 8.5 DNS and TLS

Route 53 provides DNS management, including hosted zones and alias records. AWS Certificate Manager provides TLS certificate management and DNS-based validation.

The ACM certificate was integrated with the Application Load Balancer HTTPS listener. Secure access and HTTP redirection were verified before temporary testing infrastructure was removed.

### 8.6 Infrastructure Lifecycle and FinOps

I provision cloud resources when required for implementation and verification, preserve necessary recovery resources and remove unnecessary infrastructure after validation.

AWS Budgets, threshold notifications, forecast alerts and Cost Explorer support cost visibility. Budget notifications are not automatic spending limits.

The existence of Terraform configuration or historical deployment evidence does not mean every resource is currently running. Retained resources, including snapshots and container images, may continue to incur charges.

## 9. Application Testing and Container Security

I introduced automated application testing and container security validation before publishing delivery images.

The testing architecture includes Pytest authentication and Health API tests, isolated test configuration and a dedicated Docker testing image. The documented containerized regression test run completed 12 tests successfully.

Docker Scout assessments supported dependency remediation and container hardening. The hardened runtime was validated through application startup, database connectivity, schema migrations, authentication and background task execution.

Trivy is integrated into the delivery workflow to report high and critical vulnerabilities and block publication when fixable vulnerabilities at those severity levels are detected.

Unfixed vulnerabilities remain visible in the report. Passing the security gate does not establish that the image is vulnerability-free.

## 10. Continuous Integration and Delivery Architecture

### 10.1 Continuous Integration

GitHub Actions runs the Python validation job for pushes and pull requests targeting the main branch and supports manual workflow execution.

The job uses an Ubuntu runner, Python, an isolated SQLite database and a dynamically generated authentication secret. It installs development dependencies, checks dependency consistency, compiles Python source files and runs Pytest.

### 10.2 Continuous Delivery

The delivery job depends on successful Python validation. Publication is restricted to main-branch pushes and manual executions on main.

```text
GitHub repository
    |
Python validation and automated tests
    |
Docker Buildx image construction
    |
Trivy vulnerability report and security gate
    |
Validated application image
    |
    +-> GHCR publication and integrity verification
    |
    +-> AWS OIDC authentication
            |
         ECR publication and integrity verification
    |
Dual-registry delivery summary
```

The diagram represents logical delivery stages. The workflow publishes to GHCR before obtaining AWS credentials and publishing to ECR.

Docker Hub authentication supports the build workflow. Docker Hub is not a delivery destination in the current pipeline.

### 10.3 GitHub Container Registry

The validated image is published to `ghcr.io/jimokunbor/cloudops-servicedesk` using the GitHub workflow token and restricted package publication permissions.

The workflow generates a latest tag and a source commit SHA tag. It retrieves the published digest, pulls the image and verifies the image ID and source revision against the validated local image.

### 10.4 AWS OIDC Federated Authentication

I integrated GitHub OpenID Connect with AWS IAM to allow the delivery workflow to obtain temporary AWS credentials rather than relying on permanent AWS access keys in GitHub secrets.

```text
GitHub Actions OIDC identity
    |
AWS IAM OIDC identity provider and role trust policy
    |
AWS STS temporary role credentials
    |
Authorized Amazon ECR operations
```

The delivery job has permission to request an OIDC token and assumes the configured AWS IAM role for a 900-second session. The workflow verifies the assumed-role identity before authenticating to ECR.

Application JWT authentication and GitHub OIDC federation serve different security purposes. JWT authentication controls application access; OIDC federation controls the delivery workflow's AWS access.

### 10.5 Amazon Elastic Container Registry

Terraform defines the private `cloudops-servicedesk` ECR repository in the AWS Ireland region (`eu-west-1`). Its configuration includes:

- Immutable image tags.
- AES-256 encryption at rest.
- Basic vulnerability scanning on push.
- A lifecycle policy retaining the two most recently pushed images.
- Protection against forced repository deletion while images remain.

The workflow generates a unique image tag using the source commit SHA, workflow run ID and run attempt. This supports traceability and avoids immutable-tag conflicts during reruns.

The same locally validated image is tagged and published to both registries without rebuilding. Each registry's digest, pulled image ID and source revision are verified. The workflow checks both digest formats; it does not explicitly compare the two manifest digests for equality.

### 10.6 Delivery Verification and Scope

The original GHCR delivery milestone was validated in workflow run 8. The subsequent AWS OIDC and ECR integration was validated in workflow run 14, associated with commit `72cb8ac`.

- [Original GHCR delivery run](https://github.com/Jimokunbor/CloudOps-ServiceDesk/actions/runs/49910528503)
- [Dual-registry delivery run](https://github.com/Jimokunbor/CloudOps-ServiceDesk/actions/runs/50705667650)
- [Implementation evidence](19-Screenshots.md)

I completed the development-stage ECR vulnerability assessment and retained documented residual security risks. Automatic deployment of the complete application to a live production environment remains a separate milestone.

## 11. Security Architecture

Security controls are applied at multiple architectural boundaries:

- Application: password hashing, access-token validation and role restrictions.
- Database: relational integrity, controlled connection configuration and recovery snapshots for the validated RDS environment.
- Container: sensitive file exclusion, dependency remediation, runtime hardening and isolated tests.
- Network: public and private subnet separation, Security Groups and controlled routing.
- Cloud identity: IAM roles, instance profiles, OIDC federation and temporary credentials.
- Transport: ACM certificates, HTTPS and HTTP-to-HTTPS redirection in the validated AWS demonstration environment.
- Delivery: restricted workflow permissions, secret handling, vulnerability gates and image integrity verification.

These controls improve the security of the current implementation but do not constitute a complete production security certification. Further threat modelling, operational security testing and production readiness validation remain necessary.

## 12. Version Control and Engineering Workflow

Git provides source control, while GitHub hosts the repository and executes the automated validation and delivery workflow. GitHub Desktop supports local repository management.

I maintain implementation evidence, technical documentation and source changes alongside the development milestones. Changes are reviewed and validated before committing and publishing them to the repository.

## 13. Planned Architecture Extensions

### 13.1 Kubernetes and GitOps

I implemented and locally validated a multi-node Kubernetes
development environment using Kind. The cluster consists of one
control plane and two worker nodes running Kubernetes 1.36.4.

The architecture uses containerd as its container runtime, Calico
3.33.1 for container networking, CoreDNS for internal service
discovery and the existing local-path provisioner for persistent
storage.

The Kubernetes API server is bound to the local loopback interface.
The pod network uses `10.244.0.0/16`, while the service network uses
`10.96.0.0/12`. Calico provides VXLAN-based cross-node networking.

I validated declarative workload deployment, internal ClusterIP
Services, cross-node HTTP communication, DNS resolution, dynamic
storage provisioning and persistent data preservation after automatic
pod replacement.

The reusable cluster and validation manifests are maintained under
`kubernetes/cluster/` and `kubernetes/validation/`.

I subsequently deployed CloudOps ServiceDesk into the local
Kubernetes environment using immutable container image references.

The application architecture includes:

| Workload | Kubernetes resource | Namespace |
| --- | --- | --- |
| FastAPI | Deployment | cloudops-app |
| Celery worker | Deployment | cloudops-app |
| PostgreSQL | StatefulSet | cloudops-app |
| Redis | StatefulSet | cloudops-app |
| Nginx | Deployment | cloudops-app |
| Traefik | Deployment | cloudops-ingress |
| Metrics Server | Deployment | kube-system |

Local HTTP requests enter Traefik through a temporary loopback-only
port-forward. The Ingress rule for `cloudops.localhost` routes traffic
through an ExternalName Service to the existing Nginx Service.
Nginx forwards requests to the FastAPI Service at `app:8000`.

PostgreSQL and Redis use dedicated PersistentVolumeClaims of 2 GiB and
1 GiB respectively. The initial Alembic migration Job established revision
`202612250001`, and independent schema comparison detected zero differences.

Application configuration is provided through ConfigMaps and Kubernetes
Secrets. The Traefik ServiceAccount is restricted from accessing
application Secrets. Targeted Calico NetworkPolicy tests verified
permitted and rejected connections across the application architecture.

The current application health endpoint can enqueue a background task.
I therefore used side-effect-free workload probes rather than repeatedly
invoking that endpoint.

I subsequently validated Kubernetes reliability and scalability.
FastAPI uses two baseline replicas distributed across both worker
nodes. The Horizontal Pod Autoscaler manages between two and four
replicas using a 60 percent CPU utilisation target.

I configured topology spread constraints, disruption protection,
controlled rolling updates, native rollback and graceful Pod
termination. Metrics Server provides CPU and memory measurements
through trusted kubelet certificates and a verified aggregated
API TLS connection.

The single-control-plane cluster, single-replica dependencies and
node-dependent storage do not provide production high availability.
Application-facing production TLS, comprehensive security acceptance,
Helm and Argo CD remain outstanding. The local environment does not
represent an Amazon EKS or production deployment.

### 13.2 Observability

Prometheus is planned for metrics collection, Grafana for dashboards and Loki for centralized log aggregation. Alertmanager and OpenTelemetry are additional roadmap components for alerting and distributed telemetry.

Existing health checks, structured logging and Metrics Server
provide the current operational foundation. Resource metrics support
Kubernetes autoscaling but do not replace a complete observability
platform. Terraform monitoring-related files do not independently
establish a completed monitoring deployment.

### 13.3 Production Deployment

The future production environment will require an approved workload architecture, secure registry access, application configuration, database connectivity, persistent storage, health probes, monitoring and controlled release procedures.

Controlled load testing and workload resilience have been
validated locally. Production-scale testing, disaster recovery
exercises, staging validation and production operational readiness
remain outstanding.

## 14. Architecture Documentation and Evidence

The following documents provide supporting implementation details:

- [Project Overview](01-Project-Overview.md)
- [README Master Draft](02-README-Master-Draft.md)
- [Project Structure](04-Project-Structure.md)
- [Authentication](06-Authentication.md)
- [Database Design](08-Database-Design.md)
- [Security](09-Security.md)
- [DevOps](10-DevOps.md)
- [Infrastructure](11-Infrastructure.md)
- [Deployment](12-Deployment.md)
- [AI Integration](14-AI-Integration.md)
- [Project Status](15-Project-Status.md)
- [Roadmap](16-Roadmap.md)
- [Screenshots](19-Screenshots.md)
- [AWS Enterprise Infrastructure](20-CloudOps-ServiceDesk-AWS-Enterprise.md)

I maintain architecture implementation evidence in the [Screenshot Register](19-Screenshots.md), including ECR provisioning, lifecycle configuration, OIDC federation and IAM trust relationships.

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Source-derived architecture inventory

| Source-derived component | Count |
| --- | --- |
| API route declarations | 18 |
| Python classes | 38 |
| Database migrations | 5 |
| Docker Compose services | 5 |
| Terraform resources | 60 |
| GitHub Actions workflows | 2 |

Source declarations do not establish live deployment or operational acceptance.

<!-- END GENERATED: documentation-sync -->

## 15. Document Status

This architecture document is actively maintained. Its current scope covers the application foundation, containerized runtime, previously validated AWS infrastructure, configuration management, automated testing, container hardening, secure dual-registry delivery and locally validated Kubernetes Foundations, application deployment, reliability and scalability.

Future architecture components will be incorporated after implementation and verification rather than being presented as completed in advance.
