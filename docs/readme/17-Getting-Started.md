# Getting Started

## 1. Introduction

This guide explains how to configure, run and validate CloudOps ServiceDesk in a local development environment.

I maintain this guide to provide developers, technical reviewers and contributors with a reproducible approach to exploring the application, its supporting services, infrastructure configuration and automated delivery workflow.

The recommended execution method is Docker Compose because it provides a consistent environment for the application, database, reverse proxy and background processing services.

This guide reflects the current implementation rather than the final production architecture.

---

## 2. Prerequisites

### 2.1 Application Development

The following tools support local application development.

| Software | Purpose |
| --- | --- |
| Git | Repository management and version control |
| Python 3.14.11 | Reference Python runtime used by the application and testing containers |
| Docker Desktop | Local container runtime |
| Docker Compose | Multi-container application orchestration |
| Visual Studio Code | Source code development |
| GitHub Desktop | Optional graphical Git management |
| pgAdmin 4 | Optional PostgreSQL administration |
| Postman | Optional API testing |

Python installation on the host is required for direct local Python development but is not required solely to execute the application through Docker Compose.

### 2.2 Infrastructure and DevOps

The following tools are required when working with the corresponding infrastructure and automation milestones.

- Terraform 1.6 or later.
- AWS CLI.
- An authorized AWS account.
- Ansible.
- Ubuntu or a suitable Linux environment for Ansible execution.
- GitHub account and appropriate repository permissions.

AWS credentials and infrastructure provisioning are not required to run the local Docker Compose application.

### 2.3 Reference Technology Versions

The current application configuration declares the following versions.

| Technology | Version |
| --- | --- |
| Python container runtime | 3.14.11 |
| FastAPI | 0.140.10 |
| SQLAlchemy | 2.0.51 |
| Alembic | 1.18.5 |
| PostgreSQL container | 17 |
| Psycopg | 3.3.4 |
| Pydantic | 2.13.4 |
| PyJWT | 2.15.1 |
| Uvicorn | 0.51.0 |
| Redis container | 7 |
| Redis Python client | 6.4.0 |
| Celery | 5.5.3 |
| Pytest | 9.2.0 |
| Terraform | 1.6 or later |
| Terraform AWS provider | ~> 6.13 |
| Terraform Random provider | ~> 3.7 |

The dependency requirements and container definitions remain the authoritative sources for software versions.

---

## 3. Repository Setup

### 3.1 Clone the Repository

For a new development environment, clone the repository.

```bash
git clone https://github.com/Jimokunbor/CloudOps-ServiceDesk.git
```

Navigate into the project directory.

```bash
cd CloudOps-ServiceDesk
```

An existing development environment does not require another repository clone.

### 3.2 Verify the Repository

```bash
git status
```

Review the current branch and working tree before modifying files.

Existing development changes must be preserved.

---

## 4. Python Virtual Environment

The Python virtual environment provides an isolated environment for local development and automated testing.

### 4.1 Create the Virtual Environment

```powershell
python -m venv .venv
```

### 4.2 Activate the Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

Linux:

```bash
source .venv/bin/activate
```

### 4.3 Verify the Python Environment

```bash
python --version
```

The application and automated testing containers currently use Python 3.14.11.

---

## 5. Dependency Installation

### 5.1 Application Dependencies

Install the application dependencies for host-based development.

```bash
python -m pip install -r requirements.txt
```

### 5.2 Development and Testing Dependencies

Install the development requirements when working with automated tests.

```bash
python -m pip install -r requirements-dev.txt
```

The development requirements include the application dependencies and Pytest.

### 5.3 Dependency Validation

```bash
python -m pip check
```

The application container installs runtime dependencies separately from the isolated testing image.

Development and testing packages are not required in the application delivery image.

---

## 6. Terraform, AWS CLI and Ansible

### 6.1 Verify Terraform

```bash
terraform --version
```

The current Terraform configuration requires version 1.6 or later.

### 6.2 Verify AWS CLI

```bash
aws --version
```

### 6.3 AWS Authentication

AWS infrastructure operations require an authorized AWS identity.

Use an approved AWS authentication method appropriate to the development environment.

Verify the active identity using:

```bash
aws sts get-caller-identity
```

The returned account and identity information should be reviewed privately.

The default AWS region defined by the project infrastructure configuration is:

```text
eu-west-1
```

GitHub Actions uses OpenID Connect federation and temporary AWS credentials for the automated Amazon ECR delivery workflow.

This automated authentication mechanism is separate from local AWS CLI authentication.

AWS credentials must not be committed to the repository or included in documentation, screenshots or application images.

### 6.4 Terraform Configuration Validation

From the repository root, navigate into the Terraform directory.

```bash
cd terraform
```

Initialize the Terraform working directory when required.

```bash
terraform init
```

Validate the configuration.

```bash
terraform validate
```

Check formatting.

```bash
terraform fmt -check -recursive
```

Infrastructure execution plans must be reviewed against the intended AWS account, region, environment and resource configuration.

Terraform apply and destroy operations require separate approval, security review and cost assessment.

Terraform remote state management and state locking remain planned activities.

### 6.5 Ansible

Ansible configuration management has previously been validated using a local Ubuntu environment.

Verify the installation from the appropriate Linux environment.

```bash
ansible --version
```

The existing Ansible implementation includes:

