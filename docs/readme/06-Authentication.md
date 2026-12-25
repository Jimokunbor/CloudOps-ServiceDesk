# Authentication

## 1. Introduction

I developed the authentication and authorization foundation of CloudOps ServiceDesk to establish user identity, protect API resources and support role-based access control (RBAC). The implementation separates credential verification, token generation, request authentication and permission checks into dedicated application components.

This document describes the current implementation, its automated validation and the remaining security improvements. It does not represent the authentication system as production-ready.

## 2. Authentication objectives

- Verify user identity before granting access to protected resources.
- Store password hashes rather than plaintext passwords in the database.
- Issue time-limited access tokens after successful credential verification.
- Separate authentication from authorization.
- Establish a foundation for least-privilege access and enterprise identity management.

## 3. Source code organisation

| File | Responsibility |
| --- | --- |
| `app/api/auth.py` | Registration, login, current user and administrator endpoints. |
| `app/services/auth_service.py` | User creation and credential verification. |
| `app/core/security.py` | Password hashing, password verification and JWT generation. |
| `app/core/dependencies.py` | OAuth2 bearer token extraction. |
| `app/api/dependencies.py` | Token validation and current user lookup. |
| `app/core/rbac.py` | Reusable role authorization dependency. |
| `app/core/roles.py` | User role enumeration. |
| `app/core/ticket_authorization.py` | Centralized ticket and AI authorization policy. |
| `app/schemas/auth.py` | Authentication request and token schemas. |
| `app/models/user.py` | Persistent user identity and account attributes. |
| `app/config.py` | Authentication configuration accessed by security components. |
| `tests/test_authentication.py` | Automated JWT validation tests. |

## 4. Authentication architecture

I separated the login process from subsequent authenticated requests. Login verifies credentials and issues a token. Protected requests validate that token and retrieve the associated user from the database.

```text
Login request
    -> Authentication API
    -> Authentication service
    -> User lookup through SQLAlchemy
    -> Password hash verification
    -> Active-account enforcement
    -> Signed JWT access token
    -> Client

Protected request with bearer token
    -> OAuth2 bearer token extraction
    -> JWT signature and claim validation
    -> Current active user lookup
    -> Centralized role and resource checks
    -> Endpoint operation and response
```

Token authentication is stateless with respect to server-side login sessions, but protected requests still depend on a database lookup. Authentication alone does not establish permission to access every resource.

## 5. User registration

POST /auth/register accepts a validated JSON request containing
full_name, email and password.

    {
      "full_name": "Test User",
      "email": "test@example.com",
      "password": "<test-password>"
    }

I implemented these registration controls:

- Full name validation from 1 to 100 characters.
- Email format validation and normalization.
- Minimum password length of 15 characters.
- Maximum bcrypt password length of 72 UTF-8 bytes.
- Password masking through SecretStr.
- Rejection of unexpected request fields.
- Explicit assignment of the standard user role.
- Duplicate email conflict handling and database transaction rollback.

Registration returns HTTP 200 with the new user ID and email.
Duplicate registration returns HTTP 409. Invalid request data
returns a controlled HTTP 422 response.

The password hash is not returned.

## 6. Password security

I use Passlib and bcrypt to hash passwords before storing them.

I removed credential debugging and implemented controlled
authentication event logging without submitted passwords,
password hashes or email debugging values.

Authentication request validation responses do not disclose
submitted credential values.

Login rejects passwords exceeding the supported bcrypt byte
length rather than silently truncating them. Existing passwords
are not automatically changed by the new registration policy.

The targeted local log review detected no matching sensitive
entries. Historical Docker logs were unavailable for inspection.
This does not establish comprehensive historical confidentiality.

## 7. Login and access token generation

`POST /auth/login` uses FastAPI's `OAuth2PasswordRequestForm`. The client submits form-encoded data, not a JSON body. The `username` field contains the user's email address.

| Form field | Purpose |
| --- | --- |
| `username` | Registered email address. |
| `password` | Password supplied by the user. |

The service first searches for the existing email address and then supports normalized email lookup. It verifies the password and requires an active account. Invalid credentials and inactive accounts produce HTTP 401 with the message `Invalid email or password`.

Successful login returns a response matching the `Token` schema:

```json
{
  "access_token": "example-token-not-valid",
  "token_type": "bearer"
}
```

The token contains the email address in the `sub` claim and an expiration time in the `exp` claim. The signing key, signing algorithm and token lifetime are obtained from application settings. The expiration calculation uses UTC.

The CI workflow uses HS256 and a 30-minute token lifetime for its isolated test environment. These test settings do not establish the configuration of every deployment environment.

## 8. Bearer token validation

The OAuth2 bearer dependency identifies `/auth/login` as the token endpoint. Clients send the issued token in the HTTP Authorization header:

```http
Authorization: Bearer example-token-not-valid
```

The `get_token_payload` dependency decodes the token using the configured signing key and permitted algorithm. It requires both `exp` and `sub`, and rejects a subject that is not a non-empty string.

Invalid, expired, malformed or incorrectly signed tokens are rejected with HTTP 401. The explicit token validation errors include the `WWW-Authenticate: Bearer` header.

The current OAuth2 password-form implementation supports the development API and Swagger UI. A modern external identity provider and authorization code flow with PKCE are future security considerations rather than completed integrations.

## 9. Current user dependency

