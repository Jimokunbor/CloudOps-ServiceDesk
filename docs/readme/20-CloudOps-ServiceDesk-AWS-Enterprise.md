# CloudOps ServiceDesk AWS Enterprise

Enterprise Cloud Infrastructure Documentation

Project: CloudOps ServiceDesk

Cloud Platform: Amazon Web Services (AWS)

Infrastructure as Code: Terraform

Architecture Type: Production-Oriented Enterprise Infrastructure

---

## 1. Introduction

### Purpose

I developed the AWS infrastructure for CloudOps ServiceDesk to demonstrate enterprise cloud engineering, infrastructure automation, network segmentation, secure access, scalable computing and automated software delivery.

I use Terraform to define and maintain infrastructure through version-controlled configuration rather than relying exclusively on manual cloud provisioning.

I distinguish between infrastructure previously deployed and validated, infrastructure declared in Terraform and infrastructure currently operating in AWS.

The existence of a Terraform configuration does not independently confirm that the corresponding AWS resource is currently deployed.

---

## 2. AWS Enterprise Architecture

I developed a multi-tier AWS architecture covering networking, identity management, security, compute, load balancing, database services, object storage and automated container delivery.

My architecture includes the following previously implemented capabilities:

- Public and private network segmentation.
- Multi-Availability Zone network design.
- Controlled internet connectivity.
- IAM-based resource access.
- Load-balanced computing infrastructure.
- Automatic horizontal scaling.
- Secure database connectivity.
- Encrypted object storage.
- DNS management and HTTPS connectivity.
- Private container image storage.
- Federated authentication for automated software delivery.

I retain the detailed architecture and implementation explanations in the system architecture and infrastructure documentation.

---

## 3. AWS Services Implemented

### Networking

I implemented and validated:

- Amazon Virtual Private Cloud (VPC).
- Public and private subnets.
- Internet Gateways.
- NAT Gateway.
- Public and private route tables.
- Security groups.
- Amazon S3 Gateway VPC Endpoint.
- VPC peering and associated routing.

### Identity and Security

I implemented and validated:

- AWS Identity and Access Management (IAM).
- IAM roles and instance profiles.
- AWS Secrets Manager.
- AWS Systems Manager (SSM).
- AWS GitHub OpenID Connect (OIDC) integration.
- GitHub Actions IAM trust relationships.
- Least-privilege Amazon ECR access policies.

I use IAM policies and federated authentication to establish controlled access between infrastructure resources and software delivery workflows.

### Compute and Load Balancing

I previously deployed and validated:

- Amazon EC2.
- EC2 launch templates.
- Auto Scaling Groups.
- Application Load Balancer (ALB).
- Target groups and target health verification.
- HTTP and HTTPS listener configurations.

### Object Storage

I implemented Amazon S3 with:

- Bucket versioning.
- Server-side encryption.
- Lifecycle configuration.
- Public access restrictions.
- Bucket ownership controls.

### Database Infrastructure

I previously deployed and validated Amazon RDS PostgreSQL, including database connectivity, configuration and security controls.

I also recorded database recovery snapshot creation and the subsequent controlled decommissioning of the RDS instance.

This historical implementation does not establish an active production database deployment.

### DNS and Transport Security

I implemented and validated:

- Amazon Route 53 hosted zones and DNS records.
- AWS Certificate Manager certificate validation.
- HTTPS application access.
- HTTP-to-HTTPS redirection.
- Application Load Balancer certificate attachment.

I subsequently recorded the controlled shutdown of temporary HTTPS testing infrastructure.

### AWS Cost Management and FinOps

I implemented and validated practical AWS Financial Operations (FinOps) activities to monitor cloud expenditure, manage resource lifecycle requirements and reduce unnecessary infrastructure costs.

My recorded implementation includes:

- Terraform-managed AWS Budgets.
- Budget threshold alerts and billing notifications.
- Forecasted cost alert verification.
- AWS Cost Explorer service cost analysis.
- Encrypted Amazon RDS recovery snapshots.
- Controlled RDS infrastructure decommissioning.
- Post-optimization cost analysis.
- Temporary HTTPS infrastructure shutdown.
- Post-shutdown Terraform state consistency verification.

I preserve the original evidence in Figures 109-117, 119, 125 and 126.

I distinguish budget monitoring and cost alerts from hard spending limits. Ongoing cost review and production cost forecasting remain required.

### Container Registry and Software Delivery

I introduced Amazon Elastic Container Registry (ECR) as the AWS container registry for CloudOps ServiceDesk.

I implemented private repository configuration, immutable image tags, encryption, vulnerability scanning and image lifecycle management.

I integrated GitHub Actions with AWS through OIDC authentication and established automated image delivery to GitHub Container Registry and Amazon ECR.

I recorded the container runtime hardening, successful registry publication and development-stage vulnerability assessment in the implementation evidence register.

---

## 4. AWS Infrastructure Build Progress

I developed the infrastructure incrementally, validating individual services before introducing additional dependencies.