- Inventory configuration.
- System verification.
- Apache provisioning.
- Service management.
- Jinja2 template deployment.
- Static asset deployment.
- HTTP verification.
- Idempotency validation.

The Ansible demonstration is separate from deployment of the complete FastAPI application.

---

## 7. Environment Configuration

### 7.1 Configuration Separation

CloudOps ServiceDesk separates host-based application configuration from Docker service configuration.

| Configuration file | Purpose |
| --- | --- |
| `.env` | Host-based application settings |
| `.env.docker` | Docker application and Celery settings |
| `docker/postgres/.env` | PostgreSQL container settings |
| `app/config.py` | Application configuration loading |
| `app/settings/development.py` | Development configuration |
| `app/settings/production.py` | Production configuration foundation |

The environment files containing credentials are maintained locally and excluded from version control.

### 7.2 Application Settings

The application configuration reads the following environment variables.

| Variable | Purpose |
| --- | --- |
| `APP_NAME` | Application name |
| `APP_VERSION` | Application version |
| `APP_DESCRIPTION` | Application description |
| `APP_HOST` | Application host configuration |
| `APP_PORT` | Application port configuration |
| `ENVIRONMENT` | Application environment |
| `DEBUG` | Debug configuration |
| `DATABASE_URL` | SQLAlchemy database connection |
| `SECRET_KEY` | JWT signing secret |
| `ALGORITHM` | JWT signing algorithm |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | JWT expiration period |

The default application port is 8000, and the default token expiration period is 30 minutes.

The Docker application startup command explicitly binds Uvicorn to port 8000.

### 7.3 Database Configuration

The database connection must correspond to the environment in which the application is running.

For Docker-based execution, the PostgreSQL service is addressed using:

```text
postgres:5432
```

For host-based execution against a locally accessible PostgreSQL service, the database endpoint may be:

```text
127.0.0.1:5432
```

The current development database is named:

```text
cloudops_db
```

The SQLAlchemy connection uses the PostgreSQL Psycopg driver.

Database usernames, passwords and JWT signing secrets must be configured privately.

The PostgreSQL container configuration requires the appropriate PostgreSQL initialization variables, including:

- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `POSTGRES_DB`

The application database connection must match the configured database credentials.

Existing PostgreSQL volumes retain their initialized database configuration. Changing initialization variables does not automatically update existing database credentials.

### 7.4 Redis and Celery Configuration

The current Redis service and Celery configuration use the Docker service hostname `redis`.

The configured Celery broker and result backend use:

```text
redis://redis:6379/0
```

This configuration works within the Docker Compose service network.

Direct host-based execution requires compatible hostname resolution or an approved configuration change.

Docker Compose remains the recommended execution method for the current application.

### 7.5 Configuration Security

Environment files, database credentials, authentication tokens, private keys and Terraform state must not be included in version control.

The repository uses `.gitignore` and `.dockerignore` to exclude sensitive configuration and unnecessary build files.

Production environment configuration exists as a foundation. A validated production deployment and application runtime integration with AWS Secrets Manager remain outstanding.

---

## 8. Run the Application

### 8.1 Option 1 - Docker Compose (Recommended)

Ensure Docker Desktop is running.

Confirm that the required private environment files have been configured.

Build the application containers.

```bash
docker compose build
```

Start the development services.

```bash
docker compose up -d
```

Inspect the service status.

```bash
docker compose ps
```

The current Docker Compose environment contains the following services.

| Service | Container | Published port |
| --- | --- | --- |
| FastAPI | cloudops-api | 8000 |
| PostgreSQL | cloudops-postgres | 5432 |
| Redis | cloudops-redis | 6379 |
| Celery | cloudops-celery | Not published |
| Nginx | cloudops-nginx | 80 |

Docker Compose provides service-name resolution between the containers.

The PostgreSQL and Redis services use persistent named volumes.

- `postgres_data`
- `redis_data`

The current Compose configuration is intended for development. Published service ports, source bind mounts and production network restrictions require further review before production deployment.

### 8.2 Database Migrations

Before executing database migrations, confirm that the application is connected to the intended development database.

Inspect the available migration head.

```bash
docker compose exec app alembic heads
```

Inspect the current database revision.

```bash
docker compose exec app alembic current
```

After confirming the database target and required backup arrangements, apply outstanding migrations when necessary.

```bash
docker compose exec app alembic upgrade head
```

Validate database schema consistency.

```bash
docker compose exec app alembic check
```

Database migrations must not be executed against an unintended database.

The current Docker Compose startup configuration does not automatically execute Alembic migrations.

### 8.3 Application Access

Nginx reverse proxy:

```text
http://localhost
```

Swagger API documentation:

```text
http://localhost/docs
```

Health endpoint:

```text
http://localhost/health/
```

OpenAPI specification:

```text
http://localhost/openapi.json
```

Direct FastAPI access:

```text
http://127.0.0.1:8000
```

These addresses are available when the corresponding local services are running successfully.

### 8.4 Option 2 - Host-Based Development

Host-based execution requires:

- An activated Python virtual environment.
- Installed application dependencies.
- Valid host-based environment configuration.
- An accessible PostgreSQL database.
- A compatible Redis connection.
- A supported Celery worker environment.

The current Redis and Celery service hostnames are designed for Docker networking.

