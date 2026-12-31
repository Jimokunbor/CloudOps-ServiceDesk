# Project Roadmap

## Introduction

This roadmap defines the development of CloudOps ServiceDesk into a production-ready, cloud-native IT Service Management (ITSM) platform. I follow the original fourteen-phase Cloud-Ops ServiceDesk Enterprise Project Roadmap as the authoritative development structure.

The phases describe development scope rather than a strict requirement to finish every activity before beginning another phase. Historical infrastructure validation does not mean that resources remain deployed. Implementation does not automatically establish production readiness.

## Development Philosophy

I develop each milestone through requirements review, system design, implementation, testing, documentation, technical review and an approved Git commit. I retain meaningful evidence, review security and cost implications, and distinguish implemented features from planned capabilities.

## Status Definitions

- Completed: the defined foundation or milestone has been implemented and validated.
- Implemented: source implementation exists, with further validation or remediation required where applicable.
- Previously validated: demonstrated historically; current deployment is not implied.
- In progress: work or acceptance remains outstanding.
- Planned: implementation or sufficient validation is outstanding.

## Phase 1 - Project Foundation

Status: Completed foundation.

- Project structure and GitHub repository.
- Python virtual environment and FastAPI installation.
- Application configuration.
- PostgreSQL integration and SQLAlchemy ORM.
- Alembic migrations.
- User model and database schema.
- Project documentation foundation.

## Phase 2 - Authentication & Authorization

Status: Implemented foundation; application security remediation validated locally and through GitHub Actions CI/CD.

- Password hashing.
- JWT authentication.
- OAuth2 security.
- Login API and user registration API.
- Current user endpoint.
- Role-Based Access Control (RBAC): user, technician, manager and administrator.
- Protected API endpoints.
- Swagger API documentation.

Further work includes authentication hardening, consistent authorization enforcement and expanded security regression tests.

## Phase 3 - IT Service Management

Status: Core foundation implemented.

- User management foundation: registration and current user retrieval implemented; comprehensive administration remains planned.
- Ticket management: creation, retrieval, update, assignment, status workflow and deletion implemented.
- Incident management: dedicated implementation remains to be verified or developed.
- Dashboard APIs: assigned-ticket summary implemented.
- Logging: application logging foundation implemented.
- Testing: 299 application regression tests passed locally, including authorization, authentication, ticket lifecycle and AI HTTP security coverage. Advanced ITSM functionality remains planned.

## Phase 4 - Enterprise Backend Platform

Status: Core services implemented.

- Docker and Docker Compose.
- Nginx reverse proxy.
- Health Check API and Docker health checks.
- Structured logging and environment configuration.
- Redis integration.
- Celery background tasks.
- AI service layer, configuration, prompt templates and provider abstraction.
- Intelligent ticket analysis: classification, prioritization and summarization endpoints implemented as a foundation; live provider integration remains planned.

Dependency readiness, operational logging, production configuration and real AI processing require further validation. The notification task demonstrates asynchronous execution rather than external notification delivery.

## Phase 5 - Infrastructure as Code (Terraform)

Status: Completed foundation.

- Terraform installation.
- AWS CLI configuration and authentication.
- AWS provider configuration.
- Variables, local values and outputs.
- Terraform initialization.
- Validation and formatting.
- Execution planning.

Safe example configuration and remote state management remain follow-up activities.

## Phase 6 - AWS Enterprise Infrastructure

Status: Core infrastructure previously validated; remaining enterprise services planned.

### Enterprise Networking

Previously validated:

- Amazon Virtual Private Cloud (VPC).
- Public subnets and private subnets.
- Internet Gateway and NAT Gateway.
- Public route tables and private route tables.

### Enterprise Security

Previously implemented:

- Security groups.
- IAM roles and IAM instance profiles.
- Resource tagging.

Production network and access policies require final security review.

### Enterprise Compute

Previously validated:

- Amazon EC2.
- User data automation and Apache demonstration website provisioning.

The Apache demonstration does not represent a production FastAPI deployment.

### Enterprise Load Balancing

Previously validated:

- Application Load Balancer (ALB).
- Target groups.
- HTTP listener.

### Enterprise High Availability

Previously implemented and exercised:

- Launch template.
- Auto Scaling Group.

Production high availability and scaling behavior require separate validation.

### Enterprise Storage

