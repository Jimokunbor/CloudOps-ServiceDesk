# Security

## 1. Introduction

I am developing CloudOps ServiceDesk with security controls across the application, database, container delivery pipeline and AWS infrastructure. This document records the implemented controls and separates them from production readiness requirements.

## 2. Security objectives

- Protect credentials and application data.
- Authenticate users and authorize access to resources.
- Reduce unnecessary network and container exposure.
- Deliver validated container images through restricted identities.
- Maintain reproducible infrastructure and security configuration.

## 3. Application identity and access

I implemented bcrypt password hashing, OAuth2 password-form login
and signed JWT access tokens.

Protected requests validate the token signature, permitted algorithm,
expiration, subject and active account state.

I centralized role-based and resource-level ticket authorization
for User, Technician, Manager and Administrator accounts.

Registration validates names, email addresses and password lengths,
rejects unexpected fields and assigns the standard user role.

Passwords are masked in request representations. Authentication
validation responses exclude submitted credential values.

Registration conflict handling uses database transaction rollback.
Login rejects unsupported password byte lengths and preserves
compatibility with existing account email addresses.

I replaced authentication credential debugging with controlled
authentication event logging.

AI operations require authenticated active technician, manager or
administrator accounts. Ticket and AI requests use validated schemas.

These controls have passed local regression validation.

## 4. Database and configuration security

PostgreSQL stores user password hashes and uses primary keys, unique email indexing, foreign keys and enumerations to enforce schema integrity. These constraints complement rather than replace authorization.

SQLAlchemy obtains its connection URL from application settings. Alembic uses the application engine URL instead of a separate hardcoded connection string. Environment files are excluded from Git and the application image by the respective ignore rules.

The local Compose database uses PostgreSQL 17 and a persistent volume. Host port exposure, database readiness checks, debug logging and backup arrangements require review before production use.

## 5. Container image hardening

The application Dockerfile implements the following controls:

- Python 3.14.11 Debian Slim Trixie base image.
- Operating system package updates and package index cleanup.
- Dedicated non-root user and group with ID 10001 and a non-login shell.
- Dedicated application log directory with mode 750.
- Pinned pip and setuptools installation versions.
- Dependency consistency checking with `pip check`.
- Removal of pip after dependency installation.
- Non-root execution of the Uvicorn application.

The `.dockerignore` excludes environment files, private keys, certificates, Terraform state and variables, local databases, logs, tests, documentation and infrastructure source directories from the build context.

The `.gitignore` excludes environment files, Terraform state and plans, local development configuration and logs. Non-sensitive templates are allowed. Ignore rules do not remove previously tracked secrets or guarantee that repository history is clean.

Further hardening includes digest pinning, runtime capability restrictions, filesystem protection and separation of development and production Compose settings.

## 6. CI/CD security controls

The GitHub Actions workflow separates application validation from container delivery. Application validation includes dependency checks, Python compilation and automated tests. Delivery depends on successful validation and is restricted to eligible main-branch runs.

The workflow uses restricted job permissions, disables persisted checkout credentials and generates a masked test secret. The delivery job receives the permissions needed for registry publication and OIDC authentication.

### Container vulnerability scanning

Trivy produces a report of high and critical vulnerabilities, including findings without available fixes. A separate blocking gate rejects high or critical findings with available fixes. Passing this gate does not establish that the image contains no vulnerabilities.

### Image identity verification

A single locally built application image is delivered to GHCR and Amazon ECR. Registry digests are retrieved and validated, and images pulled by digest are checked against the local image identity and source revision. The workflow independently verifies both registry copies; it does not directly compare their manifest digests for equality.

## 7. AWS federated identity

Terraform defines a GitHub OIDC provider with the AWS STS audience and a dedicated IAM delivery role. The trust policy uses exact audience and subject matching, including immutable GitHub owner and repository identifiers and the main branch.

The role permits a maximum session duration of 3600 seconds. The delivery workflow requests temporary credentials for 900 seconds and verifies the assumed identity. Permanent AWS access keys are not required for this workflow.

The ECR policy restricts image upload, retrieval and verification operations to the project repository. The authorization token action uses a wildcard resource because it does not support repository-level restriction.

EC2 uses a separate IAM role and instance profile with the AmazonSSMManagedInstanceCore policy. This separates infrastructure identity from container delivery identity.

## 8. Amazon ECR protection

The private ECR repository is managed through Terraform. Its configuration includes AES256 encryption, immutable tags, scanning on push and a lifecycle policy retaining the two most recent images. Forced repository deletion is disabled.

The workflow publishes unique delivery tags containing source revision and workflow run identifiers. Image immutability and digest verification support traceability. The ECR vulnerability assessment has been accepted with residual risk for development use. Production security acceptance remains outstanding.

## 9. AWS network security

The infrastructure design separates public and private subnets, with route tables, an internet gateway, NAT gateway and dedicated security groups.

The public Application Load Balancer accepts HTTP and HTTPS. The web security group permits HTTP from the ALB security group. The RDS security group permits PostgreSQL traffic from the web security group.

The standalone EC2 configuration requires IMDSv2 and attaches an IAM instance profile. Its public addressing and administrative access configuration require production review. The S3 gateway endpoint is associated with the private route table, supporting access to S3 without routing that traffic through the public internet.