Host-based execution must therefore be configured and validated separately before use.

After verifying the database target, inspect the migration state.

```bash
alembic heads
```

```bash
alembic current
```

Apply outstanding migrations only when required and approved.

```bash
alembic upgrade head
```

Start the FastAPI application.

```bash
uvicorn app.main:app --reload
```

The Celery worker entry point is:

```bash
celery -A app.celery.celery_app worker --loglevel=info
```

Celery worker execution requires a compatible runtime environment. Docker or Linux is preferred for the current worker configuration.

Direct application access:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

Health endpoint:

```text
http://127.0.0.1:8000/health/
```

### 8.5 Stop the Development Environment

Stop the Docker Compose services when required.

```bash
docker compose stop
```

The named database and Redis volumes must be preserved unless their removal is explicitly intended and approved.

Persistent volumes are not a substitute for database backups.

---

## 9. Application and Installation Validation

### 9.1 Container Validation

Confirm that:

- The FastAPI application container starts successfully.
- PostgreSQL is available.
- Redis is available.
- The Celery worker starts successfully.
- Nginx forwards requests to the application.
- The application health check reports the expected status.
- Application logging is available.
- The database schema is consistent with the migration history.

Docker Compose service startup ordering does not independently establish dependency readiness.

### 9.2 API Validation

The current application provides the following API foundations.

- Authentication and user registration.
- JWT login and current user retrieval.
- Role-based access control.
- Ticket creation and retrieval.
- Ticket assignment.
- Ticket status transitions.
- Assigned-ticket dashboard.
- Health reporting.
- AI classification, summarization and priority recommendation interfaces.

Swagger UI provides the current interactive API testing interface.

Authentication and ticket operations must be validated using approved development test accounts and appropriate permissions.

Application security remediation and expanded authorization regression testing have passed locally. Remote delivery has been validated. Production security acceptance remains outstanding.

### 9.3 Background Processing Validation

The Redis and Celery implementation provides an asynchronous task processing foundation.

Validation includes:

- Redis connectivity.
- Celery worker availability.
- Task registration.
- Task dispatch.
- Successful background task execution.

The current notification task demonstrates background processing rather than external email or SMS delivery.

The current health endpoint also dispatches a background task. Separation of health reporting from task execution remains an outstanding improvement.

### 9.4 AI Service Validation

The application includes a modular AI service layer with:

- AI configuration.
- Prompt templates.
- Provider abstraction.
- Response schemas.
- Classification endpoints.
- Summarization endpoints.
- Priority recommendation endpoints.

Provider foundations exist for:

- OpenAI.
- Azure OpenAI.
- Ollama.
- Amazon Bedrock.

The current provider implementations return placeholder responses.

Successful endpoint execution does not establish external AI inference or automated ticket decision-making.

Live provider integration remains planned.

### 9.5 Automated Regression Testing

The current automated testing foundation includes twelve regression tests covering JWT authentication and health endpoint behavior.

Development dependencies are defined in:

```text
requirements-dev.txt
```

The isolated testing container is defined in:

```text
docker/app/Dockerfile.test
```

The testing image uses an isolated SQLite in-memory database and runtime-supplied authentication configuration.

The automated tests have previously passed through local, containerized and GitHub Actions validation.

Testing against SQLite does not replace PostgreSQL integration testing or production acceptance testing. The project now includes a separate automated PostgreSQL migration validation script at `scripts/database/validate_migrations.py`. It requires a dedicated local validation database and must never be directed at `cloudops_db`. GitHub Actions is configured to run this script using an isolated PostgreSQL 17 service container. The PostgreSQL migration validation job has completed successfully through GitHub Actions CI/CD.

### 9.6 Container Security Validation

The application delivery image includes:

- Python Debian Slim base image.
- Operating system package updates.
- Non-root application execution.
- Restricted logging directory permissions.
- Dependency consistency checks.
- Removal of unnecessary packaging tools.
- Sensitive build context exclusions.

Docker Scout and Trivy have been used during previous container security validation.

Passing a defined vulnerability gate does not establish that an image is free from all vulnerabilities.

I completed the development-stage Amazon ECR vulnerability assessment and documented the remaining security risks.

---

## 10. Project Structure

CloudOps ServiceDesk follows a modular repository structure.

```text
CloudOps-ServiceDesk/
├── .github/
├── alembic/
├── ansible/
├── app/
├── database/
├── diagrams/
├── docker/
├── docs/
├── kubernetes/
├── monitoring/
├── nginx/
├── screenshots/
├── scripts/
├── terraform/
├── tests/
├── .dockerignore
├── .gitignore
├── alembic.ini
├── docker-compose.yml
├── LICENSE
├── README.md
├── requirements.txt
└── requirements-dev.txt
```

### 10.1 Application

The `app/` directory contains the FastAPI application, API routes, authentication, business services, database integration, schemas, AI services, logging and background processing configuration.

### 10.2 Database

The `alembic/` directory contains the database migration environment and versioned schema migrations.

### 10.3 Container Configuration

The `docker/` directory contains the application and testing Dockerfiles, Nginx configuration and Redis configuration.

### 10.4 Infrastructure and Automation

The `terraform/` directory contains the AWS Infrastructure as Code configuration.

The `ansible/` directory contains configuration management inventory, playbooks, templates and demonstration website assets.

