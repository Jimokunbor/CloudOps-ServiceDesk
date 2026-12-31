# Project Structure

## 1. Introduction

I organised CloudOps ServiceDesk into separate application, infrastructure, automation, testing and documentation components. This structure allows me to develop and maintain each part of the platform without unnecessarily coupling it to other components.

This document reflects the tracked repository structure following the implementation of automated application validation, container security hardening and delivery to GitHub Container Registry (GHCR) and Amazon Elastic Container Registry (ECR).

## 2. Repository Overview

The following tree shows the main repository directories and root files. It excludes generated files, local credentials and individual screenshots.

```text
CloudOps-ServiceDesk/
|-- .github/
|-- alembic/
|-- ansible/
|-- app/
|-- database/
|-- diagrams/
|-- docker/
|-- docs/
|-- kubernetes/
|-- monitoring/
|-- nginx/
|-- screenshots/
|-- scripts/
|-- terraform/
|-- tests/
|-- .dockerignore
|-- .gitignore
|-- alembic.ini
|-- docker-compose.yml
|-- LICENSE
|-- README.md
|-- requirements-dev.txt
`-- requirements.txt
```

The repository includes both implemented components and directories reserved for later development. A tracked configuration does not necessarily indicate that the corresponding cloud resource is currently running.

## 3. Backend Application

I maintain the FastAPI application within `app/`, separating API routing, business services, database access, security and background processing.

```text
app/
|-- __init__.py
|-- main.py
|-- config.py
|-- ai/
|   |-- __init__.py
|   |-- config.py
|   |-- exceptions.py
|   |-- prompts.py
|   |-- providers.py
|   |-- schemas.py
|   `-- service.py
|-- api/
|   |-- __init__.py
|   |-- ai.py
|   |-- auth.py
|   |-- dependencies.py
|   |-- deps.py
|   |-- health.py
|   `-- ticket.py
|-- celery/
|   |-- __init__.py
|   `-- celery_app.py
|-- core/
|   |-- dependencies.py
|   |-- rbac.py
|   |-- roles.py
|   |-- security.py
|   `-- status.py
|-- db/
|   |-- __init__.py
|   |-- base.py
|   |-- database.py
|   `-- session.py
|-- logging/
|   |-- __init__.py
|   `-- logger.py
|-- models/
|   |-- __init__.py
|   |-- ticket.py
|   `-- user.py
|-- schemas/
|   |-- __init__.py
|   |-- auth.py
|   `-- ticket.py
|-- services/
|   |-- __init__.py
|   |-- auth_service.py
|   |-- background_tasks.py
|   |-- redis_service.py
|   `-- ticket_service.py
|-- settings/
|   |-- __init__.py
|   |-- development.py
|   `-- production.py
`-- utils/
    `-- .gitkeep
```

### 3.1 Application Entry Point and Configuration

`app/main.py` is the application entry point. The configuration and settings modules provide a dedicated location for application settings and environment-specific configuration.

### 3.2 API Routing

`app/api/` contains the authentication, ticket, health and AI API modules. The dependency modules support shared request dependencies. FastAPI provides request validation, routing and OpenAPI documentation.

### 3.3 Security and Access Control

`app/core/` contains the security, role definitions, role-based access control, dependency and status modules. These components support authentication, authorization and ticket workflow rules.

### 3.4 Database Access and Models

`app/db/` contains the database integration and session management modules. `app/models/` defines the user and ticket ORM models. SQLAlchemy provides the application interface to PostgreSQL.

### 3.5 Validation Schemas

`app/schemas/` contains authentication and ticket schemas used to define and validate API data. AI-specific schemas are maintained separately in `app/ai/`.

### 3.6 Business Services

`app/services/` separates authentication and ticket operations from API routing. It also contains Redis integration and background task definitions.

### 3.7 Artificial Intelligence Foundation

`app/ai/` contains the AI service, provider abstraction, prompts, configuration, schemas and exception definitions. This structure supports ticket classification, summarisation and priority recommendation without tightly coupling the application to a particular external AI provider.

The AI service foundation is implemented. A complete external production AI integration is not claimed by this directory structure.

### 3.8 Background Processing

`app/celery/celery_app.py` contains the Celery application configuration. Background tasks are maintained in `app/services/background_tasks.py`, with Redis integration in `app/services/redis_service.py`.

This separation supports asynchronous task execution alongside normal API request processing.

### 3.9 Application Logging and Utilities

`app/logging/logger.py` provides the application logging foundation. The `app/utils/` directory currently contains only a `.gitkeep` placeholder and is reserved for shared utilities when required.

## 4. Database Migration Structure

I use Alembic to maintain version-controlled database schema changes independently of application startup.

```text
alembic/
|-- README
|-- env.py
|-- script.py.mako
`-- versions/
    |-- 52ad5a1d265c_create_users_table.py
    |-- 5ddd92d36775_add_ticket_status_enum.py
    |-- a425be7097c5_add_assigned_to_to_tickets.py
    `-- ddd8a716b418_convert_user_role_to_enum.py