Previously validated:

- Amazon S3.
- Bucket versioning.
- Server-side encryption (SSE-S3).
- Lifecycle policies.

### Enterprise Database

Previously validated:

- Amazon RDS PostgreSQL.
- Private database connectivity and recovery snapshot creation.

The temporary RDS deployment was decommissioned for cost control. Production database resilience and restoration testing remain outstanding.

### Enterprise Secrets Management

Previously validated: AWS Secrets Manager resource provisioning. Application runtime integration and rotation remain planned.

### Enterprise Systems Management

Previously validated: AWS Systems Manager (SSM), managed instances and Session Manager. Parameter Store integration remains an additional objective from the earlier repository roadmap.

### Enterprise Private Networking

Previously validated:

- VPC endpoints.
- VPC peering.

### Enterprise DNS & Certificates

Previously validated:

- Amazon Route 53.
- AWS Certificate Manager (ACM).
- HTTPS.
- HTTP to HTTPS redirect.

### Enterprise Monitoring & Auditing

Planned:

- Amazon CloudWatch.
- Amazon Simple Notification Service (SNS).
- Amazon CloudTrail.
- AWS X-Ray.

### Enterprise Web Security

Planned:

- AWS Web Application Firewall (AWS WAF).
- Amazon Inspector.
- Amazon ElastiCache (Redis).
- Amazon EFS.

These services retain their original roadmap grouping; ElastiCache and EFS are managed data and storage services rather than web security controls.

### Enterprise Backup & Recovery

Planned: AWS Backup strategy, automated retention and restoration validation. Historical RDS recovery snapshot creation is existing evidence, not completion of the full backup strategy.

### Enterprise Infrastructure Management

Planned:

- Terraform remote state (Amazon S3).
- Terraform state locking (Amazon DynamoDB, as specified in the original roadmap).

The supported locking mechanism will be reviewed against the Terraform version before implementation. No remote backend is claimed as operational.

## Phase 7 - DevOps & Platform Engineering

Status: Current development phase.

### Ansible

Completed and previously validated:

- Inventory and configuration.
- Local connectivity and system verification.
- Apache provisioning and service management.
- Website template and static asset deployment.
- HTTP verification and idempotency validation.

Production application deployment automation remains outstanding.

### GitHub Actions (CI/CD)

Implemented and validated:

- Automated Python application validation with 299 passing application tests.
- Automated PostgreSQL migration lifecycle validation.
- Automated documentation validation with 47 regression tests.
- Container build and security scanning.
- Non-root application container and hardened build configuration.
- GitHub Container Registry (GHCR) publishing.
- GitHub OIDC federation and temporary AWS credentials.
- Dual-registry delivery with independent image identity and source revision verification.

Workflow run 14 (50705667650), commit `72cb8ac`, was an earlier verified delivery milestone. The latest validated delivery checkpoint is maintained automatically in the project metadata. Delivery to registries is not deployment to a live application environment.

### Amazon Elastic Container Registry (Amazon ECR)

Development delivery accepted with residual security risks:

- Terraform-managed private repository in eu-west-1.
- Immutable image tags, encryption and scan-on-push configuration.
- Lifecycle retention of the two most recent images.
- Repository-scoped delivery permissions and OIDC authentication.
- Unique build tags and image retrieval verification.

Development-stage ECR vulnerability assessment and delivery acceptance have been recorded with residual security risks. Continued vulnerability monitoring, evidence confidentiality review and production security acceptance remain required.

### Automated Documentation Synchronisation

Implemented and validated addition to the original roadmap:

- Central milestone metadata with verified implementation status.
- Deterministic Python generation of designated technical documentation sections.
- Markdown and internal link validation.
- GitHub Actions documentation consistency checks.
- A single local synchronisation command: `python scripts/documentation/sync_docs.py`.
- Preservation of authored narratives, architecture explanations, screenshot evidence and revision history.
- Human approval of milestone status and Git commits.

Documentation synchronisation has passed local and remote acceptance following the development-stage ECR assessment. Application security remediation has been validated for development. Database consistency remediation and the PostgreSQL migration quality gate have passed local and remote development acceptance. No external AI service or additional AWS resource is required for these validation activities.

### Container Orchestration and GitOps

Planned:

