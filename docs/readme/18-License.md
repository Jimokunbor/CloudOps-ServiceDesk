# License

## 1. Introduction

CloudOps ServiceDesk is released under the MIT License.

I selected the MIT License to support open-source development, technical learning, professional collaboration and the continued evolution of the project.

The license allows individuals and organisations to use, modify, distribute and build upon the software, subject to the conditions defined in the original license.

The complete MIT License maintained in the repository root remains the authoritative legal document.

### 1.1 Copyright Ownership

Copyright (c) 2026 James Okunbor

---

## 2. Why the MIT License?

I selected the MIT License because it provides a simple and permissive licensing model that supports the educational, technical and professional objectives of CloudOps ServiceDesk.

The MIT License:

- Encourages learning and collaboration.
- Allows developers to study and extend the project.
- Supports educational and professional use.
- Permits commercial use.
- Supports software modification and redistribution.
- Encourages open-source development.
- Provides straightforward licensing conditions.
- Is widely recognised throughout the software engineering industry.

This licensing approach supports the continued development of CloudOps ServiceDesk while preserving the original copyright notice and licensing conditions.

---

## 3. What You May Do

Under the MIT License, individuals and organisations may:

- Use the software for personal purposes.
- Use the software for educational purposes.
- Use the software for commercial purposes.
- Study the source code.
- Copy the software.
- Modify the source code.
- Merge the software with other projects.
- Publish and distribute copies.
- Create derivative works.
- Incorporate portions of the software into other applications.
- Sublicense the software.
- Sell copies of the software.

These permissions remain subject to the conditions established in the MIT License.

---

## 4. Conditions

The MIT License requires the original copyright notice and permission notice to be included in all copies or substantial portions of the software.

When redistributing CloudOps ServiceDesk or substantial portions of its source code:

- Retain the original copyright notice.
- Retain the MIT License permission notice.
- Preserve the original license text, including its warranty and liability provisions.

The project's MIT License does not replace or override the licensing requirements of third-party software incorporated into or used alongside the project.

---

## 5. Limitations

The software is provided **"AS IS"**, without warranty of any kind, express or implied.

The original MIT License includes limitations concerning:

- Merchantability.
- Fitness for a particular purpose.
- Non-infringement.
- Claims, damages and other liability arising from the software or its use.

The complete warranty disclaimer and limitation of liability are defined in the root LICENSE file.

CloudOps ServiceDesk remains under active development.

Although I have implemented and validated several application, infrastructure and DevOps components, final production deployment and operational acceptance remain outstanding.

Before deploying the software in an operational environment, users should independently evaluate its:

- Functional requirements.
- Security configuration.
- Data protection requirements.
- Infrastructure configuration.
- Dependency security.
- Backup and recovery arrangements.
- Operational reliability.
- Regulatory compliance requirements.

These recommendations support responsible software deployment and do not introduce additional conditions to the MIT License.

---

## 6. Contributions

I welcome constructive contributions that support the continued development and improvement of CloudOps ServiceDesk.

Contributors are encouraged to:

- Report software issues.
- Suggest architectural improvements.
- Submit pull requests.
- Improve technical documentation.
- Enhance automated testing.
- Improve application security.
- Strengthen infrastructure configuration.
- Improve DevOps automation.
- Propose relevant enterprise features.

### 6.1 Development Standards

Contributions should follow the established project development practices.

These include:

- Meaningful source code changes.
- Consistent coding standards.
- Modular application architecture.
- Appropriate automated testing.
- Secure configuration management.
- Clear technical documentation.
- Descriptive Git commit messages.
- Alignment with the approved project roadmap.

### 6.2 Security and Confidentiality

Contributions must not expose sensitive information, including:

- Database credentials.
- Authentication tokens.
- JWT signing secrets.
- AWS credentials.
- Private keys.
- Sensitive environment configuration.
- Terraform state containing confidential information.

Security-related contributions should be handled responsibly to avoid unnecessary exposure of sensitive implementation details.

---

## 7. Third-Party Software and Services

CloudOps ServiceDesk uses third-party software, development tools, container images, infrastructure technologies and hosted services.