```

The migration chain covers the initial user and ticket schema, ticket status enumeration, ticket assignment and user role enumeration. The root `alembic.ini` file provides Alembic configuration.

The separate `database/` directory currently contains only `.gitkeep`. It is reserved for supporting database resources; it does not contain the active database or migration scripts.

## 5. Containerization Structure

I use Docker to package the application and Docker Compose to manage the local multi-container environment.

```text
docker/
|-- app/
|   |-- Dockerfile
|   |-- Dockerfile.test
|   `-- Dockerfile.test.dockerignore
|-- nginx/
|   `-- nginx.conf
`-- redis/
    `-- redis.conf
```

The application Dockerfile defines the application image used in the delivery workflow. The separate testing Dockerfile supports isolated application testing. Its Dockerfile-specific ignore file controls the test build context.

The Nginx configuration used by the containerized environment is located at `docker/nginx/nginx.conf`, rather than the root `nginx/` directory. Redis configuration is maintained at `docker/redis/redis.conf`.

The root `docker-compose.yml` defines the local service environment. The root `.dockerignore` controls files included in the Docker build context.

## 6. Configuration Management

I introduced Ansible to automate system verification and Apache provisioning, including deployment of the CloudOps demonstration website.

```text
ansible/
|-- ansible.cfg
|-- inventory/
|   `-- hosts.ini
|-- playbooks/
|   |-- apache_provisioning.yml
|   `-- system_verification.yml
|-- templates/
|   `-- index.html.j2
`-- files/
    |-- css/
    |   `-- style.css
    |-- images/
    |   |-- cloudops-analytics-dashboard.png
    |   |-- cloudops-data-center.png
    |   |-- cloudops-development-team.png
    |   |-- cloudops-monitoring-dashboard.png
    |   |-- cloudops-servicedesk-logo.png
    |   `-- cloudops-technical-support-team.png
    `-- js/
        `-- gallery.js
```

The inventory defines managed hosts, while the playbooks contain automation tasks. The template and static assets support the demonstration website. This website is distinct from a deployed production ServiceDesk application or live operational dashboard.

## 7. AWS Infrastructure as Code

I maintain AWS infrastructure definitions in Terraform. The configuration is separated by infrastructure responsibility to simplify maintenance and review.

```text
terraform/
|-- .terraform.lock.hcl
|-- acm.tf
|-- alb.tf
|-- autoscaling.tf
|-- backend.tf
|-- budgets.tf
|-- database.tf
|-- ec2.tf
|-- ecr.tf
|-- github_iam.tf
|-- github_oidc.tf
|-- iam.tf
|-- locals.tf
|-- main.tf
|-- monitoring.tf
|-- networking.tf
|-- outputs.tf
|-- providers.tf
|-- rds.tf
|-- route53.tf
|-- secrets.tf
|-- security_groups.tf
|-- storage.tf
|-- terraform.tfvars.example
|-- variables.tf
|-- versions.tf
|-- vpc_endpoints.tf
|-- vpc_peering.tf
`-- scripts/
    `-- web_server.sh