The `.github/workflows/` directory contains the automated application validation and delivery workflow.

### 10.5 Documentation and Evidence

The `docs/` directory contains project requirements, technical documentation and development records.

The `screenshots/` directory contains technical implementation and validation evidence.

### 10.6 Reserved Development Directories

The repository includes directories reserved for future implementation.

These include Kubernetes, monitoring and additional operational components.

Directory presence does not establish that the corresponding technology has been implemented.

---

## 11. Current Enterprise Technology Stack

### 11.1 Application Development

- Python.
- FastAPI.
- Uvicorn.
- Pydantic.
- REST APIs.
- OpenAPI and Swagger.
- SQLAlchemy.
- PostgreSQL.
- Psycopg.
- Alembic.

### 11.2 Authentication and Security

- JWT authentication.
- OAuth2 bearer-token authentication.
- PyJWT.
- Passlib and bcrypt password hashing.
- Role-Based Access Control.
- Protected API endpoints.

### 11.3 Containerization and Backend Services

- Docker.
- Docker Compose.
- Nginx reverse proxy.
- Redis.
- Celery.
- Persistent container volumes.
- Application logging.
- Docker health checks.
- Environment configuration separation.

### 11.4 Artificial Intelligence Foundation

- Modular AI service layer.
- Provider abstraction.
- Prompt templates.
- Ticket classification interface.
- Ticket summarization interface.
- Ticket priority recommendation interface.

External AI provider integration remains outstanding.

### 11.5 Infrastructure and Configuration Management

- Terraform.
- AWS CLI.
- AWS infrastructure configuration.
- Ansible.
- Apache demonstration provisioning.

### 11.6 DevOps and Continuous Delivery

- Git.
- GitHub.
- GitHub Actions.
- Pytest.
- Docker Buildx.
- Docker Scout.
- Trivy.
- GitHub Container Registry.
- GitHub OpenID Connect federation.
- Amazon Elastic Container Registry.

---

## 12. Enterprise Infrastructure and Development Progress

### 12.1 Previously Validated AWS Infrastructure

The following infrastructure components have been implemented or exercised during previous development milestones.

- AWS provider configuration.
- Terraform variables, local values and outputs.
- Amazon Virtual Private Cloud.
- Public and private subnets.
- Internet Gateway.
- NAT Gateway.
- Public and private route tables.
- Security groups.
- IAM roles and instance profiles.
- Resource tagging.
- Amazon EC2.
- Terraform User Data automation.
- Apache demonstration website.
- Application Load Balancer.
- Target groups and listeners.
- Launch templates.
- Auto Scaling Group.
- Amazon S3.
- Bucket versioning, encryption and lifecycle policies.
- Amazon RDS PostgreSQL.
- Private database connectivity.
- RDS recovery snapshot creation.
- AWS Secrets Manager resource provisioning.
- AWS Systems Manager.
- Session Manager.
- VPC endpoints.
- VPC peering.
- Amazon Route 53.
- AWS Certificate Manager.
- HTTPS and HTTP-to-HTTPS redirection.

These activities establish historical infrastructure implementation and validation.

They do not establish that all resources remain deployed or that the complete FastAPI application is running in production.

### 12.2 AWS Cost Management

AWS cost management activities have included:

- AWS Budgets.
- Budget threshold alerts.
- Billing notifications.
- AWS Cost Explorer.
- Resource cost analysis.
- Cost monitoring.
- Cost optimization.
- Controlled decommissioning of temporary infrastructure.

Temporary AWS resources have previously been decommissioned to control development expenditure.

Retained resources may continue to incur costs.

AWS budget notifications do not impose a hard spending limit.

### 12.3 Ansible Configuration Management

The Ansible milestone has previously demonstrated:

- Local system connectivity.
- Operating system verification.
- Apache installation and configuration.
- Automated website provisioning.
- Template and static asset deployment.
- Service availability.
- Idempotent configuration management.

Production application deployment automation remains outstanding.

### 12.4 GitHub Actions CI/CD

The current GitHub Actions workflow provides:

- Automated dependency installation.
- Dependency consistency validation.
- Python source compilation.
- Automated regression testing.
- Container image construction.
- Container vulnerability reporting.
- Vulnerability gate enforcement.
- Container image publishing.
- Image identity verification.
- Source revision verification.

The application delivery workflow publishes the validated application image to GitHub Container Registry and Amazon ECR.

Docker Hub authentication supports base image retrieval rather than application image delivery.

### 12.5 GitHub OIDC and Amazon ECR

The AWS delivery foundation includes:

- Terraform-managed GitHub OIDC identity provider.
- Dedicated AWS IAM delivery role.
- Temporary AWS credentials.
- Repository-scoped delivery permissions.
- Private Amazon ECR repository.
- Immutable image tags.
- Encryption.
- Scan-on-push configuration.
- Image lifecycle retention.
- Image retrieval and identity verification.

The latest recorded successful dual-registry delivery is GitHub Actions run 14, associated with source commit `72cb8ac`.

Amazon ECR delivery has been accepted at development stage with residual security risks. Production security acceptance remains outstanding.

Publishing an application image to a container registry does not constitute production application deployment.

### 12.6 Outstanding Development Activities

The following activities remain planned or require further implementation and validation.

