# Infrastructure

## 1. Introduction

I am developing CloudOps ServiceDesk using AWS and Terraform to demonstrate reproducible cloud infrastructure engineering. My infrastructure work includes networking, compute, security, storage, database services, configuration management and container delivery. Previously validated resources are documented separately from current configuration and future production deployment.

## 2. Infrastructure objectives

- Provision infrastructure through version-controlled Infrastructure as Code (IaC).
- Separate public and private network resources.
- Establish repeatable deployment and validation procedures.
- Manage access, resource costs and recovery requirements.
- Prepare the platform for container orchestration and production deployment.

## 3. Terraform foundation

The configuration is maintained in `terraform/`. Terraform 1.6 or later is required, with HashiCorp AWS provider constraint `~> 6.13` and random provider constraint `~> 3.7`. The default region is `eu-west-1` and the default environment is development.

I use variables, local values, outputs, provider version constraints and common resource tags to maintain consistent configuration. Infrastructure initialization, formatting, validation, execution planning and provisioning formed part of the earlier IaC milestone. Resource definitions are distributed across service-specific files; an empty `main.tf` does not prevent Terraform from loading them.

The backend configuration is currently empty. Remote state and state locking remain outstanding. The example variable file also requires completion with non-sensitive sample values. Actual variable values and state must not be committed.

## 4. Network architecture

| Resource | Default configuration |
| --- | --- |
| Main VPC | `10.0.0.0/16` |
| Public subnet 1 | `10.0.1.0/24`, `eu-west-1a` |
| Public subnet 2 | `10.0.2.0/24`, `eu-west-1b` |
| Private subnet 1 | `10.0.11.0/24`, `eu-west-1a` |
| Private subnet 2 | `10.0.12.0/24`, `eu-west-1b` |
| Peer VPC | `10.1.0.0/16` |
| Peer subnet | `10.1.1.0/24` |

DNS support and hostnames are enabled. Public subnets assign public IP addresses on launch and share a route table with a default route through the Internet Gateway. Private subnets do not automatically assign public IP addresses and share a private route table. An optional NAT Gateway and Elastic IP in the first public subnet provide outbound connectivity when enabled. The single NAT Gateway design is not a multi-AZ resilient NAT architecture.

The S3 gateway endpoint is associated with the private route table. VPC peering creates a secondary VPC, subnet, Internet Gateway and route table, with routes between the main private route table and peer public route table. These capabilities were previously provisioned and validated; the configuration alone does not establish their current live state.

## 5. Compute and configuration management

The standalone EC2 configuration supports an optional public web server, with an instance profile, security group and IMDSv2 enforcement. The default instance type is `t3.micro`. The User Data script updates package metadata, installs Apache, enables and starts the service, writes a demonstration homepage and restarts Apache.

This demonstrated automated infrastructure provisioning, not production deployment of the FastAPI backend.

Ansible provides a separate configuration management implementation. Its local inventory uses `/usr/bin/python3`; the configuration enables host key checking. The system verification playbook gathers facts, reports operating system and Python versions and checks connectivity. The Apache provisioning playbook uses privilege escalation, installs and enables Apache, creates asset directories, deploys a Jinja2 homepage, CSS, images and gallery JavaScript, and manages ownership and permissions. Previous validation included HTTP verification and idempotency checks. The local inventory is not evidence of remote EC2 fleet management.

## 6. Load balancing and scaling

The optional public Application Load Balancer spans both public subnets. Its instance target group uses HTTP port 80 and checks `/` for HTTP 200 responses. The HTTP listener redirects to HTTPS; the HTTPS listener uses an ACM certificate and forwards traffic to the target group.

The launch template specifies an AMI, instance type, security group, instance profile, key pair and encoded User Data. The Auto Scaling Group spans the two public subnets, optionally attaches to the ALB target group and selects ELB or EC2 health checks accordingly. Its health check grace period is 300 seconds.

Current configured minimum and desired capacities are zero, with a maximum of four. Earlier launch template, target health and scaling validation remains part of the project evidence. The present configuration is not evidence of running highly available application instances. Private application placement and production hardening remain future work.

## 7. Object storage

