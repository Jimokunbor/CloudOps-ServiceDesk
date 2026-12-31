# Deployment

## 1. Introduction

I am developing CloudOps ServiceDesk using a repeatable deployment strategy that combines application configuration, containerization, Infrastructure as Code, configuration management and automated software delivery. The deployment journey progresses from local development to validated cloud infrastructure and container registry delivery, with production application hosting remaining a separate milestone.

## 2. Deployment Objectives

- Reduce manual configuration and deployment errors.
- Maintain reproducible application and infrastructure environments.
- Automate testing, image building and artifact delivery.
- Protect credentials and validate deployment artifacts.
- Control infrastructure costs while retaining reproducible configurations.
- Preserve implementation evidence and prepare for production operations.

## 3. Local Application Deployment

The FastAPI application runs in a Python virtual environment with dependencies managed through requirements files. Environment-specific settings configure application execution, database connectivity and authentication. PostgreSQL provides persistent application storage through SQLAlchemy, while Alembic manages schema revisions and upgrades.

Local validation has included Swagger UI, authentication, ticket operations and health endpoint checks. The application also includes structured logging and a background processing foundation. Detailed setup instructions belong in [Getting Started](17-Getting-Started.md).

### Local Kubernetes Development Environment

I provisioned a development Kubernetes cluster named `cloudops-dev`
using Kind on Docker Desktop.

The cluster contains one control plane and two worker nodes, with
Calico networking, CoreDNS, containerd and a local-path storage
provisioner.

The version-controlled cluster configuration is located in:

- `kubernetes/cluster/kind-config.yaml`
- `kubernetes/cluster/calico-installation.yaml`

I validated the deployment environment using isolated synthetic
workloads before introducing CloudOps ServiceDesk application
components.

Validation included internal HTTP communication, service routing,
DNS resolution, dynamic volume allocation and persistent data
preservation following automatic pod replacement.

Temporary test workloads and their dedicated storage were removed.
I retained the healthy cluster for subsequent application deployment.

The environment has one control plane and node-dependent local
storage. It does not provide production control-plane high availability,
replicated storage or multi-region failover.

CloudOps ServiceDesk application deployment into Kubernetes has now been locally validated. Amazon EKS and production deployment remain subject to subsequent architecture, security and cost evaluation.

### Local Kubernetes Application Architecture

The validated development deployment consists of six application
and ingress workloads across `cloudops-app` and `cloudops-ingress`,
plus Metrics Server in `kube-system`.

| Component | Resource | Runtime configuration |
| --- | --- | --- |
| FastAPI | Deployment | 2 baseline replicas, HPA range 2-4, port 8000 |
| Celery | Deployment | 1 worker replica, concurrency 2 |
| PostgreSQL | StatefulSet | PostgreSQL 17.11, 2 GiB PVC |
| Redis | StatefulSet | Redis 7.4.10, 1 GiB PVC |
| Nginx | Deployment | Nginx 1.31.3, non-root port 8080 |
| Traefik | Deployment | Traefik 3.8.3, non-root port 8000 |
| Metrics Server | Deployment | Version 0.9.2, verified TLS |

Application manifests are located in `kubernetes/application/`.
Ingress manifests are located in `kubernetes/ingress/`.
Reusable validation Jobs are located in `kubernetes/validation/`.

I initialized the isolated `cloudops_k8s_db` database using a controlled
Alembic migration Job. The migration revision was verified as `202612250001`,
with zero differences during independent SQLAlchemy schema comparison.

Redis uses AOF and RDB persistence. PostgreSQL and Redis retained their
original PersistentVolumeClaims after controlled Pod recovery.

The HTTP request path is:

`Local client -> Traefik -> ExternalName Service -> Nginx -> FastAPI`

The development Ingress hostname is `cloudops.localhost`. Local access
uses temporary port forwarding bound to `127.0.0.1`; there is no public
load balancer or AWS deployment associated with this implementation.

I verified application functionality, workload health, internal network
restrictions and credential exclusion from pending repository changes.