- Production security acceptance following validated application security remediation.
- Production PostgreSQL readiness and recovery policy acceptance following validated development database consistency remediation.
- Final Amazon ECR vulnerability assessment.
- Documentation reconstruction and acceptance.
- Automated Documentation Synchronisation.
- Remaining AWS enterprise monitoring and security services.
- Terraform remote state and state locking.
- Kubernetes orchestration.
- Amazon EKS evaluation, subject to architecture and cost review.
- Helm.
- Argo CD.
- Enterprise observability.
- Prometheus.
- Grafana.
- Loki.
- Alertmanager.
- OpenTelemetry.
- Extended enterprise ITSM capabilities.
- External AI provider integration.
- Staging and production deployment.
- Production readiness and operational acceptance.

The original fourteen-phase project roadmap remains the authoritative development structure.

---

### Local Kubernetes Foundations Setup

I validated the Kubernetes development environment on Windows using
Docker Desktop with Linux containers, WSL2, Kind and kubectl.

| Component | Validated version |
| --- | --- |
| Docker | 29.7.2 |
| Kind | 0.33.0 |
| kubectl | 1.36.1 |
| Kubernetes | 1.36.4 |
| Calico | 3.33.1 |
| containerd | 2.3.4 |

Run the following commands from the repository root in PowerShell.

#### Verify the local prerequisites

```powershell
docker version
docker context show
wsl --list --verbose
kind version
kubectl version --client
kind get clusters
```

Docker Desktop must be running with Linux containers. The validated
Docker context was `desktop-linux`.

Kind can be installed on Windows using:

```powershell
winget install --id Kubernetes.kind --exact --source winget
```

Restart the terminal if Kind is not immediately available and verify
the installed version.

#### Provision the local cluster

Only create the cluster if `cloudops-dev` does not already exist.

```powershell
kind create cluster --name cloudops-dev --config kubernetes/cluster/kind-config.yaml
```

The cluster configuration pins the Kubernetes node image by digest,
binds the API server to the local loopback interface and disables the
default CNI so that Calico can be installed.

#### Install Calico networking

For a newly provisioned cluster, install the versioned Calico custom
resource definitions and Tigera Operator.

```powershell
kubectl --context kind-cloudops-dev create -f https://raw.githubusercontent.com/projectcalico/calico/v3.33.1/manifests/v3_projectcalico_org.yaml

kubectl --context kind-cloudops-dev create -f https://raw.githubusercontent.com/projectcalico/calico/v3.33.1/manifests/tigera-operator.yaml

kubectl --context kind-cloudops-dev rollout status deployment/tigera-operator -n tigera-operator --timeout=300s
```

Apply the repository-managed network configuration.

```powershell
kubectl --context kind-cloudops-dev apply -f kubernetes/cluster/calico-installation.yaml

kubectl --context kind-cloudops-dev wait --for=condition=Ready nodes --all --timeout=600s

kubectl --context kind-cloudops-dev rollout status deployment/coredns -n kube-system --timeout=300s

kubectl --context kind-cloudops-dev rollout status daemonset/calico-node -n calico-system --timeout=300s
```

Inspect the resulting infrastructure.

```powershell
kubectl --context kind-cloudops-dev get nodes -o wide
kubectl --context kind-cloudops-dev get tigerastatus
kubectl --context kind-cloudops-dev get ippools.projectcalico.org
kubectl --context kind-cloudops-dev get pods -A
kubectl --context kind-cloudops-dev get storageclass
```

#### Run the network validation workloads

```powershell
kubectl --context kind-cloudops-dev apply -f kubernetes/validation/network-smoke-test.yaml

kubectl --context kind-cloudops-dev rollout status deployment/network-server -n cloudops-validation --timeout=300s

kubectl --context kind-cloudops-dev wait --for=condition=Ready pod/network-client -n cloudops-validation --timeout=300s

kubectl --context kind-cloudops-dev get pods -n cloudops-validation -o wide

kubectl --context kind-cloudops-dev exec -n cloudops-validation network-client -- nslookup network-server.cloudops-validation.svc.cluster.local

kubectl --context kind-cloudops-dev exec -n cloudops-validation network-client -- wget -q -O - http://network-server:8080
```

The expected HTTP response is `CloudOps ServiceDesk network validation`.
The server and client should be scheduled on different worker nodes.

#### Run the persistent storage validation workload

After the networking manifest creates the validation namespace, deploy
the storage validation configuration.

```powershell
kubectl --context kind-cloudops-dev apply -f kubernetes/validation/storage-smoke-test.yaml

kubectl --context kind-cloudops-dev rollout status deployment/storage-validation -n cloudops-validation --timeout=300s

kubectl --context kind-cloudops-dev get pvc -n cloudops-validation
```

The PVC should report `Bound`.

Write and verify a synthetic test record.

```powershell
kubectl --context kind-cloudops-dev exec -n cloudops-validation deployment/storage-validation -- sh -c 'echo CloudOps-storage-validation > /data/validation.txt'

kubectl --context kind-cloudops-dev exec -n cloudops-validation deployment/storage-validation -- cat /data/validation.txt
```

For persistence validation, record the original pod, PVC and PV
identities. Delete only the storage validation pod and wait for its
replacement to become Ready. Verify that the storage identities and
original file content remain unchanged.

#### Remove temporary validation resources

Only remove the dedicated synthetic validation resources after
completing the tests.

