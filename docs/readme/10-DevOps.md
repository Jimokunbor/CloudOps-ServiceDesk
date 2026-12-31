# DevOps

## 1. Introduction

I am developing CloudOps ServiceDesk using an incremental DevOps approach that integrates application development, testing, configuration management, infrastructure provisioning, container delivery and technical documentation. My objective is to establish a reproducible engineering workflow while maintaining a clear distinction between implemented capabilities, validated milestones and planned production services.

## 2. DevOps Objectives

- Automate repeatable engineering activities.
- Maintain version-controlled application and infrastructure configuration.
- Validate application changes before container delivery.
- Reduce unnecessary infrastructure costs and operational risks.
- Maintain accurate implementation evidence and documentation.
- Prepare the platform for future production deployment and operational monitoring.

## 3. Version Control and Development Workflow

I use Git and GitHub to maintain the application, infrastructure definitions, automation scripts and documentation. Development progresses through incremental implementation, validation, evidence collection and descriptive commits.

The main branch is the established container delivery branch. GitHub Actions also validates pull requests targeting main. Documentation and screenshots are maintained alongside the implementation rather than treated as separate deliverables.

## 4. Application and Database Engineering

The backend uses FastAPI, Pydantic, SQLAlchemy and PostgreSQL. The application includes authentication, role definitions, ticket management, API documentation and an initial AI service abstraction.

Alembic provides version-controlled database schema evolution. The migration chain establishes the users and tickets tables, ticket status enumeration, technician assignment relationship and user role enumeration.

The database configuration is shared between the application and Alembic. Database sessions are created through SQLAlchemy and closed after use. Application authorization remediation has passed local regression validation. Database enumeration and migration consistency remain further development activities.

## 5. Containerization

I introduced Docker and Docker Compose to establish a consistent multi-service development environment.

| Service | Responsibility |
| --- | --- |
| FastAPI | Application API |
| PostgreSQL 17 | Relational data storage |
| Redis 7 | Background task broker and supporting services |
| Celery | Background task processing |
| Nginx | Reverse proxy |

The Compose configuration defines persistent PostgreSQL and Redis volumes, service dependencies, restart policies and an application HTTP health check. The development configuration also uses source bind mounts and environment files. These settings require separate production review, particularly database readiness, network exposure and secret handling.

The Celery notification task demonstrates background processing; external notification delivery is not yet implemented. The application health endpoint is not a comprehensive dependency readiness probe.

## 6. Configuration Management with Ansible

I implemented Ansible to demonstrate repeatable server configuration and automated website provisioning.

### 6.1 Ansible Configuration and Inventory

- `ansible/ansible.cfg` defines the inventory location, roles path, host key checking and Python interpreter discovery settings.
- `ansible/inventory/hosts.ini` defines a local managed host using a local connection and `/usr/bin/python3`.
- The current playbooks target the local environment rather than a production fleet.

### 6.2 Managed Environment Verification

The `ansible/playbooks/system_verification.yml` playbook gathers system facts, reports the operating system and Python version, and verifies managed host connectivity using the Ansible ping module.

### 6.3 Automated Apache Provisioning

The `ansible/playbooks/apache_provisioning.yml` playbook uses privilege escalation to install Apache, enable and start its service, and establish the website directory structure.

The playbook deploys the Jinja2 homepage template, stylesheet, image assets and JavaScript gallery. File ownership and permissions are explicitly configured. The final task ensures that Apache is running.

### 6.4 Configuration Validation

The declarative tasks support repeatable configuration and idempotent operation. Previous project validation included connectivity, website HTTP verification and repeat execution. The HTTP verification is separate from the current playbook, which checks service state rather than issuing an HTTP request.

Ansible is an implemented configuration management capability. Automated production application deployment through Ansible remains future work.

## 7. Infrastructure as Code

I use Terraform to define AWS infrastructure through version-controlled configuration, variables, local values, resource dependencies and outputs.

The infrastructure implementation includes:

- VPC, public and private subnets, internet gateway, NAT gateway and route tables.
- Security groups, IAM roles and instance profiles.
- EC2 web server provisioning through user data.
- Application Load Balancer, target groups, launch templates and Auto Scaling.
- S3 storage, encryption, versioning and lifecycle configuration.
- RDS PostgreSQL, private subnet placement and encrypted storage.
- Secrets Manager and Systems Manager integration at the infrastructure level.
- S3 gateway endpoint and VPC peering.
- Route 53 DNS, ACM certificate validation and HTTPS redirection.
- AWS budget configuration and cost management.
- Amazon ECR and GitHub federated IAM access.