```

### 7.1 Terraform Foundation

The provider, version, backend, variable, local value, main and output files organise Terraform configuration. The dependency lock file records selected provider versions. The example variables file provides a tracked configuration reference without requiring actual local variable values to be published.

The presence of `backend.tf` does not by itself establish that remote state storage and locking are active.

### 7.2 Networking and Access

`networking.tf`, `security_groups.tf`, `vpc_endpoints.tf` and `vpc_peering.tf` organise network infrastructure, traffic controls, endpoint connectivity and VPC peering configuration.

`iam.tf` contains AWS identity and access configuration for infrastructure responsibilities.

### 7.3 Compute and Traffic Distribution

`ec2.tf`, `alb.tf` and `autoscaling.tf` organise compute, Application Load Balancer and scaling infrastructure. `terraform/scripts/web_server.sh` supports server provisioning.

### 7.4 Storage, Database and Secrets

`storage.tf`, `database.tf`, `rds.tf` and `secrets.tf` organise storage, database and secrets-related infrastructure definitions. PostgreSQL application models and Alembic migrations remain separate from AWS database provisioning.

### 7.5 DNS and TLS

`route53.tf` and `acm.tf` organise DNS and certificate configuration for the AWS infrastructure. DNS routing and HTTPS infrastructure were previously validated during the cloud implementation phase.

### 7.6 Cost Management and Monitoring

`budgets.tf` contains AWS budget configuration. `monitoring.tf` is the tracked location for Terraform monitoring-related configuration. Its presence does not establish that the planned observability platform is operational.

I distinguish historical infrastructure validation from current resource availability because temporary resources have been decommissioned during cost optimisation.

### 7.7 Container Registry and Federated Identity

`ecr.tf` defines the private Amazon ECR repository, including immutable image tags, encryption, scan-on-push configuration and retention of the two most recent images.

`github_oidc.tf` and `github_iam.tf` organise GitHub OIDC and AWS IAM integration. The delivery workflow uses temporary AWS credentials rather than requiring permanent AWS access keys for registry delivery.

I validated the registry delivery workflow and completed the development-stage ECR vulnerability assessment. Production application deployment and production security acceptance remain separate outstanding activities.

## 8. Continuous Integration and Delivery

```text
.github/
`-- workflows/
    `-- ci.yml
```

I maintain automated application validation and container delivery in `.github/workflows/ci.yml`. The workflow performs dependency checks, Python compilation and automated tests before building and scanning the application image.

Successful delivery runs publish the validated image to GHCR and Amazon ECR. The workflow verifies image identity and source revision for both registries. AWS authentication uses OIDC with temporary credentials.

This is Continuous Delivery to container registries. Automatic deployment to a live production application environment has not yet been implemented.

## 9. Automated Testing

```text
tests/
|-- test_authentication.py
`-- test_health.py
```

The current automated test suite covers authentication and health API behaviour. Development and testing dependencies are maintained in `requirements-dev.txt`.

The CI workflow runs the test suite using an isolated SQLite in-memory configuration. PostgreSQL and the multi-container runtime have also been validated separately. The current test directory does not establish comprehensive coverage of every application or infrastructure component.

## 10. Operational Scripts

```text
scripts/
|-- README.md
|-- backup_database.sh
|-- cleanup.sh
|-- configure_ssm.sh
|-- deploy_application.sh
|-- health_check.sh
|-- install_cloudwatch_agent.sh
|-- restore_database.sh
`-- web_server.sh
```

I maintain operational and provisioning scripts separately from application code. Their filenames identify intended responsibilities including database backup and restoration, cleanup, SSM configuration, deployment, health checks, CloudWatch agent installation and web server provisioning.

The [scripts documentation](../../scripts/README.md) provides the supporting script descriptions. A tracked script is not necessarily a validated production automation procedure. The Terraform-specific web server script is maintained separately under `terraform/scripts/`.

## 11. Technical Documentation

```text
docs/
|-- PROJECT_OVERVIEW.md
|-- REQUIREMENTS.md
`-- readme/
    |-- 01-Project-Overview.md
    |-- 02-README-Master-Draft.md
    |-- 03-System-Architecture.md
    |-- 04-Project-Structure.md
    |-- 05-API-Reference.md
    |-- 06-Authentication.md
    |-- 07-Ticket-Lifecycle.md
    |-- 08-Database-Design.md
    |-- 09-Security.md
    |-- 10-DevOps.md
    |-- 11-Infrastructure.md
    |-- 12-Deployment.md
    |-- 13-Enterprise-Technologies.md
    |-- 14-AI-Integration.md
    |-- 15-Project-Status.md
    |-- 16-Roadmap.md
    |-- 17-Getting-Started.md
    |-- 18-License.md
    |-- 19-Screenshots.md
    `-- 20-CloudOps-ServiceDesk-AWS-Enterprise.md