I maintain awareness of their respective licensing and service requirements as the project evolves.

The MIT License applies to the project's original software and associated documentation. Third-party components remain subject to their respective licenses and applicable terms.

### 7.1 Application Development

The current application technology stack includes:

- Python.
- FastAPI.
- SQLAlchemy.
- PostgreSQL.
- Alembic.
- Psycopg.
- Uvicorn.
- Pydantic.
- PyJWT.
- Passlib.
- bcrypt.
- python-dotenv.
- python-multipart.

### 7.2 Containerization and Backend Services

The current containerized application environment includes:

- Docker.
- Docker Compose.
- Python Debian Slim container images.
- PostgreSQL container images.
- Redis.
- Celery.
- Nginx.

### 7.3 Infrastructure and Configuration Management

The infrastructure and configuration management implementation includes:

- Terraform.
- Terraform AWS provider.
- Terraform Random provider.
- AWS CLI.
- Ansible.
- Ubuntu.
- Apache HTTP Server.

### 7.4 DevOps and Automated Testing

The current development and delivery workflow includes:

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

### 7.5 Cloud Infrastructure and Hosted Services

CloudOps ServiceDesk has used Amazon Web Services and hosted development platforms during previous infrastructure and DevOps milestones.

These services are governed by their applicable service agreements, usage conditions and pricing arrangements.

The project's MIT License does not grant unrestricted access to third-party hosted services or remove associated service charges.

### 7.6 Artificial Intelligence Provider Foundations

The application contains provider abstractions for:

- OpenAI.
- Azure OpenAI.
- Ollama.
- Amazon Bedrock.

The current provider implementations remain foundations with placeholder responses.

External AI inference has not yet been implemented.

Future provider integration will require review of the applicable software licenses, service terms, data handling requirements and usage costs.

### 7.7 Third-Party Licensing Compliance

Third-party licensing requirements must be reviewed against the specific software versions, dependencies, container images and distribution methods used by the project.

This includes direct and transitive application dependencies.

The technology lists in this document provide an implementation overview rather than a complete third-party license inventory.

A comprehensive dependency licensing review remains an outstanding production readiness activity.

---

## 8. License Location

The complete legal text of the MIT License is maintained in the repository root.

```text
CloudOps-ServiceDesk/
└── LICENSE
```

The original license is available here:

[MIT License](../../LICENSE)

The root LICENSE file remains the authoritative source for the project's licensing permissions, conditions, warranty disclaimer and limitation of liability.

This documentation provides an explanation of the project's licensing approach and does not replace the original legal text.

---

## 9. Related Documentation

- [Project Overview](01-Project-Overview.md)
- [Project Structure](04-Project-Structure.md)
- [Security](09-Security.md)
- [DevOps](10-DevOps.md)
- [Infrastructure](11-Infrastructure.md)
- [Enterprise Technologies](13-Enterprise-Technologies.md)
- [AI Integration](14-AI-Integration.md)
- [Project Status](15-Project-Status.md)
- [Project Roadmap](16-Roadmap.md)
- [Getting Started](17-Getting-Started.md)
- [Screenshots](19-Screenshots.md)
- [AWS Enterprise Documentation](20-CloudOps-ServiceDesk-AWS-Enterprise.md)

---

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Project licensing information

Registered project license: **MIT**.

The original repository LICENSE file remains the authoritative legal document.

<!-- END GENERATED: documentation-sync -->

## 10. Revision History

| Version | Description |
| --- | --- |
| 1.0 | Initial license documentation created. |
| 1.1 | Updated third-party software list and related documentation references to reflect the current CloudOps ServiceDesk implementation. |
| 1.2 | Reconciled the license documentation with the original MIT License, confirmed copyright ownership, clarified licensing permissions and conditions, updated third-party technology references, distinguished software licensing from hosted service agreements and corrected related documentation links. |

---

## 11. Document Status

Actively Maintained.

Project License: MIT License.

Copyright (c) 2026 James Okunbor.

Current engineering phase: Phase 7 - DevOps & Platform Engineering.

Parallel documentation activity: Phase 11 - Repository & Documentation.

Third-party licensing requirements will continue to be reviewed as the project progresses towards production readiness.