These definitions represent infrastructure engineering work, including previously validated resources that were subsequently decommissioned. They do not establish that all resources are currently running or that the FastAPI application is deployed in production.

## 8. Automated Testing

I expanded the application regression suite to 299 tests covering JWT authentication, account security, registration, secure logging, ticket authorization, database-backed visibility, HTTP workflow validation and protected AI endpoints. The 47 documentation automation tests also passed locally.

I previously validated the test suite in an isolated Docker test environment. The GitHub Actions workflow also executes the tests as part of application validation.

The current suite is a regression foundation rather than comprehensive end-to-end coverage. Additional authorization, ticket workflow, database integration and deployment tests remain necessary.

## 9. Container Image Hardening

The application Dockerfile uses Python 3.14.11 on Debian Slim Trixie. The build applies available operating system package updates, removes package indexes and validates installed Python dependencies.

A dedicated non-root user and group with ID 10001 execute the application. The image provides a restricted logging directory and removes pip after dependency installation.

The Docker build context excludes environment files, private keys, certificates, Terraform state, local databases, logs, tests and unnecessary documentation. Git exclusion rules provide additional repository protection.

The image is hardened relative to the earlier development image. Production runtime restrictions, base image digest pinning and further secret handling reviews remain planned improvements.

## 10. Continuous Integration

The workflow at `.github/workflows/ci.yml` runs for pushes and pull requests targeting main and supports manual execution.

Application validation uses Ubuntu 24.04 and Python 3.14.11. The workflow installs development requirements, checks dependency consistency, compiles application and test modules and runs Pytest.

The Python application validation environment uses an in-memory SQLite database configuration and a generated masked JWT secret. Repository checkout does not persist credentials. The workflow defaults to read-only repository content permissions.

### PostgreSQL Migration Validation

I added an independent PostgreSQL Migration Validation job using a temporary PostgreSQL 17 service container. It executes `scripts/database/validate_migrations.py` against an isolated synthetic testing database.

The validation covers the historical migration chain, unsupported status rejection, transaction rollback, record-preserving upgrade and downgrade, schema consistency and complete database reconstruction. The validation script rejects the original application database as a test target.

Container delivery now requires successful Python application validation, PostgreSQL migration validation and an eligible delivery scope. Documentation-only changes continue to avoid unnecessary image publishing. Local workflow and migration validation passed, followed by successful GitHub-hosted execution of the PostgreSQL quality gate in CI/CD run 51702622468. The existing application validation and container delivery jobs also completed successfully.

## 11. Continuous Delivery

The delivery job depends on successful application validation. It runs for main branch pushes and manual executions on main, rather than ordinary pull request validation.

The workflow builds a Linux AMD64 application image once and uses that image for delivery to GitHub Container Registry and Amazon ECR. OCI metadata records the source repository and revision.

### 11.1 Container Vulnerability Gate

Trivy produces a report of high and critical vulnerabilities, including findings without available fixes. A separate gate fails delivery when fixable high or critical vulnerabilities are detected.

Passing the gate does not establish that the image contains no vulnerabilities. Unfixed findings and subsequent vulnerability disclosures require continued review.

### 11.2 GitHub Container Registry

The workflow authenticates using the GitHub token and publishes the image with latest and commit-based tags. It retrieves the registry digest, pulls the image by digest and verifies its image identity and source revision against the local build.

### 11.3 AWS Federated Authentication

GitHub Actions uses OpenID Connect to assume a dedicated AWS IAM role. The trust policy restricts the audience, repository identity and main branch subject.

The workflow requests a 900-second AWS session and verifies the assumed identity. ECR repository permissions are restricted to the project repository, with the authorization token action granted separately as required by AWS.

### 11.4 Amazon ECR Delivery

The private ECR repository is managed through Terraform. Its configuration includes immutable tags, AES256 encryption, scan-on-push and a lifecycle policy retaining the two most recent images.

The workflow publishes a unique tag incorporating the commit SHA, workflow run ID and run attempt. It retrieves the ECR digest, pulls the image by digest and verifies the image identity and source revision.

Both registry artifacts are independently verified against the local build. The workflow does not directly compare the two registry digest values.