Security groups and routing are separate controls; private subnet placement alone does not establish complete isolation.

## 10. TLS and certificate management

Terraform defines an ACM certificate validated through Route 53 DNS records. The ALB redirects HTTP to HTTPS with HTTP 301 and uses the `ELBSecurityPolicy-TLS13-1-2-2021-06` policy for its HTTPS listener.

TLS terminates at the ALB, which forwards traffic to an HTTP target group. This is not end-to-end TLS. Backend encryption requirements and production deletion protection remain subject to review.

The earlier HTTPS validation concerned the infrastructure demonstration workload, not a confirmed live production deployment of the ServiceDesk API.

## 11. RDS and Secrets Manager

The RDS Terraform configuration defines PostgreSQL 17.5, encrypted GP3 storage, a private subnet group, a dedicated security group and disabled public accessibility. The current development configuration uses Single-AZ deployment, one-day backup retention and no automatic final snapshot on deletion.

Secrets Manager stores database username and password values supplied through Terraform variables. The secret version ignores subsequent changes to its secret string. RDS also ignores password changes in its lifecycle configuration. These settings require a coordinated rotation strategy.

Secret storage is implemented in infrastructure code; application runtime retrieval from Secrets Manager has not been established by this review. Terraform state must be protected because sensitive values can be retained in state even when variable output is masked.

Historical RDS validation and recovery snapshot work should not be interpreted as confirmation of an active production database.

## 12. Validation and acceptance

I successfully completed 299 application regression tests and 47
documentation automation tests.

Validation included secure logging, active-account enforcement,
JWT authentication, registration, login, ticket authorization,
workflow enforcement, AI endpoint protection and HTTP validation.

Python syntax, dependency consistency and Git diff validation passed.

Figure 181 records the local regression results.

The targeted local log review detected no matching sensitive entries.
Historical Docker logs were unavailable, so comprehensive historical
confidentiality has not been established.

Remote application validation, documentation CI and container delivery completed successfully for commit 47bb089. Production security acceptance remains outstanding.

### Kubernetes Metrics Certificate Trust

I enabled kubelet serving certificate bootstrap and verified the
certificate request identity, signer, requested usage and node
DNS and IP identities before individually approving each request.

I validated trusted serving certificates across all three nodes
and deployed Metrics Server with certificate verification enabled
for both kubelet connections and the aggregated Metrics API.

The dedicated Metrics Server CA bundle is delivered to the APIService.
Its service private key is retained in a Kubernetes Secret and
excluded from version control. The CA private key is not retained.

The provisioned service certificate has a 90-day validity period.
Certificate renewal, CA replacement and coordinated trust bundle
updates require controlled maintenance. Automated certificate
rotation remains outstanding.

This implementation does not establish production application-facing
TLS or verified Kubernetes Secret encryption at rest. Comprehensive
Kubernetes security and policy acceptance remains a separate milestone.

## 13. Production readiness priorities

Remaining development activities include:

- Database consistency and migration verification.
- Enterprise identity lifecycle management.
- Infrastructure and network security review.
- Database backup, recovery and credential management.
- Runtime secret integration and repository confidentiality.
- Container runtime protection and vulnerability remediation.
- Operational monitoring and production security acceptance.

Detailed security findings remain subject to controlled remediation
and security review.

## 14. Enterprise security roadmap

Planned enhancements include MFA, SSO, refresh tokens, password reset, account lockout, rate limiting, CORS policy review, security audit logging, CloudTrail, WAF, monitoring and incident response procedures.

OWASP guidance, GDPR security principles and the AWS Well-Architected security pillar provide future review criteria. No formal compliance or certification claim is made.

## 15. Related documentation

- [System Architecture](03-System-Architecture.md)
- [API Reference](05-API-Reference.md)
- [Authentication](06-Authentication.md)
- [Ticket Lifecycle](07-Ticket-Lifecycle.md)
- [Database Design](08-Database-Design.md)
- [DevOps](10-DevOps.md)
- [Infrastructure](11-Infrastructure.md)
- [Screenshots](19-Screenshots.md)
- [AWS Enterprise](20-CloudOps-ServiceDesk-AWS-Enterprise.md)

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Security development status

| Security milestone | Status | Outstanding |
| --- | --- | --- |
| Amazon Elastic Container Registry | accepted with residual risk | Continued vulnerability monitoring and remediation; Production security acceptance |
| Application Security Remediation | validated | Not specified |

Development-stage acceptance does not establish production security acceptance.

<!-- END GENERATED: documentation-sync -->

## 16. Revision history

| Version | Description |
| --- | --- |
| 1.0 | Initial security documentation created. |
| 1.1 | Added Role-Based Access Control (RBAC), Infrastructure as Code (IaC), AWS networking security, EC2 security controls, IAM integration, cloud security architecture and expanded enterprise security roadmap. |
| 1.2 | Updated application, database, container, CI/CD, OIDC, ECR and AWS infrastructure security documentation; separated implemented controls from remediation and production readiness requirements. |
| 1.3 | Recorded application security remediation and 346 successful local regression tests. |
| 1.4 | Documented trusted kubelet serving certificates, secured Metrics Server connections, certificate lifecycle limitations and outstanding production Kubernetes security acceptance. |

## 17. Document status

Actively maintained. Application security remediation has passed local validation. Remote delivery has been validated. Production security acceptance remains outstanding.