- Kubernetes.
- Amazon EKS evaluation and deployment, subject to cost and architecture review.
- Workload scaling, high availability and self-healing validation.
- Helm.
- Argo CD (GitOps).
- Production deployment.

#### Platform Engineering Execution Plan

I extended the original container orchestration roadmap using the engineering responsibilities identified in Kubernetes, DevOps, platform engineering and SRE roles. The plan preserves the original fourteen phases and records related observability, security, reliability and enterprise operations activities under their appropriate phases.

The detailed execution checklist, current stage and stage validation status are maintained in [project metadata](../metadata/project.json).

##### Stage 1 - Kubernetes Foundations

Original roadmap phase alignment: 7.

**Local validation:** All PLT-001 acceptance criteria passed.

I provisioned and validated a three-node Kind cluster with Calico
networking, CoreDNS, internal Services and local persistent storage.
Cross-node communication, automatic pod replacement and persistent
data preservation were successfully demonstrated. Temporary validation
workloads and storage resources were removed after testing.

Figures 183-185 record the local implementation evidence. Remote
repository CI/CD validation passed on source commit `d1c8296`,
including documentation, application, PostgreSQL migration and
container delivery quality gates.

Stage 1 is validated for local development and remote repository
integration. Automated Kubernetes CI and production acceptance
remain outstanding.

Implementation activities:

- Assess Windows, Docker, WSL and available system resources.
- Select a suitable local Kubernetes platform.
- Understand control plane and worker node architecture.
- Provision and administer a local Kubernetes cluster.
- Validate namespaces, Pods, ReplicaSets and Deployments.
- Validate Kubernetes Services, DNS and declarative manifests.

Acceptance criteria:

- Local cluster topology documented.
- Required Kubernetes tools operational.
- Cluster nodes healthy.
- Basic workload and internal DNS validated.

##### Stage 2 - CloudOps ServiceDesk Kubernetes Deployment

Original roadmap phase alignment: 7.

Implementation activities:

- Deploy FastAPI and integrate GHCR container images.
- Deploy PostgreSQL with persistent storage.
- Deploy Redis and Celery workers.
- Configure Kubernetes Services and ingress.
- Manage application ConfigMaps and Secrets.
- Implement controlled database migration Jobs.
- Validate service discovery and application connectivity.

Acceptance criteria:

- Application workloads healthy.
- Application and database connectivity verified.
- Database persistence and migration execution verified.
- Sensitive configuration excluded from version control.

**Local validation status:** Validated (29 December 2026).

**Acceptance criteria:** 4/4 satisfied.

I deployed and validated all six application and ingress workloads,
PostgreSQL migrations and persistent storage, Redis and Celery,
FastAPI functional operations, Nginx, Traefik Ingress, targeted
network isolation and credential exclusion.

Evidence: Figures 186-200. Remote repository CI/CD acceptance passed for commit dac2c9b.
Production acceptance remains outstanding.

##### Stage 3 - Kubernetes Reliability and Scalability

Original roadmap phase alignment: 7, 10.

Implementation activities:

- Configure startup, readiness and liveness probes.
- Configure resource requests and limits.
- Implement Horizontal Pod Autoscaling.
- Evaluate scheduling and Pod disruption budgets.
- Validate rolling updates and deployment rollback.
- Test self-healing, workload failure and recovery.
- Perform controlled load and availability testing.

Acceptance criteria:

- Unhealthy workloads detected.
- Scaling behaviour demonstrated.
- Failed workload recovery verified.
- Rolling update and rollback tested.
- Reliability findings recorded without production SLA claims.

**Local validation status:** Validated (31 December 2026).

**Acceptance criteria:** 5/5 satisfied.

I validated health probe behaviour, runtime resource limits, automatic
workload recovery, trusted kubelet certificates, Metrics Server,
horizontal scaling, automatic scale-up and scale-down, scheduling,
Pod disruption budgets, rolling updates and rollback.

I investigated a transient HTTP 502 failure during Pod eviction
and validated graceful termination through a comparative test
of 2,400 successful requests with zero failures.

Evidence: Figures 201-211.

Remote repository CI/CD acceptance passed for implementation commit `5ee2b61`. Kubernetes Security and Policy Controls (PLT-004) is the next planned implementation stage. Production reliability acceptance and production SLA establishment remain outstanding.

##### Stage 4 - Kubernetes Security and Policy Controls

