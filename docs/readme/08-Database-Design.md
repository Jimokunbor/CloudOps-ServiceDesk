# Database Design

## 1. Introduction

I designed the CloudOps ServiceDesk database around PostgreSQL and SQLAlchemy to provide a maintainable relational foundation for user accounts and support tickets. Alembic manages schema evolution through version-controlled migrations.

This document describes the application database, local container integration and AWS RDS infrastructure developed during the project. Infrastructure configuration and historical validation are distinguished from current deployment status.

## 2. Database Objectives

- Maintain relational integrity and consistent application data.
- Separate database configuration, models and session management.
- Protect account credentials through password hashing.
- Support repeatable schema migrations and persistent storage.
- Prepare the database for future enterprise ITSM capabilities.

## 3. Technology Stack

| Technology | Responsibility |
| --- | --- |
| PostgreSQL | Relational database management |
| SQLAlchemy | ORM, engine and session management |
| Alembic | Schema migration management |
| UUID | Entity identifiers |
| Pydantic | API data validation |
| Docker Compose | Local database container orchestration |
| Terraform | AWS database infrastructure definition |
| Amazon RDS | Managed PostgreSQL infrastructure |

## 4. Source Code Organisation

| Path | Responsibility |
| --- | --- |
| `app/db/base.py` | Declarative model base |
| `app/db/database.py` | Database engine |
| `app/db/session.py` | Session factory and request dependency |
| `app/models/user.py` | User entity |
| `app/models/ticket.py` | Ticket entity |
| `app/core/roles.py` | Application role enumeration |
| `app/core/status.py` | Application ticket status enumeration |
| `alembic/env.py` | Migration environment |
| `alembic/versions/` | Version-controlled schema revisions |
| `docker-compose.yml` | Local service configuration |
| `terraform/rds.tf` | RDS instance and subnet group |

The tracked `terraform/database.tf` file is currently empty and does not define a database resource.

## 5. Database Connection and Sessions

The SQLAlchemy engine uses `settings.DATABASE_URL`. SQL statement echoing is controlled by `settings.DEBUG`. Connection credentials should be supplied through protected environment configuration rather than committed to the repository.

`SessionLocal` binds sessions to the engine with automatic commit and automatic flush disabled. The `get_db()` dependency creates a session, yields it to the application and closes it in a `finally` block. Application services are responsible for committing changes. Session cleanup does not constitute a complete transaction retry or error recovery strategy.

The shared declarative base exposes model metadata to Alembic. User and Ticket models are imported into the migration environment so their table definitions are registered.

## 6. Current Relational Schema

### Users Table

| Column | Type | Constraint or behaviour |
| --- | --- | --- |
| `id` | UUID | Primary key, required |
| `full_name` | VARCHAR(100) | Required |
| `email` | VARCHAR(255) | Required, unique index |
| `password_hash` | VARCHAR(255) | Required |
| `role` | userrole enum | Required |
| `is_active` | BOOLEAN | Required |
| `created_at` | TIMESTAMP WITH TIME ZONE | Required |
| `updated_at` | TIMESTAMP WITH TIME ZONE | Required |

The application model generates UUID identifiers, defaults new accounts to the User role and sets active status to true. Timestamp values are managed by the application model. These ORM defaults should not be confused with database server defaults: the reviewed migrations do not declare server defaults for these columns.

The unique index `ix_users_email` prevents duplicate email values at database level. Friendly handling of duplicate registration requests remains an application concern.

### Tickets Table

| Column | Type | Constraint or behaviour |
| --- | --- | --- |
| `id` | UUID | Primary key, required |
| `title` | VARCHAR(200) | Required |
| `description` | TEXT | Required |
| `status` | ticketstatus enum | Required |
| `priority` | VARCHAR(20) | Required |
| `created_by` | UUID | Required foreign key to users |
| `assigned_to` | UUID | Nullable foreign key to users |
| `created_at` | TIMESTAMP WITH TIME ZONE | Required |
| `updated_at` | TIMESTAMP WITH TIME ZONE | Required |