The ingress egress configuration contains discovered local cluster
addresses. These must be refreshed when the corresponding Kubernetes
Service or control-plane endpoint changes.

Production TLS, replicated storage, control-plane high availability,
comprehensive security acceptance and production disaster recovery
remain outstanding.

### Local Kubernetes Reliability Configuration

I validated the following runtime reliability controls under PLT-003.

| Control | Validated configuration |
| --- | --- |
| FastAPI baseline replicas | 2 |
| Horizontal Pod Autoscaling | 2-4 replicas |
| CPU utilisation target | 60 percent |
| CPU request per FastAPI replica | 200 millicores |
| Topology spread | Maximum skew of 1 |
| Pod Disruption Budget | Maximum unavailable: 1 |
| Rolling update surge | 1 |
| Rolling update maximum unavailable | 0 |
| Minimum ready duration | 5 seconds |
| PreStop sleep | 10 seconds |
| Termination grace period | 40 seconds |

The FastAPI Deployment manifest does not declare a fixed replica
count because the HPA manages workload scaling.

Metrics Server must be operational before CPU-based autoscaling
can operate. Certificate verification is enforced for kubelet
connections and the aggregated Metrics API.

I validated graceful termination through a comparative test
involving 2,400 successful requests and controlled Pod eviction.
These are locally validated controls, not production availability
guarantees.

## 4. Docker Compose Deployment

I implemented a multi-container development environment using Docker Compose.

| Service | Deployment responsibility |
| --- | --- |
| FastAPI | Application API on port 8000 |
| PostgreSQL 17 | Relational database on port 5432 |
| Redis 7 | Background task broker and persistence on port 6379 |
| Celery | Asynchronous task execution |
| Nginx | HTTP reverse proxy on port 80 |

The API and Celery worker use the application Dockerfile. The development Compose configuration mounts the source directory into both containers and uses local environment files. PostgreSQL and Redis use named volumes to retain data across container recreation. These volumes are not independent backups.

Nginx forwards requests to `http://app:8000` and preserves host, client IP and forwarded protocol headers. Redis enables append-only persistence and a snapshot rule of 1,000 changes within 60 seconds.

The API container health check requests `/health/`. This endpoint provides an application response and dispatches a background task; it is not a comprehensive dependency readiness probe. Compose startup dependencies establish startup order rather than guaranteed service readiness. A separate production configuration remains necessary.

## 5. Database Deployment and Validation

Alembic maintains the database migration history for users, tickets, ticket status, technician assignment and user roles. I previously validated migration execution against a fresh PostgreSQL container and checked the schema against the ORM metadata.

Database migrations must be reviewed and executed against the intended environment before application rollout. Production migration orchestration, backup verification and rollback procedures remain future operational requirements.

## 6. Terraform Infrastructure Deployment

Terraform manages the AWS infrastructure using version-controlled configuration in the `terraform/` directory. The configured region is Europe (Ireland), with public and private subnets across two Availability Zones.

The infrastructure development process includes AWS CLI authentication, Terraform initialization, formatting, validation, execution planning, provisioning and resource verification. Previously validated infrastructure includes:

- VPC, subnets, Internet Gateway, NAT Gateway and route tables.
- Security groups, IAM roles and EC2 instance profiles.
- EC2 instances and automated Apache User Data provisioning.
- Application Load Balancer, target groups, launch template and Auto Scaling Group.
- S3 storage with versioning, encryption and lifecycle management.
- RDS PostgreSQL, Secrets Manager and Systems Manager.
- S3 gateway endpoint and VPC peering.
- Route 53 DNS, ACM certificate validation, HTTPS and HTTP redirection.

These are historical infrastructure achievements, not a declaration that all resources are currently running. The Terraform User Data script deploys an Apache demonstration homepage rather than the complete FastAPI application.

## 7. Ansible Configuration Management

I implemented Ansible to automate configuration of a local managed Linux environment. The inventory uses a local connection and a configured Python interpreter. The system verification playbook gathers facts, reports operating system and Python information and checks connectivity.