Original roadmap phase alignment: 7, 10.

Implementation activities:

- Implement Kubernetes RBAC and least-privilege service accounts.
- Configure network policies and workload isolation.
- Apply non-root security contexts and Pod Security Standards.
- Protect application secrets and credentials.
- Integrate image scanning and admission controls.
- Evaluate policy-as-code and software supply chain controls.

Acceptance criteria:

- Unauthorized access denied.
- Network isolation validated.
- Workload security configuration verified.
- Secret confidentiality verified.
- Security limitations and residual risks documented.

##### Stage 5 - Helm Packaging and Release Management

Original roadmap phase alignment: 7.

Implementation activities:

- Package Kubernetes resources as Helm charts.
- Implement templates and configurable values.
- Separate environment-specific configuration.
- Validate charts and rendered manifests.
- Test Helm installation, upgrade and rollback.

Acceptance criteria:

- Chart validation passed.
- Repeatable application installation verified.
- Release upgrade and rollback verified.

##### Stage 6 - Argo CD and GitOps

Original roadmap phase alignment: 7.

Implementation activities:

- Install and configure Argo CD.
- Define Git-managed application deployment configuration.
- Implement controlled synchronization and drift detection.
- Validate environment promotion and Git-based rollback.
- Integrate deployment validation with GitHub Actions.
- Preserve application, PostgreSQL and security quality gates.

Acceptance criteria:

- Git-managed application deployment verified.
- Configuration drift detected.
- Git-based recovery and rollback demonstrated.
- CI/CD integration validated.

##### Stage 7 - Observability and Monitoring

Original roadmap phase alignment: 8.

Implementation activities:

- Integrate Prometheus and Alertmanager.
- Create Grafana infrastructure and application dashboards.
- Implement centralized logging with Loki.
- Integrate OpenTelemetry instrumentation.
- Implement distributed tracing.
- Validate metrics, logs, traces and alert delivery.

Acceptance criteria:

- Application and infrastructure metrics collected.
- Operational dashboards available.
- Centralized logs and trace correlation verified.
- Controlled alerts successfully triggered.

##### Stage 8 - Site Reliability Engineering

Original roadmap phase alignment: 10, 13.

Implementation activities:

- Define meaningful Service Level Indicators and Objectives.
- Track error budgets and measured availability.
- Implement incident detection and operational runbooks.
- Conduct controlled failure and recovery exercises.
- Practice blameless root cause analysis.
- Measure recovery time and evaluate reliability improvements.

Acceptance criteria:

- SLIs and development SLO targets documented.
- Failure response and recovery verified.
- Incident runbooks tested.
- Reliability measurements supported by evidence.

##### Stage 9 - Advanced Platform Engineering

Original roadmap phase alignment: 7, 9, 10, 13.

Implementation activities:

- Design purposeful Custom Resource Definitions.
- Implement a scoped Kubernetes controller or operator.
- Evaluate multi-cluster and hybrid deployment architecture.
- Evaluate Kafka and event-driven integration where justified.
- Study Raft consensus and distributed system failure behaviour.
- Evaluate controlled AI-assisted incident analysis and remediation.
- Evaluate offline deployment and compliance-oriented controls.

Acceptance criteria:

- Custom resource and reconciliation behaviour demonstrated.
- Distributed systems design decisions documented.
- Relevant advanced integrations validated.
- Cost, security and operational limitations recorded.
- Production or compliance claims supported by separate evidence.

##### Implementation boundaries

I will prioritize repeatable local development and controlled validation before introducing paid cloud infrastructure. Amazon EKS and actual multi-region deployment require separate architecture and cost approval.

Local demonstrations do not establish production availability guarantees, real-world multi-region resilience, formal compliance certification or professional production operating experience. Advanced technologies will be introduced only where justified by the application.

## Phase 8 - Observability & Monitoring

Status: Planned extensions; application health and logging foundations already exist.

- Prometheus.
- Grafana.
- Loki.
- Alertmanager (Alert Manager in the original roadmap).
- Infrastructure dashboards.
- Application metrics.
- Centralized log management.
- Distributed tracing (OpenTelemetry).

## Phase 9 - Enterprise IT Service Management

Status: Planned extensions to the existing ITSM foundation.