Amazon S3 was previously provisioned with a randomized bucket suffix, BucketOwnerPreferred ownership, all four public access blocking settings, versioning and AES256 server-side encryption (SSE-S3). The lifecycle rule expires noncurrent object versions after 30 days. This is project object storage, not a configured Terraform remote state backend or proof of application attachment integration.

## 8. Managed database

The optional Amazon RDS PostgreSQL configuration uses engine version 17.5, default instance class `db.t3.micro`, initial storage of 20 GiB and maximum storage of 100 GiB. Storage uses encrypted gp3 volumes. The database subnet group spans the two private subnets, public accessibility is disabled and the dedicated security group restricts database ingress to the web security group.

The current development configuration is single-AZ with one-day backup retention. Production availability, backup retention and deletion safeguards require review. The database password variable is sensitive, but that does not remove secrets from Terraform state.

Earlier work included provisioning, connectivity and configuration verification, an encrypted recovery snapshot and database decommissioning for cost management. Recovery snapshot creation is not equivalent to a tested disaster recovery procedure. The local PostgreSQL container remains distinct from the AWS database.

## 9. Identity, secrets and systems management

The EC2 IAM role trusts the EC2 service and uses an instance profile with AmazonSSMManagedInstanceCore permissions. Previous Systems Manager validation included managed nodes and Session Manager access.

Secrets Manager defines a database credentials secret and version using database variables. The secret resource was previously validated; application runtime retrieval and credential rotation are not established by this configuration.

The ALB, web and RDS security groups separate traffic responsibilities. The current development security configuration requires further review before production, including administrative access, network exposure and least-privilege controls. See [Security](09-Security.md).

## 10. DNS and certificates

Route 53 defines a hosted zone and an optional A alias record targeting the ALB with target health evaluation. ACM uses DNS validation through Route 53. The HTTPS listener uses the TLS 1.3 and 1.2 security policy and the validated certificate. HTTP requests redirect to HTTPS with status 301.

Earlier evidence covers hosted zone records, certificate validation, HTTPS connectivity and redirection. ACM supplies the certificate to the ALB; it is not a separate traffic forwarding service. The backend target connection currently uses HTTP. Temporary infrastructure was subsequently decommissioned for cost management; current DNS and certificate availability require live verification.

## 11. Container delivery infrastructure

The private Amazon ECR repository `cloudops-servicedesk` is configured with immutable tags, AES256 encryption, scan on push and a lifecycle policy retaining the two most recent images. Forced repository deletion is disabled.

GitHub Actions uses an AWS IAM OIDC provider and a dedicated role restricted to the repository identity and main branch. The workflow requests a 900-second temporary session and uses repository-scoped image delivery permissions, with the registry authorization token permission granted separately as required by ECR.

My pipeline builds and scans the application image, publishes to GHCR and ECR, and verifies registry image identity and source revision. I completed the development-stage ECR vulnerability assessment and documented residual security risks. Registry delivery does not deploy the application to a running AWS workload.

## 12. Infrastructure outputs

Terraform exposes the VPC ID and conditional outputs for the standalone web server public IP and HTTP URL, ALB DNS name, RDS endpoint, port and identifier. Outputs for disabled resources evaluate to null. These outputs support infrastructure verification without establishing application production readiness.

## 13. FinOps and resource lifecycle

I use AWS budget notifications, conditional provisioning and deliberate resource decommissioning to manage development costs. The configured monthly cost budget is USD 10, with forecasted expenditure notification at 50 percent and actual expenditure notifications at 80 and 100 percent when the respective thresholds are exceeded. Budget notifications do not cap expenditure.

The NAT Gateway, ALB, standalone EC2 instance and RDS instance have deployment switches that default to false. Auto Scaling desired capacity is zero. Actual deployed values may differ from defaults. Other resources, retained snapshots, registry images and storage can still incur charges.

Previous work included AWS Cost Explorer review, resource cost analysis, recovery snapshot retention and cost optimization. No live billing or infrastructure inventory has been checked during this documentation reconstruction.

## 14. Infrastructure architecture and status

The historically validated web infrastructure follows this logical arrangement:

```text
Internet
  Route 53 DNS
    Public ALB (HTTPS certificate from ACM)
      EC2 web targets across public subnets
        Private RDS database (separate managed service)
```