The application model generates ticket UUIDs, defaults status to New and priority to Medium, and manages timestamps. The reviewed migration chain does not declare corresponding server defaults. Priority is a string rather than a database enumeration.

## 7. Entity Relationships

```text
users.id (primary key)
    |
    +-- one-to-many -- tickets.created_by (required)
    |
    +-- one-to-many -- tickets.assigned_to (optional)
```

Each ticket has exactly one creator and may have one assigned user. A user can create multiple tickets and can be assigned multiple tickets.

The original migration defines `fk_tickets_created_by_users` and `fk_tickets_assigned_to_users`. The existing local database uses the historical creator constraint name `tickets_created_by_fkey`. I verified that both foreign keys reference `users.id` correctly. No additional migration was required for this naming difference. SQLAlchemy maps the creator and assignee relationships separately.

The database foreign key verifies that the assigned user exists. Technician eligibility is checked by the application assignment service, not by the foreign key. Creator identity and assignment responsibility are separate concepts.

The reviewed migrations do not specify cascading deletion or dedicated indexes on the ticket foreign keys. Deletion policy and additional indexing should be evaluated as the application grows.

## 8. Enumerations and Workflow Integrity

### User Roles

The PostgreSQL `userrole` enumeration contains `USER`, `TECHNICIAN`, `MANAGER` and `ADMIN`. The application exposes the corresponding role values. Defining a role does not automatically grant or enforce endpoint permissions.

### Ticket Statuses

The reconciled PostgreSQL `ticketstatus` enumeration contains `NEW`, `ASSIGNED`, `IN_PROGRESS`, `RESOLVED` and `CLOSED`, matching the SQLAlchemy application model.

The current application workflow supports New, Assigned, In Progress, Resolved and Closed. The dedicated status update operation enforces the following progression:

```text
New -> Assigned -> In Progress -> Resolved -> Closed
```

Earlier migrations permitted OPEN and PENDING, which were not supported by the current application workflow. I introduced a controlled migration to remove these historical enumeration values. The migration rejects unsupported existing statuses rather than silently modifying records. I validated both rejection paths and transactional rollback using isolated PostgreSQL databases.

An enumeration restricts accepted values but does not enforce transitions between them. Transition rules and authorization remain application responsibilities.

## 9. Alembic Migration History

| Revision | Parent revision | Schema change |
| --- | --- | --- |
| `52ad5a1d265c` | None | Create users and initial tickets, unique email index and creator foreign key |
| `5ddd92d36775` | `52ad5a1d265c` | Convert ticket status from VARCHAR to PostgreSQL enum |
| `a425be7097c5` | `5ddd92d36775` | Add nullable assignee UUID and foreign key |
| `ddd8a716b418` | `a425be7097c5` | Convert user role from VARCHAR to PostgreSQL enum |
| `202612250001` | `ddd8a716b418` | Reconcile PostgreSQL ticket status with the application model |

The migration history remains a single linear chain of five revisions, with `202612250001` as its current head. I retained the earlier revision identifiers and upgrade operations. During complete rollback validation, I corrected the historical user-role downgrade to use `lower(role::text)` because PostgreSQL does not accept `lower()` directly on the userrole enumeration.

The migration environment retrieves the database URL from the application engine and also supports an explicitly supplied SQLAlchemy connection. This allows isolated migration testing and caller-managed transactions without changing the original database configuration. Normal online execution retains the `NullPool` migration engine. Offline SQL configuration is preserved, but the latest ticket status reconciliation migration requires an online PostgreSQL connection for its data integrity checks.

Useful migration commands include:

```bash
alembic heads
alembic current
alembic history
alembic check
```

The commands are reference material, not instructions to execute against a live database during documentation maintenance. Applying migrations with `alembic upgrade head` requires a confirmed target database and appropriate backup precautions.