The Apache provisioning playbook installs Apache, enables and starts the service, creates website asset directories and deploys a Jinja2 homepage, CSS, images and JavaScript with controlled ownership and permissions. Previous validation included HTTP response verification and idempotency checks.

This configuration management milestone demonstrates repeatable website provisioning. Remote production application configuration remains a future integration.

## 8. Cloud Deployment Validation

Previous AWS validation covered EC2 connectivity, Apache responses, load balancer target health, Auto Scaling, RDS connectivity, private networking, DNS resolution and HTTPS. Systems Manager provided managed instance access during the infrastructure exercises.

The project also retained an encrypted RDS recovery snapshot before decommissioning temporary database infrastructure. These exercises demonstrate infrastructure provisioning and recovery activities; they do not establish a complete production disaster recovery process.

## 9. Container Image Hardening

The application image uses a Python slim base, operating system package updates, controlled dependency installation and dependency consistency checks. The runtime executes as a dedicated non-root user. Docker build exclusions prevent development files, local environment files, infrastructure state and other unnecessary content from entering the image build context.

The previously validated hardening milestone included fresh database migrations, automated regression tests, authentication checks and Celery task execution. Container vulnerability scanning is integrated into the delivery workflow. Security hardening remains an ongoing engineering responsibility rather than a guarantee that every vulnerability has been eliminated.

## 10. Continuous Integration

GitHub Actions runs application validation for pushes and pull requests targeting the main branch and supports manual execution. The CI job installs development dependencies, checks dependency consistency, compiles Python source and executes Pytest.

The application regression suite now contains 299 locally validated tests, including authentication, registration, ticket authorization, HTTP integration and AI endpoint security. The 47 documentation automation tests also passed. Remote delivery validation completed successfully for commit `47bb089`. Load testing and production acceptance remain separate requirements.

## 11. Continuous Delivery

The delivery job runs after successful application validation on eligible main-branch pushes or manual runs. It builds one Linux AMD64 application image, applies source revision metadata and scans the image using Trivy.

The vulnerability report includes high and critical findings. A separate gate blocks delivery when fixable high or critical vulnerabilities are detected. Unfixed findings remain subject to review.

The image is published to GitHub Container Registry (GHCR) using the workflow token and to Amazon Elastic Container Registry (ECR) using temporary AWS credentials obtained through GitHub OIDC. The AWS role restricts repository access and avoids storing long-lived AWS access keys in the delivery workflow.

GHCR uses latest and commit-based tags. ECR uses a unique commit, run and attempt tag with immutable tag configuration. The private ECR repository enables encryption, scan-on-push and a lifecycle policy retaining the two most recent images.

The workflow retrieves registry digests, pulls the published artifacts by digest and verifies their image identities and source revision metadata against the locally built image. Both registries are independently verified; the final workflow step does not directly compare their manifest digests for equality.

I previously verified GitHub Actions run 14, associated with commit `72cb8ac`. Subsequent delivery verification and the development-stage ECR security assessment are maintained in the central project metadata and technical evidence register.

## 12. Current Delivery Architecture

```text
Developer -> Git -> GitHub
                     |
                     v
             Application validation
                     |
                     v
              Docker image build
                     |
                     v
              Trivy security gate
                     |
             +-------+-------+
             |               |
             v               v
            GHCR       AWS OIDC / IAM
                             |
                             v
                            ECR
             |               |
             +-------+-------+
                     |
                     v
             Artifact verification
```

The current pipeline delivers verified container artifacts. It does not automatically deploy the FastAPI application into a production AWS runtime or Kubernetes cluster. Terraform provisioning and Ansible configuration management have been validated as separate workflows.

## 13. Operational Automation

The Terraform Apache provisioning script and Ansible playbooks contain implemented automation. The following operational scripts are currently reserved for future implementation:

- `scripts/deploy_application.sh`
- `scripts/health_check.sh`
- `scripts/backup_database.sh`
- `scripts/restore_database.sh`
- `scripts/cleanup.sh`
- `scripts/configure_ssm.sh`
- `scripts/install_cloudwatch_agent.sh`