- Knowledge base.
- Asset management.
- Change management.
- Problem management.
- Ticket assignment: centralized management authorization, active-technician eligibility and controlled status transitions implemented and locally validated.
- Ticket reassignment and historical assignment tracking.
- Departments.
- Comments.
- Attachments.
- Notifications and email integration.
- SLA management and escalation.
- Audit logs.
- Productivity reports.
- AI auto assignment.
- AI provider integration, including OpenAI / Azure OpenAI.
- AI prompt templates and AI configuration management: foundations exist; operational integration remains outstanding.

## Phase 10 - Production Readiness

Status: Partially implemented.

### Reliability and Validation

Planned or requiring further validation:

- High availability validation.
- Load testing.
- Chaos testing.
- Business continuity validation.
- Disaster recovery.
- Infrastructure validation in the final production topology.
- Performance optimization.

### Environment and Security

- Development environment: implemented.
- Staging environment: planned.
- Production environment: configuration foundation exists; deployment and validation remain planned.
- Secrets management integration: planned runtime integration.
- Security hardening: container hardening implemented; application and infrastructure remediation remains outstanding.

### AWS Cost Management & FinOps

Previously implemented or exercised:

- AWS Budgets.
- Budget threshold alerts and billing notifications.
- AWS Cost Explorer.
- Cost monitoring and resource cost analysis.
- Cost optimization, including decommissioning temporary infrastructure.

Ongoing cost review, production cost forecasting and validation remain required. Budget alerts do not impose a hard spending limit.

## Phase 11 - Repository & Documentation

Status: In progress.

- Professional README.
- AWS enterprise documentation.
- Infrastructure documentation.
- Deployment documentation.
- Project roadmap.
- Architecture diagrams.
- Architecture Decision Records (ADRs).
- Screenshot evidence.
- Automation scripts documentation.
- API documentation.
- Automated Documentation Synchronisation, shared with Phase 7.

The documentation reconstruction and final cross-document validation remain in progress. Operational script placeholders must not be described as completed automation. The last official screenshot is 169; the next evidence number is 170.

## Phase 12 - Professional Finishing

Status: Planned extensions.

- Custom Swagger UI.
- Responsive user dashboard.
- Technician dashboard.
- Administrator dashboard.
- Manager dashboard.
- Notification centre.
- Professional error pages (401, 403, 404, 500).
- User profile management.
- Accessibility (WCAG).
- CloudOps branding.
- Professional login screen.
- Company logo.
- Custom CSS.
- Custom JavaScript.
- Dark/light theme.
- Custom favicon.
- Enterprise landing page.

Branding and static assets exist for the Apache demonstration website. The final application interface remains a separate milestone.

## Phase 13 - Enterprise Operations

Status: Planned.

- Runbooks.
- Operational playbooks.
- Incident response procedures.
- On-call documentation.
- Maintenance procedures.
- Release management.
- Versioning strategy.
- Operational health dashboard.
- Standard Operating Procedures (SOPs).

## Phase 14 - Portfolio & Career Readiness

Status: In progress through repository and evidence development; final deliverables remain planned.

- Production demonstration.
- Architecture walkthrough.
- Interview preparation.
- Project presentation.
- Technical portfolio.
- GitHub showcase.
- Project video demonstration.

## Next Immediate Milestone

I have completed documentation automation and development acceptance of application security and database consistency remediation. My next immediate milestone is Phase 7 container orchestration and GitOps, beginning with local Kubernetes environment readiness assessment. The expanded platform engineering execution plan tracks implementation and acceptance criteria across the relevant original roadmap phases. Production security, database and infrastructure acceptance remain separate requirements.

Kubernetes, Helm, Argo CD and production deployment remain within Phase 7. Outstanding Phase 6 services and production readiness requirements remain on the roadmap and will be scheduled according to dependencies, security and cost.

## Success Criteria

- All original roadmap objectives are implemented and validated, or formally revised with approval.
- Documentation accurately reflects source implementation and operational evidence.
- Infrastructure and application deployment are reproducible and automated.
- AI services and enterprise monitoring are operational and validated.
- Security, resilience, backup, recovery and performance acceptance criteria are met.
- Operational procedures and professional portfolio evidence are complete.
- Production readiness is established by testing rather than assumed from technology adoption.

## Related Documentation