Previous validation included a fresh Docker database migration and Alembic schema checks. I subsequently validated the complete migration chain against an empty PostgreSQL database, tested downgrade and reconstruction, and rehearsed the new migration against a restored backup. The original local database was then migrated transactionally to revision `202612250001` with zero detected differences against the SQLAlchemy models. Both existing user records and the existing ticket record were preserved.

## 10. Local Docker Database Integration

I integrated PostgreSQL into the local multi-container development environment alongside FastAPI, Redis, Celery and Nginx.

| Setting | Configuration |
| --- | --- |
| Image | `postgres:17` |
| Container | `cloudops-postgres` |
| Published port | `5432:5432` |
| Environment file | `docker/postgres/.env` |
| Named volume | `postgres_data` |
| Volume destination | `/var/lib/postgresql/data` |
| Restart policy | `unless-stopped` |

Docker Compose supplies the default service network. The application declares dependencies on PostgreSQL and Redis and receives configuration through `.env.docker`.

The named volume separates database data from the container lifecycle. It is not a backup and does not protect against volume deletion or corruption.

The current Compose file does not define a dedicated PostgreSQL health check. Startup ordering therefore does not guarantee database readiness. The published database port is not explicitly restricted to localhost. These settings require review before using the development configuration in a production environment.

## 11. AWS RDS Infrastructure

I extended the database architecture to Amazon RDS using Terraform. The database subnet group references two private subnets and the database instance uses a dedicated RDS security group.

| Setting | Terraform configuration |
| --- | --- |
| Resource | `aws_db_instance.postgres` |
| Deployment condition | `var.enable_rds` |
| Engine and version | PostgreSQL 17.5 |
| Instance class | `var.db_instance_class` |
| Initial storage | `var.db_allocated_storage` |
| Maximum allocated storage | 100 GiB |
| Storage type | gp3 |
| Storage encryption | Enabled |
| Public accessibility | Disabled |
| Port | 5432 |
| Multi-AZ | Disabled |
| Backup retention | One day |
| Deletion protection | Disabled |
| Skip final snapshot | Enabled |
| Apply immediately | Enabled |

Database name, username and password are provided through Terraform variables. The resource ignores password changes in its lifecycle configuration. Credential rotation and Terraform state protection therefore require explicit operational planning.

The subnet group is defined independently of the conditional database instance. Disabling the instance does not by itself remove every related infrastructure resource.

### Historical Validation and Cost Management

Earlier project work included RDS provisioning, connectivity and configuration validation, creation of an encrypted recovery snapshot and decommissioning of the temporary database infrastructure for cost control.

The retained Terraform configuration provides a basis for future deployment. This document does not claim that the RDS instance or recovery snapshot is currently available. Current AWS resource status and snapshot retention require separate verification before recovery or deployment.

## 12. Database Security and Integrity

Implemented controls include UUID primary keys, required columns, a unique email index, foreign key constraints, database enumerations and application-level password hashing. RDS configuration additionally enables storage encryption and disables public database accessibility.

Authentication, authorization, account activation enforcement and workflow validation are application concerns rather than guarantees provided by the relational schema. Application authentication logging and access-control remediation have passed development acceptance. Database schema reconciliation and migration integrity have now passed local PostgreSQL validation. Production database and security acceptance remain separate activities.

Sensitive connection values, database passwords and Terraform state must not be published. SQL echoing and application logging should be reviewed to prevent sensitive data exposure.

## 13. Backup, Recovery and Production Readiness

Local persistent storage and RDS automated backup configuration provide different forms of data protection. Neither establishes a production disaster recovery process on its own.

Before database remediation, I created a local PostgreSQL backup archive, recorded its SHA256 checksum and verified restoration into an isolated database. I confirmed the restored migration revision and record integrity before applying the corrective migration. The backup is retained outside the repository and must be protected because it contains application data and password hashes.