The get_current_user dependency validates the JWT subject and
retrieves the matching user through SQLAlchemy.

Missing and inactive accounts return HTTP 401 with a generic
authentication error and a Bearer authentication challenge.

GET /auth/me exposes user ID, full name, email, role and active
status, but not password credentials.

## 10. Role-based access control

I centralized role and resource authorization in
app/core/ticket_authorization.py.

| Role | Ticket permissions |
| --- | --- |
| User | Create, view own tickets and edit own New tickets |
| Technician | View own or assigned tickets, edit eligible tickets and transition assigned tickets |
| Manager | View, edit, assign and transition tickets |
| Administrator | Comprehensive ticket management including deletion |

The existing require_roles dependency protects administrator-only
access. All ticket operations require active accounts.

Unknown roles are denied ticket access.

## 11. Endpoint access and resource authorization

| Method and path | Access |
| --- | --- |
| GET / | Public |
| POST /auth/register | Public |
| POST /auth/login | Public |
| GET /auth/me | Active authenticated user |
| GET /auth/admin | Active administrator |
| POST /tickets/ | Authorized active user |
| GET /tickets/ | Authorized role and resource scope |
| GET /tickets/my | Authorized personal tickets |
| GET /tickets/my/dashboard | Authorized personal dashboard |
| GET /tickets/{ticket_id} | Authorized resource scope |
| PUT /tickets/{ticket_id} | Role and ownership policy |
| DELETE /tickets/{ticket_id} | Administrator |
| POST /tickets/{ticket_id}/assign | Manager or administrator |
| PATCH /tickets/{ticket_id}/status | Assigned technician, manager or administrator |
| POST /ai/classify | Technician, manager or administrator |
| POST /ai/summarize | Technician, manager or administrator |
| POST /ai/priority | Technician, manager or administrator |
| GET /health/ | Public |

Ticket status changes cannot bypass the dedicated lifecycle
endpoint through general editing.

AI endpoints require active authenticated staff accounts.

## 12. Automated authentication validation

I locally validated nine JWT tests, three secure authentication
logging tests, eight account security tests and 28 registration
and login security tests.

The 48 dedicated authentication tests cover token validation,
credential confidentiality, active accounts, request constraints,
duplicate registration, transaction recovery, email normalization
and password truncation prevention.

The full application regression suite passed 299 tests.
The documentation automation suite passed 47 tests.

Figure 181 records this local validation.

## 13. Security remediation priorities

The current remediation scope has passed local validation.

Remaining production activities include advanced account lifecycle
management, rate limiting, compromised-password screening,
legacy email consistency, token revocation, stronger password
storage migration planning, comprehensive historical confidentiality
review and production security acceptance.

Remote CI/CD validation of the current changes completed successfully.

## 14. Enterprise security roadmap

Future authentication and identity enhancements include:

- Refresh token lifecycle and revocation strategy.
- Password reset and account recovery.
- Multi-factor authentication (MFA).
- Single sign-on (SSO) and external identity provider integration.
- Login history, session management and account lockout or rate limiting.
- Security audit logging without sensitive credential exposure.
- Application secret retrieval through AWS Secrets Manager or Systems Manager Parameter Store.
- Secure workload identity and least-privilege cloud access.

AWS Secrets Manager infrastructure and GitHub Actions OIDC delivery have been implemented in earlier infrastructure milestones. These are distinct from application-level user identity and runtime secret retrieval. GitHub OIDC authenticates the delivery workflow to AWS; it does not authenticate ServiceDesk users.

## 15. Related documentation

- [System Architecture](03-System-Architecture.md)
- [API Reference](05-API-Reference.md)
- [Ticket Lifecycle](07-Ticket-Lifecycle.md)
- [Database Design](08-Database-Design.md)
- [Security](09-Security.md)
- [DevOps](10-DevOps.md)
- [Project Status](15-Project-Status.md)
- [Implementation Evidence](19-Screenshots.md)

<!-- BEGIN GENERATED: documentation-sync -->

## Automatically maintained technical information

This section is generated from the project metadata and repository source inventory.

### Authentication inventory

| Method | Declared path | Handler | Source |
| --- | --- | --- | --- |
| POST | /auth/register | register | app/api/auth.py |
| POST | /auth/login | login | app/api/auth.py |
| GET | /auth/me | get_me | app/api/auth.py |
| GET | /auth/admin | admin_only | app/api/auth.py |

| Role enum | Declared value |
| --- | --- |
| USER | user |
| TECHNICIAN | technician |
| MANAGER | manager |
| ADMIN | admin |

Route presence does not establish complete authorization enforcement.

<!-- END GENERATED: documentation-sync -->

## 16. Revision history

| Version | Description |
| --- | --- |
| 1.0 | Initial authentication documentation created. |
| 1.1 | Added JWT authentication, OAuth2 Password Flow, Role-Based Access Control (RBAC), authentication workflow, protected endpoints and enterprise security roadmap. |
| 1.2 | Reconstructed the authentication reference against the inspected source code, documented all four roles, endpoint access, automated validation and outstanding security remediation. |

| 1.3 | Added validated registration, secure logging, active-account enforcement, centralized authorization and 48 authentication regression tests. |

## 17. Document status

Actively maintained. Authentication security remediation and expanded regression testing have passed local validation. Remote delivery has been validated. Production security acceptance remains outstanding.