This is a simplified representation of the infrastructure validation architecture, not proof of an active end-to-end application deployment. The Apache demonstration does not establish a runtime database connection. S3, Secrets Manager and Systems Manager are separate supporting services. The container delivery path is GitHub Actions to GHCR and ECR, with AWS OIDC providing temporary AWS access.

## 15. Remaining infrastructure roadmap

The original enterprise roadmap retains the following outstanding or unverified capabilities:

- CloudWatch monitoring, SNS, CloudTrail and X-Ray. The current `monitoring.tf` is empty.
- AWS WAF and Amazon Inspector.
- Amazon ElastiCache and Amazon EFS.
- AWS Backup strategy and tested recovery procedures.
- Terraform remote state in S3 and state locking (the original roadmap specifies DynamoDB; the final mechanism requires review).
- Kubernetes, Helm, Argo CD and production deployment. EKS remains a possible target rather than an implemented cluster.
- Prometheus, Grafana, Loki, Alertmanager and OpenTelemetry.
- Production network placement, resilience, security and operational validation.

The approved Docs-as-Code milestone will introduce automated synchronization of designated technical documentation sections, with human approval of milestone status and evidence. It is not implemented yet.

## 16. Related documentation

- [System Architecture](03-System-Architecture.md)
- [Database Design](08-Database-Design.md)
- [Security](09-Security.md)
- [DevOps](10-DevOps.md)
- [Deployment](12-Deployment.md)
- [Project Status](15-Project-Status.md)
- [Roadmap](16-Roadmap.md)
- [Screenshot Evidence](19-Screenshots.md)
- [AWS Enterprise Infrastructure](20-CloudOps-ServiceDesk-AWS-Enterprise.md)

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Terraform resource declarations

| Terraform resource type | Declaration count |
| --- | --- |
| aws_acm_certificate | 1 |
| aws_acm_certificate_validation | 1 |
| aws_autoscaling_group | 1 |
| aws_budgets_budget | 1 |
| aws_db_instance | 1 |
| aws_db_subnet_group | 1 |
| aws_ecr_lifecycle_policy | 1 |
| aws_ecr_repository | 1 |
| aws_eip | 1 |
| aws_iam_instance_profile | 1 |
| aws_iam_openid_connect_provider | 1 |
| aws_iam_policy | 1 |
| aws_iam_role | 2 |
| aws_iam_role_policy_attachment | 2 |
| aws_instance | 1 |
| aws_internet_gateway | 2 |
| aws_launch_template | 1 |
| aws_lb | 1 |
| aws_lb_listener | 2 |
| aws_lb_target_group | 1 |
| aws_nat_gateway | 1 |
| aws_route | 3 |
| aws_route53_record | 2 |
| aws_route53_zone | 1 |
| aws_route_table | 3 |
| aws_route_table_association | 5 |
| aws_s3_bucket | 1 |
| aws_s3_bucket_lifecycle_configuration | 1 |
| aws_s3_bucket_ownership_controls | 1 |
| aws_s3_bucket_public_access_block | 1 |
| aws_s3_bucket_server_side_encryption_configuration | 1 |
| aws_s3_bucket_versioning | 1 |
| aws_secretsmanager_secret | 1 |
| aws_secretsmanager_secret_version | 1 |
| aws_security_group | 3 |
| aws_subnet | 5 |
| aws_vpc | 2 |
| aws_vpc_endpoint | 1 |
| aws_vpc_peering_connection | 1 |
| random_id | 1 |

These counts represent Terraform source declarations, not currently deployed resources.

<!-- END GENERATED: documentation-sync -->

## 17. Revision history

| Version | Description |
| --- | --- |
| 1.0 | Initial infrastructure documentation created. |
| 1.1 | Added Terraform Infrastructure as Code (IaC), Amazon VPC, public and private networking, Internet Gateway, NAT Gateway, route tables, Security Groups, IAM, Amazon EC2 deployment, infrastructure automation and updated enterprise infrastructure roadmap. |
| 1.2 | Reconciled infrastructure configuration, historical AWS validation, Ansible, FinOps, ECR and OIDC delivery with the enterprise roadmap and distinguished configured, previously validated and planned capabilities. |

## 18. Document status

Actively maintained. I distinguish historical infrastructure validation from current operational state and outstanding production security acceptance.