Before production deployment, I plan to establish backup schedules, retention policies, restore testing, recovery time and recovery point objectives, credential rotation and database monitoring. Production RDS settings should be reviewed for deletion protection, final snapshots, maintenance windows and Multi-AZ availability.

Database performance work should be based on measured query patterns. Potential improvements include indexes for creator, assignee and status queries, connection pool tuning and query optimization.

## 14. Validation and Delivery Status

The database model and migration foundation are implemented. The local PostgreSQL integration and historical RDS infrastructure validation form part of the project development evidence.

The GitHub Actions workflow includes Python application validation, container delivery scope detection and a dedicated PostgreSQL Migration Validation job. The application tests continue to use isolated SQLite. The PostgreSQL job uses a temporary PostgreSQL 17 service container to execute the automated migration lifecycle validation script. Successful PostgreSQL validation is required before eligible container delivery to GHCR and Amazon ECR. Registry delivery does not deploy or migrate the application database. The PostgreSQL quality gate completed successfully in GitHub Actions CI/CD run 51702622468. Application, documentation and container delivery validation also passed for the same development milestone.

Local validation now covers migration upgrade and downgrade, unsupported status rejection, transaction rollback, record preservation, complete reconstruction and tested backup restoration. All 299 application and 47 documentation regression tests passed. Broader PostgreSQL application integration testing, concurrent workload validation, automated backup scheduling and production acceptance remain future activities.

## 15. Enterprise Database Roadmap

Planned entities include departments, categories, attachments, comments, notifications, audit logs, activity history, assets, knowledge base records, service requests, change requests and SLA records.

These are proposed additions, not existing database tables. Their relationships and constraints will be defined when their business requirements are implemented. AI service endpoints and background task processing do not currently establish additional relational entities.

Further infrastructure improvements include automated recovery, Multi-AZ availability, read replicas where justified, database monitoring and secure production deployment.

## 16. Related Documentation

- [System Architecture](03-System-Architecture.md)
- [Project Structure](04-Project-Structure.md)
- [API Reference](05-API-Reference.md)
- [Authentication](06-Authentication.md)
- [Ticket Lifecycle](07-Ticket-Lifecycle.md)
- [Security](09-Security.md)
- [Infrastructure](11-Infrastructure.md)
- [Deployment](12-Deployment.md)
- [Screenshots](19-Screenshots.md)
- [AWS Enterprise Architecture](20-CloudOps-ServiceDesk-AWS-Enterprise.md)

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Database implementation inventory

| Model declaration | Source |
| --- | --- |
| Ticket | app/models/ticket.py |
| User | app/models/user.py |

Database models are source declarations. Live schema consistency requires separate validation.

### Database migration inventory

| Migration file |
| --- |
| alembic/versions/202612250001_reconcile_ticket_status_enum.py |
| alembic/versions/52ad5a1d265c_create_users_table.py |
| alembic/versions/5ddd92d36775_add_ticket_status_enum.py |
| alembic/versions/a425be7097c5_add_assigned_to_to_tickets.py |
| alembic/versions/ddd8a716b418_convert_user_role_to_enum.py |

<!-- END GENERATED: documentation-sync -->

## 17. Revision History

| Version | Description |
| --- | --- |
| 1.0 | Initial database design documentation created. |
| 1.1 | Added current entity relationships, data integrity controls, Artificial Intelligence integration, future Amazon RDS architecture and expanded enterprise database roadmap. |
| 1.2 | Reconstructed database documentation using reviewed models, connection configuration, migration history, Docker Compose and Terraform RDS configuration. Distinguished implemented features, historical validation and outstanding production improvements. |
| 1.3 | Documented PostgreSQL schema reconciliation, migration revision 202612250001, backup recovery, rollback validation and the automated migration quality gate. |

## 18. Document Status

Actively maintained. Database consistency remediation has passed local and remote development acceptance. Temporary validation databases were safely removed. Production database readiness remains outstanding.