The local storage class uses the `Delete` reclaim policy. Removing the
test PVC releases its dedicated volume and permanently removes its
synthetic data.

```powershell
kubectl --context kind-cloudops-dev delete deployment network-server storage-validation -n cloudops-validation --cascade=foreground --wait=true

kubectl --context kind-cloudops-dev delete pod network-client -n cloudops-validation

kubectl --context kind-cloudops-dev delete service network-server -n cloudops-validation

kubectl --context kind-cloudops-dev delete pvc storage-validation -n cloudops-validation

kubectl --context kind-cloudops-dev get deployment,pod,service,pvc -n cloudops-validation

kubectl --context kind-cloudops-dev get nodes
```

Verify that the temporary persistent volume has also been removed.
Retain the validation namespace and reusable configuration manifests.

These procedures establish the locally validated Kubernetes foundation.
They do not deploy CloudOps ServiceDesk application components or create
AWS infrastructure.

Implementation evidence is recorded in Figures 183-185.

### Local Kubernetes Application Deployment

The following procedure describes the dependency order of the validated
CloudOps ServiceDesk deployment into the existing Kind development cluster.

#### Prerequisites and safety checks

Run all commands from the repository root in PowerShell.

```powershell
kubectl config current-context
kubectl --context kind-cloudops-dev get nodes
kubectl --context kind-cloudops-dev get storageclass
```

The target context must be `kind-cloudops-dev`. All three nodes must be
Ready, Calico must be healthy and the default `standard` StorageClass
must be available.

Do not apply the initial provisioning procedure to an existing populated
database or replace its credentials without a controlled recovery or
credential rotation plan.

#### Secure resource metrics prerequisites

The Kind configuration enables kubelet serving certificate
bootstrap. A newly provisioned cluster requires controlled
verification and approval of its kubelet serving certificate
requests before Metrics Server can retrieve trusted metrics.

Inspect the pending certificate requests:

```powershell
kubectl --context kind-cloudops-dev get csr
kubectl --context kind-cloudops-dev get nodes -o wide
```

Verify the requestor, serving signer, requested usages, subject
and DNS and IP identities before individually approving each
trusted request. Do not approve all pending certificate requests
indiscriminately.

Use `scripts/kubernetes/provision_metrics_server_tls.py` to
provision the dedicated Metrics Server service certificate and
Secret after reviewing its implementation and confirming that
the existing Secret will not be overwritten.

The Metrics Server installer retrieves the public CA certificate
and renders the APIService configuration without including the
private key in repository manifests.

Review the installer dry run before creating a new installation:

```powershell
python scripts/kubernetes/install_metrics_server.py
python scripts/kubernetes/install_metrics_server.py --apply

kubectl --context kind-cloudops-dev -n kube-system rollout status deployment/metrics-server
kubectl --context kind-cloudops-dev wait --for=condition=Available apiservice/v1beta1.metrics.k8s.io --timeout=120s
kubectl --context kind-cloudops-dev top nodes
```

Do not repeat initial certificate or Metrics Server provisioning
against the existing installation. Certificate lifecycle maintenance
requires a controlled renewal procedure; TLS verification must not
be disabled to resolve certificate failures.

#### Application namespace and configuration

For a new deployment only:

```powershell
kubectl --context kind-cloudops-dev create -f kubernetes/application/namespace.yaml
kubectl --context kind-cloudops-dev create -f kubernetes/application/configmaps.yaml
```

Provision the following Secrets through the secure credential management
procedure before creating the workloads.

| Secret | Required keys |
| --- | --- |
| postgres-secret | POSTGRES_PASSWORD |
| postgres-app-secret | APP_DB_PASSWORD |
| cloudops-secret | DATABASE_URL, SECRET_KEY |

The database connection must target the internal `postgres` Service,
database `cloudops_k8s_db` and application account `cloudops_app`.

Generate independent administrator, application and JWT credentials
using a cryptographically secure generator. Keep credentials outside
version control and maintain an encrypted recovery backup.

For the existing Windows development deployment, I retained an encrypted
credential recovery file outside the repository. Recovery requires the
authorized Windows user and machine. Do not display its contents or
commit this file.

The repository does not include deployable plaintext Secret manifests.
Credential provisioning and recovery remain controlled manual
prerequisites rather than a fully automated bootstrap process.

#### PostgreSQL deployment and initial migration

For an empty database only:

```powershell
kubectl --context kind-cloudops-dev create -f kubernetes/application/postgres.yaml

kubectl --context kind-cloudops-dev -n cloudops-app rollout status statefulset/postgres

kubectl --context kind-cloudops-dev create -f kubernetes/application/database-migration.yaml

kubectl --context kind-cloudops-dev -n cloudops-app wait --for=condition=complete job/database-migration --timeout=300s
```

Verify the migration Job output and expected revision `202612250001`
before deploying FastAPI. The initial migration Job contains protections
against execution on an already migrated database and is not intended
as a general-purpose upgrade mechanism.

#### Redis, Celery, FastAPI and Nginx

Deploy each dependency and verify readiness before continuing.

