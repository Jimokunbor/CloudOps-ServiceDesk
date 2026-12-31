
# CloudOps ServiceDesk Scripts

## Overview

This directory contains automation scripts used to deploy, configure, monitor and maintain the CloudOps ServiceDesk infrastructure and application.

The scripts support Infrastructure as Code (Terraform), server configuration, application deployment, system administration, monitoring, backup and operational maintenance.

As the project evolves, additional scripts will be introduced to automate enterprise deployment, security and infrastructure management tasks.

---

## Current Scripts

### web_server.sh

#### Web Server Configuration Purpose

Automatically configures a newly created Amazon EC2 instance during its first boot using Terraform User Data.

#### Responsibilities

- Updates the Ubuntu operating system
- Installs the Apache Web Server
- Enables Apache to start automatically after reboot
- Starts the Apache service
- Deploys the CloudOps ServiceDesk landing page

#### Used By

- Terraform EC2 Instance
- Terraform Launch Template
- Auto Scaling Group

#### Web Server Configuration Benefits

This script automatically prepares every new EC2 instance with the required web server configuration, ensuring consistent deployments while eliminating manual server setup.

---

### PostgreSQL Migration Validation

I implemented `database/validate_migrations.py` to validate the complete PostgreSQL migration lifecycle using isolated synthetic test data.

The script tests migration history, unsupported status rejection, transaction rollback, record preservation, schema consistency and complete database reconstruction. It requires a dedicated local database whose name begins with `cloudops_migration_validation_`. It rejects the original application database as a validation target and rolls back temporary test operations.

The PostgreSQL Migration Validation job in `.github/workflows/ci.yml` provides the disposable PostgreSQL 17 service database and executes this script before eligible container delivery. Local validation and remote GitHub Actions execution have both passed.

---

## Planned Scripts

### deploy_application.sh

#### Application Deployment Purpose

Deploys the latest version of the CloudOps ServiceDesk application to the production web server.

#### Application Deployment Benefits

Automates application deployment, making software updates faster, more reliable and consistent across all application servers.

---

### configure_ssm.sh

#### Systems Manager Configuration Purpose

Registers Amazon EC2 instances with AWS Systems Manager (SSM) and configures secure remote administration.

#### Systems Manager Configuration Benefits

Enables secure server management without requiring SSH access, improving operational security and simplifying infrastructure administration.

---

### install_cloudwatch_agent.sh

#### CloudWatch Agent Installation Purpose

Installs and configures the Amazon CloudWatch Agent for centralized monitoring and log collection.

#### CloudWatch Agent Installation Benefits

Provides continuous monitoring of infrastructure health, application performance and system logs, allowing issues to be identified and resolved quickly.

---

### backup_database.sh

#### Database Backup Purpose

Creates automated backups of the PostgreSQL database.

#### Database Backup Benefits

Protects critical application data by creating regular database backups that can be used for recovery after failures or accidental data loss.

---

### restore_database.sh

#### Database Restoration Purpose

Restores PostgreSQL databases from previously created backups.

#### Database Restoration Benefits

Supports disaster recovery by restoring application data quickly, reducing downtime and maintaining business continuity.

---

### health_check.sh

#### Health Check Purpose

Performs automated health checks against the application, web server and supporting infrastructure.

#### Health Check Benefits

Continuously verifies that application services are operating correctly, helping detect failures early and maintain a reliable production environment.

---

### cleanup.sh

#### System Cleanup Purpose

Performs routine server maintenance by removing temporary files and unnecessary system data.

#### System Cleanup Benefits

Maintains server performance, optimizes storage usage and keeps the operating system clean and efficient over time.

---

## Future Scripts

As additional AWS services are implemented, this directory may include automation scripts for:

- AWS Secrets Manager
- Amazon RDS PostgreSQL
- Amazon Route 53
- AWS Certificate Manager (ACM)
- VPC Endpoints
- VPC Peering
- AWS WAF
- Infrastructure validation
- Security hardening
- Disaster recovery
- Performance optimization

---

## Status

Actively Maintained

## Documentation Synchronisation

I maintain automated documentation tooling and regression tests in [scripts/documentation/](documentation/README.md).

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Automation script inventory

| Automation source file |
| --- |
| scripts/backup_database.sh |
| scripts/cleanup.sh |
| scripts/configure_ssm.sh |
| scripts/database/validate_migrations.py |
| scripts/deploy_application.sh |
| scripts/documentation/delivery_scope.py |
| scripts/documentation/generators.py |
| scripts/documentation/install_hook.py |
| scripts/documentation/inventory.py |
| scripts/documentation/metadata.py |
| scripts/documentation/pre_commit.py |
| scripts/documentation/reconciliation.py |
| scripts/documentation/sync_docs.py |
| scripts/documentation/validators.py |
| scripts/health_check.sh |
| scripts/install_cloudwatch_agent.sh |
| scripts/kubernetes/install_metrics_server.py |
| scripts/kubernetes/provision_metrics_server_tls.py |
| scripts/restore_database.sh |
| scripts/web_server.sh |

Script presence does not establish successful operational execution.

<!-- END GENERATED: documentation-sync -->