### 11.5 Delivery Validation

The latest recovered successful delivery checkpoint is GitHub Actions run 14, run ID `50705667650`, associated with commit `72cb8ac`. Application validation and container delivery completed successfully, including the container security gate and AWS identity verification.

I completed the ECR vulnerability assessment and accepted the delivery milestone at development stage with residual security risks. Automated production deployment and production security acceptance remain outstanding.

## 12. Cloud Cost Management

I incorporated FinOps practices into infrastructure development through AWS budget configuration, cost monitoring and controlled resource lifecycles.

Previously validated temporary infrastructure was decommissioned to reduce ongoing charges. An encrypted RDS recovery snapshot was retained as part of the database recovery approach. ECR image retention limits unnecessary accumulation of registry artifacts.

Retained resources may still incur charges. Current resource inventory and billing must be verified separately before claiming that all costs have been eliminated.

## 13. Development Evidence and Documentation

I maintain implementation evidence through screenshots, technical documentation and Git history. The [Screenshot Register](19-Screenshots.md) maintains the evidence sequence, including Terraform ECR provisioning, GitHub OIDC, IAM trust configuration and container delivery verification.

Evidence is captured after meaningful validation. Credentials and sensitive values must not be included in public documentation. Documentation updates are reviewed before committing.

## 14. Automated Documentation Synchronisation Roadmap

I plan to introduce a Docs-as-Code automation capability after the current documentation audit and ECR phase acceptance, before the next major deployment milestone.

The proposed system will use deterministic Python scripts, a central milestone registry and GitHub Actions to synchronise designated technical sections across the documentation. It will extract repository structure, API specifications, database metadata, migrations, infrastructure definitions, Ansible configuration and delivery evidence where appropriate.

The automation will preserve manually maintained engineering explanations, historical evidence and revision history. Milestones will only be marked complete after validation and approval. Source file existence alone will not establish operational success.

The proposed workflow will include documentation generation, consistency checks, Markdown validation and link validation. This capability is planned and has not yet been implemented.

## 15. Enterprise DevOps Roadmap

- Automated documentation synchronisation.
- Production deployment configuration and release automation.
- Kubernetes orchestration, service discovery and scaling.
- Infrastructure and application monitoring with CloudWatch, Prometheus and Grafana.
- Centralized logging with Loki and a supported log collector.
- Expanded automated testing and security validation.
- Operational alerting, recovery testing and deployment rollback procedures.
- Continued infrastructure cost management.

### Local Kubernetes Foundations

I established a local Kubernetes development environment using Kind,
Docker Desktop and WSL2. The cluster runs Kubernetes 1.36.4 with one
control plane and two worker nodes.

The locally validated engineering activities include:

- Multi-node Kubernetes provisioning and administration.
- Operator-managed Calico networking and custom resources.
- Declarative Deployment, Pod and ClusterIP Service management.
- Cross-node HTTP connectivity and CoreDNS service discovery.
- Dynamic persistent storage provisioning.
- Automatic workload replacement and persistent data preservation.
- Controlled cleanup of temporary validation workloads and volumes.

The cluster configuration is maintained in `kubernetes/cluster/`.
Reusable validation manifests are maintained in `kubernetes/validation/`.

The implementation satisfies the local PLT-001 acceptance criteria.
Figures 183-185 provide supporting implementation evidence.

Local Kubernetes application deployment was subsequently completed under PLT-002, followed by local reliability and scalability validation under PLT-003. Kubernetes-specific automated CI testing, comprehensive workload security acceptance, Helm release management and Argo CD reconciliation remain outstanding.

Registry-based continuous delivery remains distinct from deployment into
a running Kubernetes environment.

### Kubernetes Application Deployment and Validation

I deployed CloudOps ServiceDesk using version-controlled Kubernetes
manifests and the immutable GHCR application image associated with
source commit `d1c8296`.

The implementation included:

- Dedicated application and ingress namespaces.
- ConfigMaps and independently generated credentials.
- PostgreSQL and Redis StatefulSets with persistent storage.
- A controlled, transactional initial Alembic migration Job.
- FastAPI, Celery, Nginx and Traefik Deployments.
- Internal Services, DNS discovery and host-based Ingress routing.
- Non-root and read-only container execution where applicable.
- Restricted Traefik RBAC and targeted Calico NetworkPolicies.