```powershell
kubectl --context kind-cloudops-dev create -f kubernetes/application/redis.yaml
kubectl --context kind-cloudops-dev -n cloudops-app rollout status statefulset/redis

kubectl --context kind-cloudops-dev create -f kubernetes/application/celery.yaml
kubectl --context kind-cloudops-dev -n cloudops-app rollout status deployment/celery-worker

kubectl --context kind-cloudops-dev create -f kubernetes/application/api.yaml
kubectl --context kind-cloudops-dev -n cloudops-app rollout status deployment/cloudops-api

kubectl --context kind-cloudops-dev create -f kubernetes/application/nginx.yaml
kubectl --context kind-cloudops-dev -n cloudops-app rollout status deployment/cloudops-nginx
```

#### Application autoscaling and disruption protection

After Metrics Server and FastAPI become available, create the
autoscaling configuration for a new deployment:

```powershell
kubectl --context kind-cloudops-dev create -f kubernetes/application/api-hpa.yaml
kubectl --context kind-cloudops-dev -n cloudops-app get hpa cloudops-api
kubectl --context kind-cloudops-dev -n cloudops-app get deployment cloudops-api
kubectl --context kind-cloudops-dev -n cloudops-app get pods -l app=cloudops-api -o wide
```

Wait until two healthy replicas are available across both eligible
worker nodes before creating the disruption budget.

```powershell
kubectl --context kind-cloudops-dev create -f kubernetes/application/api-pdb.yaml
kubectl --context kind-cloudops-dev -n cloudops-app get pdb cloudops-api
```

The API Deployment manifest includes topology spread constraints,
controlled rolling updates and native graceful termination.
Replica ownership remains with the HPA rather than a fixed
deployment replica count.

Review the existing resources before repeating any deployment
operation. Do not manually scale an HPA-managed Deployment as a
normal operating procedure.

#### Traefik Ingress deployment

Before creating the Traefik controller, inspect the current Kubernetes
API Service, control-plane endpoint and Nginx Service:

```powershell
kubectl --context kind-cloudops-dev -n default get service kubernetes
kubectl --context kind-cloudops-dev -n default get endpointslices -l kubernetes.io/service-name=kubernetes
kubectl --context kind-cloudops-dev -n cloudops-app get service nginx
```

Review and refresh the corresponding IP restrictions in
`kubernetes/ingress/traefik.yaml` if the cluster addresses differ from
the recorded development environment.

Validate the manifests with server-side dry runs before deployment.

```powershell
kubectl --context kind-cloudops-dev create -f kubernetes/ingress/namespace.yaml
kubectl --context kind-cloudops-dev create -f kubernetes/ingress/rbac.yaml
kubectl --context kind-cloudops-dev create -f kubernetes/ingress/traefik.yaml

kubectl --context kind-cloudops-dev -n cloudops-ingress rollout status deployment/traefik

kubectl --context kind-cloudops-dev create -f kubernetes/ingress/cloudops-ingress.yaml
```

The dedicated controller ServiceAccount must not have permission to
read Secrets in `cloudops-app`.

Automatic Traefik version checking and anonymous usage reporting are
disabled. Software version and vulnerability maintenance must therefore
be performed through the engineering maintenance process.

#### Local application access

Open a dedicated PowerShell terminal and start loopback-only forwarding:

```powershell
kubectl --context kind-cloudops-dev -n cloudops-ingress port-forward --address 127.0.0.1 service/traefik 8080:80
```

From another terminal, test the configured Ingress hostname:

```powershell
curl.exe --noproxy "*" --resolve cloudops.localhost:8080:127.0.0.1 http://cloudops.localhost:8080/openapi.json
```

Swagger documentation is available at:

`http://cloudops.localhost:8080/docs`

Stop port forwarding with Ctrl+C when finished.

This is local HTTP development access. Do not expose the port-forward
on a public interface or treat it as a production TLS endpoint.

#### Validation and cleanup

I retained independent validation manifests for PostgreSQL, database
schema consistency, Redis networking, Celery tasks, FastAPI
connectivity, application functionality and Nginx proxy routing.

Reliability validation manifests additionally cover health probes,
horizontal scaling, HPA load testing and end-to-end HTTP availability.
Coordinate controlled disruptions with active load tests, verify
the disruption budget and retain original unsuccessful results
before repeating a test.

Execute validation Jobs individually after reviewing their prerequisites.
The initial functional validation Job requires an empty application
database and creates synthetic accounts and a ticket. It removes its
synthetic records after testing. If a Job fails or is interrupted,
verify the residual state before attempting another execution.

Remove only confirmed terminal temporary validation Jobs after
reviewing their results, archiving failure findings where applicable
and capturing evidence.

Do not delete the PostgreSQL or Redis StatefulSets, persistent volume
claims or application namespace during validation cleanup.

The complete platform can be inspected with:

```powershell
kubectl --context kind-cloudops-dev -n cloudops-app get deployments,statefulsets,pvc,services,networkpolicies
kubectl --context kind-cloudops-dev -n cloudops-ingress get deployments,services,ingress,networkpolicies
```

Figures 186-200 document the original implementation and local
acceptance. Remote repository, automated Kubernetes CI and production
acceptance remain separate activities.

## 13. Troubleshooting

### 13.1 Docker and Container Services

Common issues include:

- Docker Desktop not running.
- Container build failures.
- Container startup failures.
- Port conflicts.
- Missing environment files.
- Application health check failures.
- Incorrect service configuration.

Inspect the current service status.

```bash
docker compose ps
```

Review relevant service logs privately.