```

I maintain the numbered technical documents to explain the application, architecture, infrastructure, security, delivery workflow and development progress. The root README provides the public repository overview.

The `screenshots/` directory contains implementation evidence, indexed in [19-Screenshots.md](19-Screenshots.md). Individual screenshot files are intentionally omitted from the repository tree in this document.

## 12. Reserved Directories

The following directories currently contain only `.gitkeep` in the tracked inventory:

- `database/`: supporting database resources.
- `diagrams/`: dedicated architecture and infrastructure diagram files.
- `kubernetes/`: future container orchestration manifests.
- `monitoring/`: future observability configurations, including Prometheus, Grafana and Loki.
- `nginx/`: reserved directory; the current Nginx configuration is under `docker/nginx/`.
- `app/utils/`: future shared application utilities.

These placeholders preserve the repository structure in Git. They are not evidence of completed implementations. I will review their continued relevance as the corresponding development phases progress.

## 13. Root Files and Local Configuration

### 13.1 Tracked Root Files

- `README.md`: public project overview and documentation entry point.
- `LICENSE`: project software licence.
- `requirements.txt`: application Python dependencies.
- `requirements-dev.txt`: development and testing dependencies.
- `alembic.ini`: database migration configuration.
- `docker-compose.yml`: local multi-container environment definition.
- `.gitignore`: Git exclusion rules.
- `.dockerignore`: Docker build context exclusion rules.

### 13.2 Local and Sensitive Files

Local environment configuration, virtual environments, caches, Terraform state and credentials are not part of the tracked structure shown above. A local `.env` file may be used for environment-specific settings but must not be published with sensitive values.

I keep actual credentials and sensitive configuration separate from version-controlled source files and documentation. The tracked inventory does not by itself verify the contents of ignored files or every exclusion rule.

## 14. Repository Organisation Principles

I use this structure to maintain separation of concerns, modular development, reproducible infrastructure and clear implementation evidence. Application changes, infrastructure changes and delivery automation can be reviewed independently while remaining part of the same version-controlled project.

The structure also provides a foundation for future orchestration, observability and production deployment without presenting those planned capabilities as completed work.

## 15. Related Documentation

- [Project Overview](01-Project-Overview.md)
- [System Architecture](03-System-Architecture.md)
- [API Reference](05-API-Reference.md)
- [Database Design](08-Database-Design.md)
- [DevOps](10-DevOps.md)
- [Infrastructure](11-Infrastructure.md)
- [Project Status](15-Project-Status.md)
- [Roadmap](16-Roadmap.md)
- [Getting Started](17-Getting-Started.md)
- [Implementation Evidence](19-Screenshots.md)

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Repository inventory

| Location | Discovered files |
| --- | --- |
| .github | 2 |
| Repository root | 8 |
| alembic | 8 |
| ansible | 13 |
| app | 46 |
| database | 1 |
| diagrams | 1 |
| docker | 5 |
| docs | 25 |
| kubernetes | 30 |
| monitoring | 1 |
| nginx | 1 |
| screenshots | 211 |
| scripts | 27 |
| terraform | 29 |
| tests | 11 |

<!-- END GENERATED: documentation-sync -->

## 16. Document Status

Actively maintained. This document reflects the tracked repository inventory reviewed on 23 December 2026, following the AWS OIDC and dual-registry delivery implementation. I will update it when new modules, infrastructure configurations or operational components are introduced.