- [Infrastructure](11-Infrastructure.md)
- [DevOps](10-DevOps.md)
- [Deployment](12-Deployment.md)
- [AI Integration](14-AI-Integration.md)
- [Project Status](15-Project-Status.md)
- [Getting Started](17-Getting-Started.md)
- [Screenshots](19-Screenshots.md)
- [AWS Enterprise Documentation](20-CloudOps-ServiceDesk-AWS-Enterprise.md)

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Roadmap milestone status

| Milestone | Roadmap phases | Status | Outstanding |
| --- | --- | --- | --- |
| Amazon Elastic Container Registry | 7 | accepted with residual risk | Continued vulnerability monitoring and remediation; Production security acceptance |
| Enterprise Documentation Reconstruction | 11 | in progress | Ongoing confidentiality review of remaining historical evidence |
| Automated Documentation Synchronisation | 7, 11 | validated | Not specified |
| Application Security Remediation | 2, 10 | validated | Not specified |
| Database Consistency Remediation | 3, 10 | validated | Not specified |
| Kubernetes, Helm and Argo CD | 7 | in progress | Advanced workload security and policy validation; Helm packaging and release validation; Argo CD, GitOps and CI/CD integration |
| AWS Cost Management and FinOps | 10 | validated | Ongoing cloud cost review; Production cost forecasting and validation |

### Development checkpoint

| Checkpoint property | Recorded value |
| --- | --- |
| Engineering phase | 7 |
| Documentation phase | 11 |
| Current milestone | container-orchestration |
| Last reviewed | 2026-12-31 |

<!-- END GENERATED: documentation-sync -->

## Revision History

Historical revision descriptions are retained as records of earlier development checkpoints, not current acceptance statements.

| Version | Description |
| --- | --- |
| 1.0 | Initial project roadmap created. |
| 1.1 | Docker infrastructure and Health Monitoring completed. |
| 1.2 | AI Integration phase introduced and roadmap expanded. |
| 1.3 | Added Docker Health Checks, Structured Logging, Environment Separation, Redis Integration and Celery Background Processing. Updated roadmap for the AI Service Layer as the next implementation phase. |
| 1.4 | Completed the Artificial Intelligence Service Layer milestone and updated the roadmap to position Terraform as the next development phase. |
| 1.5 | Completed the Infrastructure as Code (Terraform) foundation, including AWS CLI configuration, IAM authentication, Terraform initialization, validation, formatting and planning. Updated the roadmap to begin AWS Infrastructure Provisioning. |
| 1.6 | Updated AWS Infrastructure Provisioning to include completed VPC networking, NAT Gateway, route tables, Security Groups, IAM Roles, EC2 deployment, Apache web server provisioning and infrastructure verification. Updated the roadmap to position the Application Load Balancer as the next implementation milestone. |
| 1.7 | Restored the original fourteen-phase enterprise roadmap, reconciled implementation status through Ansible, CI/CD, GHCR, OIDC and ECR, and added approved documentation synchronisation and outstanding acceptance activities. |
| 1.8 | Reconciled development progress with locally validated database remediation while preserving the original roadmap phases. |
| 1.9 | Registered the staged Kubernetes and platform engineering execution plan with employer-aligned objectives, acceptance criteria and original phase alignment. |
| 1.10 | Recorded Kubernetes Foundations local acceptance and evidence Figures 183-185 while preserving the original 14 roadmap phases and nine platform engineering stages. |
| 1.11 | Recorded successful remote repository CI/CD acceptance of Kubernetes Foundations commit d1c8296. Preserved the local validation scope and outstanding production acceptance. |
| 1.12 | Recorded PLT-002 local Kubernetes application deployment acceptance and Figures 186-200, preserving the original 14 roadmap phases and nine implementation stages. |
| 1.13 | Recorded PLT-002 remote repository acceptance and advanced the execution checkpoint to PLT-003 Kubernetes Reliability and Scalability. Production acceptance remains outstanding. |
| 1.14 | Recorded PLT-003 local Kubernetes reliability and scalability acceptance and Figures 201-211, preserving the original 14 roadmap phases and nine implementation stages. |
| 1.15 | Recorded successful remote repository CI/CD acceptance of PLT-003 implementation commit 5ee2b61 and identified PLT-004 as the next planned implementation stage. Preserved the original roadmap structure and production acceptance boundary. |

## Document Status

Active development. Current engineering phase: Phase 7 - DevOps & Platform Engineering.