Their presence in the repository does not establish operational functionality. Existing health checks, historical recovery activities and infrastructure cleanup remain separate verified achievements.

## 14. FinOps and Infrastructure Lifecycle

I use conditional Terraform deployment switches to control selected chargeable resources, including NAT Gateway, standalone EC2, ALB and RDS. The Auto Scaling Group configuration currently has zero minimum and desired capacity. AWS Budgets provides forecasted and actual expenditure alerts.

Temporary infrastructure has been decommissioned after validation to reduce unnecessary costs while retaining reproducible Terraform configurations and implementation evidence. Registry retention also limits image accumulation. These controls do not guarantee zero charges or establish current live resource availability.

## 15. Production Deployment Roadmap

The remaining deployment milestones include:

- Production security acceptance and outstanding security remediation.
- Continued documentation synchronisation and release evidence review.
- Production-specific Kubernetes manifests, workload deployment and service discovery.
- Helm packaging and Argo CD GitOps integration.
- Production AWS hosting and managed service integration.
- Environment-specific configuration, secrets and migration orchestration.
- Readiness checks, monitoring, centralized logging and alerting.
- Production deployment rollback, backup restoration and disaster recovery validation.
- Production-scale load testing, availability validation and operational acceptance.

Amazon EKS remains a potential AWS orchestration platform; its implementation has not been verified. Production deployment will be recorded only after the selected runtime and application have been successfully validated.

## 16. Deployment Principles

The deployment strategy emphasizes automation, repeatability, security, version control, Infrastructure as Code, configuration management, incremental delivery, operational visibility and cost awareness. Documentation and evidence are maintained alongside verified engineering milestones.

## 17. Related Documentation

- [System Architecture](03-System-Architecture.md)
- [Database Design](08-Database-Design.md)
- [Security](09-Security.md)
- [DevOps](10-DevOps.md)
- [Infrastructure](11-Infrastructure.md)
- [Enterprise Technologies](13-Enterprise-Technologies.md)
- [Project Status](15-Project-Status.md)
- [Roadmap](16-Roadmap.md)
- [Getting Started](17-Getting-Started.md)
- [Screenshot Evidence](19-Screenshots.md)
- [AWS Enterprise Infrastructure](20-CloudOps-ServiceDesk-AWS-Enterprise.md)

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Deployment configuration inventory

| Docker Compose service |
| --- |
| app |
| celery |
| postgres |
| redis |
| nginx |

| Delivery property | Recorded value |
| --- | --- |
| ECR repository | cloudops-servicedesk |
| AWS region | eu-west-1 |
| Source commit | 5ee2b61 |
| Workflow run ID | 52871947324 |
| Milestone status | accepted with residual risk |

Registry publication does not establish production application deployment.

<!-- END GENERATED: documentation-sync -->

## 18. Revision History

| Version | Description |
| --- | --- |
| 1.0 | Initial deployment documentation created. |
| 1.1 | Added Docker deployment, Docker Compose, Infrastructure as Code (Terraform), AWS infrastructure provisioning, Amazon VPC networking, EC2 deployment, deployment workflow and updated enterprise deployment roadmap. |
| 1.2 | Reconstructed deployment documentation through Ansible, container hardening, automated testing, GitHub Actions, GHCR, OIDC and ECR; distinguished verified delivery, historical infrastructure and planned production deployment. |
| 1.3 | Documented the local Kubernetes development environment and distinguished infrastructure validation from application deployment. |
| 1.4 | Documented the operational Kubernetes application architecture, persistent data services, migration validation, Nginx reverse proxy and isolated Traefik Ingress deployment. |
| 1.5 | Reconciled local Kubernetes deployment with HPA-managed replicas, secure Metrics Server, topology spread, disruption protection, rolling updates and graceful termination. |

## 19. Document Status

Actively maintained. Production application deployment and production security acceptance remain pending.
