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
    -> Signed JWT access token
    -> Client

Protected request with bearer token
    -> OAuth2 bearer token extraction
    -> JWT signature and claim validation
    -> Current user lookup
    -> Role or resource checks where implemented
    -> Endpoint operation and response
```

Token authentication is stateless with respect to server-side login sessions, but protected requests still depend on a database lookup. Authentication alone does not establish permission to access every resource.

## 5. User registration

`POST /auth/register` accepts a JSON request containing `full_name`, `email` and `password`, all defined as strings in `UserCreate`.

Example development request using fictional credentials:

```json
{
  "full_name": "Test User",
  "email": "test@example.com",
  "password": "example-password-not-for-real-use"
}
```

The authentication service hashes the password, creates the user, commits the database transaction and refreshes the stored record. The user model generates a UUID and defaults to the `user` role and an active account.

The endpoint returns HTTP 200 with the new user ID and email. It does not return the password hash or issue an access token.

The database enforces a unique email address. The inspected registration service does not explicitly handle duplicate email conflicts. Email format validation and password strength requirements are not defined by the current request schema.

## 6. Password security

I implemented password hashing and verification using Passlib with bcrypt. Registration calls `hash_password`, while login calls `verify_password` against the stored hash.

The password hash is stored in the `password_hash` column of the users table. The current authentication responses do not expose this column.

An outstanding security issue exists in the login service: debugging statements print supplied passwords and stored password hashes. Although the database stores hashes, the current logging behaviour prevents me from claiming that plaintext credentials are never retained elsewhere.

Removing sensitive debugging output is a priority before further credential-based testing or deployment. Existing logs should be reviewed securely, and any credentials exposed through those logs should be rotated as appropriate.

## 7. Login and access token generation

`POST /auth/login` uses FastAPI's `OAuth2PasswordRequestForm`. The client submits form-encoded data, not a JSON body. The `username` field contains the user's email address.

| Form field | Purpose |
| --- | --- |
| `username` | Registered email address. |
| `password` | Password supplied by the user. |

The service retrieves the user by email and verifies the supplied password. Invalid credentials produce HTTP 401 with the message `Invalid email or password`.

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

The `get_current_user` dependency obtains the validated subject and retrieves the corresponding user through SQLAlchemy. If the user does not exist, it returns HTTP 401 with `User not found`.

`GET /auth/me` returns the authenticated user's ID, full name, email, role and active status. It does not return password credentials.

The user model includes `is_active`, but neither the inspected login service nor the current user dependency rejects inactive accounts. Account deactivation enforcement remains outstanding.

## 10. Role-based access control

I defined four roles through the `UserRole` enumeration.

| Role | Stored value | Current implementation |
| --- | --- | --- |
| User | `user` | Default registration role; authenticated API access. |
| Technician | `technician` | Eligible recipient of ticket assignments. |
| Manager | `manager` | Defined role; dedicated manager permissions are not established by the inspected endpoints. |
| Administrator | `admin` | Explicit administrator endpoint access and administrator exception in ticket status authorization. |

The reusable `require_roles` dependency compares the current user's role with the permitted roles and returns HTTP 403 when the role is not permitted.

`GET /auth/admin` explicitly requires `admin`. It returns a welcome message and the authenticated administrator's email.

The existence of a role enumeration does not mean every endpoint enforces a complete role permission policy.

## 11. Endpoint access and resource authorization

| Method and path | Current access requirement |
| --- | --- |
| `GET /` | Public. |
| `POST /auth/register` | Public. |
| `POST /auth/login` | Public. |
| `GET /auth/me` | Authenticated user. |
| `GET /auth/admin` | Administrator. |
| `POST /tickets/` | Authenticated user; creator derived from identity. |
| `GET /tickets/` | Authenticated user; no ownership filter. |
| `GET /tickets/my` | Authenticated user; assigned tickets only. |
| `GET /tickets/my/dashboard` | Authenticated user; assigned-ticket summary. |
| `GET /tickets/{ticket_id}` | Authenticated user; no ownership check. |
| `PUT /tickets/{ticket_id}` | Authenticated user; no explicit role or ownership check. |
| `DELETE /tickets/{ticket_id}` | Authenticated user; no explicit role or ownership check. |
| `POST /tickets/{ticket_id}/assign` | Authenticated user; target must be a technician, but caller role is not restricted. |
| `PATCH /tickets/{ticket_id}/status` | Administrator or assigned user; status transition rules apply. |
| `POST /ai/classify` | No explicit authentication dependency. |
| `POST /ai/summarize` | No explicit authentication dependency. |
| `POST /ai/priority` | No explicit authentication dependency. |
| `GET /health/` | Public. |

The ticket router applies authentication to all nine ticket endpoints. However, the general update operation can modify ticket status without the transition checks enforced by the dedicated status endpoint.

These access requirements describe the inspected application code, not an externally enforced gateway policy. A complete role and resource authorization policy remains a production readiness requirement.

## 12. Automated authentication validation

I added nine automated JWT tests in `tests/test_authentication.py` to verify the token security foundation.

- Successful token generation.
- Successful token payload validation.
- Expired token rejection.
- Malformed token rejection.
- Invalid signature rejection.
- Missing expiration claim rejection.
- Missing subject claim rejection.
- Empty subject rejection.
- Unauthorized signing algorithm rejection.

The tests exercise token generation and validation functions directly. They do not constitute comprehensive HTTP endpoint, database, account lifecycle or resource authorization testing.

The GitHub Actions workflow runs the authentication tests together with three health tests as part of application validation. The delivery workflow also performs container security scanning before registry delivery. Image scanning does not replace application authorization testing or source code security review.

The previously verified delivery workflow succeeded, but no new tests were executed as part of this documentation reconstruction.

## 13. Security remediation priorities

The following improvements were identified during the source code review and remain outstanding.

1. Remove plaintext password and password hash logging and assess existing log exposure.
2. Enforce inactive-account restrictions during login and protected requests.
3. Establish endpoint-specific role and resource ownership checks.
4. Apply ticket status transition rules consistently across update operations.
5. Protect AI endpoints according to the intended access policy before enabling live providers.
6. Add registration validation, duplicate email handling and password policy enforcement.
7. Expand automated tests to cover login, registration, account status and authorization boundaries.

These findings are implementation limitations, not evidence of a confirmed security incident. No source code changes were made during this documentation audit.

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

## 17. Document status

Actively maintained. Updated to reflect the verified application implementation and AWS CI/CD delivery milestone. Authentication security remediation and expanded regression testing remain outstanding before production deployment.