Logs must be checked for sensitive information before being shared.

### 13.2 PostgreSQL and Database Migrations

Common issues include:

- Incorrect database hostname.
- Database connection failures.
- Credential mismatches.
- Incorrect database selection.
- PostgreSQL initialization differences.
- Alembic revision conflicts.
- Database schema inconsistencies.

Confirm the intended database connection and migration history before making corrective changes.

Do not remove database volumes or rewrite migration history as a routine troubleshooting operation.

### 13.3 Redis and Celery

Common issues include:

- Redis service unavailable.
- Incorrect hostname resolution.
- Celery worker startup failures.
- Task registration failures.
- Broker connectivity failures.

The current Redis and Celery configuration depends on Docker service-name resolution.

Verify that the services are running within the expected network.

### 13.4 Application Dependencies

Common issues include:

- Incorrect Python environment.
- Missing dependencies.
- Incompatible dependency versions.
- Incorrect virtual environment activation.

Validate dependency consistency using:

```bash
python -m pip check
```

### 13.5 Terraform and AWS

Common issues include:

- Terraform or AWS CLI installation problems.
- Incorrect AWS identity or region.
- Insufficient IAM permissions.
- Terraform initialization or validation failures.
- Infrastructure state inconsistencies.
- Security group configuration issues.
- Routing configuration issues.
- Resource provisioning failures.
- Unexpected infrastructure costs.

Review the intended infrastructure configuration, AWS identity and execution plan before making changes.

### 13.6 GitHub Actions and Container Delivery

Common issues include:

- Dependency installation failures.
- Automated regression test failures.
- Container build failures.
- Vulnerability gate failures.
- Container registry authentication failures.
- OIDC trust configuration issues.
- Amazon ECR permission failures.
- Immutable image tag conflicts.
- Image identity or source revision verification failures.

Review the relevant workflow execution and sanitized diagnostic information before modifying the delivery configuration.

---

## 14. Related Documentation

- [Project Overview](01-Project-Overview.md)
- [System Architecture](03-System-Architecture.md)
- [Project Structure](04-Project-Structure.md)
- [API Reference](05-API-Reference.md)
- [Authentication](06-Authentication.md)
- [Database Design](08-Database-Design.md)
- [Security](09-Security.md)
- [DevOps](10-DevOps.md)
- [Infrastructure](11-Infrastructure.md)
- [Deployment](12-Deployment.md)
- [Enterprise Technologies](13-Enterprise-Technologies.md)
- [AI Integration](14-AI-Integration.md)
- [Project Status](15-Project-Status.md)
- [Project Roadmap](16-Roadmap.md)
- [License](18-License.md)
- [Screenshots](19-Screenshots.md)
- [AWS Enterprise Documentation](20-CloudOps-ServiceDesk-AWS-Enterprise.md)

---

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Pinned dependency requirements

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

### Environment configuration inventory

| Environment variable |
| --- |
| ACCESS_TOKEN_EXPIRE_MINUTES |
| ALGORITHM |
| APP_DESCRIPTION |
| APP_HOST |
| APP_NAME |
| APP_PORT |
| APP_VERSION |
| DATABASE_URL |
| DEBUG |
| ENVIRONMENT |
| SECRET_KEY |

Only variable names are extracted. Confidential configuration values are excluded.

<!-- END GENERATED: documentation-sync -->

## 15. Revision History

Historical revision descriptions are retained as records of earlier development checkpoints rather than current production acceptance statements.

| Version | Description |
| --- | --- |
| 1.0 | Initial Getting Started guide created. |
| 1.1 | Added Docker Compose deployment instructions. |
| 1.2 | Added Enterprise Health API and Docker execution workflow. |
| 1.3 | Added Structured Logging, Environment Separation, Redis Integration and Celery Background Processing. |
| 1.4 | Added Artificial Intelligence Service Layer and AI API execution workflow. |
| 1.5 | Added Terraform installation, AWS CLI configuration, Infrastructure as Code (IaC) workflow, Terraform validation and AWS authentication setup. |
| 1.6 | Updated enterprise infrastructure progress to include completed AWS networking, security groups, EC2 deployment, Apache web server provisioning and infrastructure verification. |
| 1.7 | Reconciled the Getting Started guide with the current application dependencies, environment configuration, Docker architecture, database migration procedures, automated testing, container security, previously validated AWS infrastructure, Ansible, GitHub Actions, GHCR, OIDC and Amazon ECR. Corrected documentation references and distinguished implemented functionality from outstanding development and acceptance activities. |
| 1.8 | Updated PostgreSQL migration testing guidance and database remediation acceptance status. |
| 1.9 | Added repeatable Kind cluster setup, Calico installation, networking and persistent storage validation, and controlled resource cleanup. |
| 1.10 | Added local Kubernetes application deployment order, secure credential prerequisites, initial database migration, stateful workloads, Traefik Ingress, loopback access and validation cleanup guidance. |
| 1.11 | Added secure Metrics Server prerequisites, autoscaling deployment order, disruption protection, graceful termination guidance and controlled reliability validation procedures. |

---

## 16. Document Status

Actively Maintained.

Current engineering phase: Phase 7 - DevOps & Platform Engineering.

Parallel documentation activity: Phase 11 - Repository & Documentation.

The application remains under active development. Final production deployment and operational acceptance remain outstanding.