The historical implementation sequence includes:

1. Terraform configuration and AWS provider setup.
2. Enterprise networking and security groups.
3. IAM roles and instance profiles.
4. EC2 computing infrastructure.
5. Application Load Balancer.
6. Launch templates and automatic scaling.
7. Amazon S3 object storage.
8. Amazon RDS PostgreSQL.
9. AWS Secrets Manager.
10. AWS Systems Manager.
11. VPC Endpoint and VPC Peering.
12. Amazon Route 53.
13. AWS Certificate Manager.
14. AWS Budgets, Cost Explorer and infrastructure cost optimization.
15. HTTPS infrastructure validation and controlled post-testing shutdown.
16. Configuration management and automation.
17. Amazon ECR and secure OIDC delivery integration.
18. Container security hardening and vulnerability assessment.

I retain the original dated implementation evidence in the screenshot documentation.

This sequence describes historical engineering activities rather than an inventory of currently running AWS resources.

---

## 5. Enterprise Infrastructure Summary

| Engineering Area | Historical Implementation |
| --- | --- |
| Infrastructure as Code | Terraform configuration and validated provisioning |
| Networking | Multi-tier VPC architecture and routing |
| Identity and Access | IAM, instance profiles, SSM and GitHub OIDC |
| Compute | EC2, launch templates and automatic scaling |
| Load Balancing | ALB and HTTP/HTTPS validation |
| Object Storage | Versioned and encrypted Amazon S3 |
| Database Infrastructure | Previously validated RDS PostgreSQL deployment and recovery evidence |
| DNS and Certificates | Route 53 and ACM |
| AWS Cost Management and FinOps | AWS Budgets, Cost Explorer, recovery snapshots and controlled resource decommissioning |
| Container Delivery | GHCR and private Amazon ECR integration |
| Container Security | Runtime hardening and vulnerability assessment |

I maintain changing implementation and acceptance information through my central project metadata and source inventory.

---

## 6. Enterprise Features

Through this infrastructure implementation, I have demonstrated:

- Infrastructure as Code.
- Repeatable resource provisioning.
- Infrastructure lifecycle management.
- AWS Cost Management and FinOps.
- Network isolation and controlled connectivity.
- IAM-based access management.
- Federated CI/CD authentication.
- Scalable compute architecture.
- Secure object storage.
- DNS and certificate management.
- Automated container image delivery.
- Container vulnerability assessment.
- Version-controlled technical evidence.

I distinguish development-stage infrastructure validation from production operational readiness and security acceptance.

---

## 7. AWS Roadmap

I maintain the authoritative implementation roadmap in:

[CloudOps ServiceDesk Roadmap](16-Roadmap.md)

My future AWS implementation activities remain governed by the established roadmap, including the remaining production integration, monitoring, infrastructure auditing, application protection and enterprise backup requirements.

These include planned capabilities involving Amazon CloudWatch, AWS CloudTrail, AWS WAF and a broader AWS backup strategy.

I do not classify a planned service as implemented solely because a reserved directory or configuration file exists.

---

## 8. Repository References

- [System Architecture](03-System-Architecture.md)
- [Infrastructure](11-Infrastructure.md)
- [DevOps](10-DevOps.md)
- [Deployment](12-Deployment.md)
- [Project Status](15-Project-Status.md)
- [Roadmap](16-Roadmap.md)
- [Implementation Evidence](19-Screenshots.md)
- [Terraform Configuration](../../terraform/)
- [Operational Scripts](../../scripts/)
- [Project Metadata](../metadata/project.json)

---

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

### AWS container delivery status

| Delivery property | Recorded value |
| --- | --- |
| ECR repository | cloudops-servicedesk |
| AWS region | eu-west-1 |
| Source commit | 0fbc191 |
| Workflow run ID | 51702622468 |
| Milestone status | accepted with residual risk |

Registry publication does not establish production application deployment.

### Development checkpoint

| Checkpoint property | Recorded value |
| --- | --- |
| Engineering phase | 7 |
| Documentation phase | 11 |
| Current milestone | database-consistency-remediation |
| Last reviewed | 2026-12-25 |

<!-- END GENERATED: documentation-sync -->

## 9. Document Status

Actively maintained.

I preserve historical infrastructure implementation details while maintaining changing technical information through the documentation synchronisation engine.

I record production acceptance only after the relevant implementation and validation requirements have been satisfied.

---

## 10. Revision History

| Version | Description |
| --- | --- |
| 1.0 | Initial AWS enterprise infrastructure documentation established. |
| 1.1 | Reconciled the AWS enterprise documentation with historical infrastructure validation, RDS recovery and decommissioning evidence, secure OIDC integration, Amazon ECR delivery and development-stage security assessment. Introduced automated technical inventory and controlled revision maintenance. |
| 1.2 | Explicitly documented verified AWS Cost Management and FinOps practices, including AWS Budgets, Cost Explorer, recovery snapshots, controlled resource decommissioning and cost optimization evidence. |