I used independent Kubernetes validation Jobs to test database
permissions, migrations, schema consistency, application connectivity,
background processing, authentication, RBAC and the ticket lifecycle.

The PostgreSQL and Redis persistence tests verified data preservation
following controlled Pod replacement on the original storage nodes.

I also validated rejected Ingress hostnames, malformed request headers,
encoded reserved path characters and prohibited network connections.

Figures 186-200 document the implementation. Figure 192 provides a
supporting technical architecture illustration.

Local Kubernetes execution remains separate from GitHub Actions
container delivery. Remote repository acceptance passed for commit dac2c9b, and
automated Kubernetes CI, Helm and Argo CD remain outstanding.

### Kubernetes Reliability and Scalability

I validated startup, readiness and liveness probes, runtime resource
enforcement, self-healing and horizontal scaling across two worker
nodes.

I configured trusted kubelet serving certificates, secured Metrics
Server connections, CPU-based Horizontal Pod Autoscaling, topology
spread constraints and Pod Disruption Budget enforcement.

I demonstrated automatic scale-up from two to four replicas and
subsequent scale-down to two during controlled load testing.
The HPA load test completed 35,004 successful HTTP requests with
no failures.

I also validated controlled rolling updates and native deployment
rollback, restoring the original application template.

During a separate end-to-end availability test, I investigated a
transient HTTP 502 failure during Pod eviction. I introduced a
10-second PreStop sleep and a 40-second termination grace period.
The comparative test completed all 2,400 requests successfully,
with observed workload recovery within 7.18 seconds.

Figures 201-211 provide local implementation evidence, including
the original unsuccessful acceptance test and successful remediation.

I verified successful remote repository CI/CD acceptance for PLT-003 implementation commit `5ee2b61`. Application CI/CD run 30 and Documentation CI run 13 completed successfully, including container delivery. Automated Kubernetes CI and production operational acceptance remain outstanding.

## 16. Related Documentation

- [Project Overview](01-Project-Overview.md)
- [System Architecture](03-System-Architecture.md)
- [Project Structure](04-Project-Structure.md)
- [Database Design](08-Database-Design.md)
- [Security](09-Security.md)
- [Infrastructure](11-Infrastructure.md)
- [Deployment](12-Deployment.md)
- [Enterprise Technologies](13-Enterprise-Technologies.md)
- [Project Status](15-Project-Status.md)
- [Roadmap](16-Roadmap.md)
- [Screenshots](19-Screenshots.md)
- [AWS Enterprise](20-CloudOps-ServiceDesk-AWS-Enterprise.md)

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### DevOps inventory

| Component | Source |
| --- | --- |
| GitHub Actions workflow | .github/workflows/ci.yml |
| GitHub Actions workflow | .github/workflows/documentation.yml |
| Container definition | docker/app/Dockerfile |
| Container definition | docker/app/Dockerfile.test |

<!-- END GENERATED: documentation-sync -->

## 17. Revision History

| Version | Description |
| --- | --- |
| 1.0 | Initial DevOps documentation created. |
| 1.1 | Added Docker, Docker Compose, Infrastructure as Code (Terraform), AWS infrastructure provisioning, cloud networking, EC2 deployment, documentation-driven development workflow and updated enterprise DevOps roadmap. |
| 1.2 | Reconstructed the DevOps development history, including Ansible, automated testing, container hardening, dual-registry delivery, AWS federated identity, FinOps and the proposed documentation automation milestone. |
| 1.3 | Added the PostgreSQL migration validation job, isolated service container and mandatory container delivery quality gate. |
| 1.4 | Recorded locally validated Kubernetes Foundations, networking, persistent storage, workload recovery and remaining platform engineering activities. |
| 1.5 | Recorded local Kubernetes application deployment, migration Jobs, immutable image consumption, functional testing, Ingress routing and targeted security validation. |
| 1.6 | Recorded successful PLT-002 remote CI/CD and container delivery validation while preserving the local Kubernetes deployment scope. |
| 1.7 | Recorded PLT-003 local reliability validation, secure resource metrics, HPA, disruption protection, rollout and rollback testing and availability failure remediation. |
| 1.8 | Recorded successful remote CI/CD acceptance of PLT-003 implementation commit 5ee2b61, preserving the local Kubernetes validation scope and outstanding production acceptance. |

## 18. Document Status

Actively Maintained
