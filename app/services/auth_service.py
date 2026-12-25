import logging

from pydantic import EmailStr, TypeAdapter, ValidationError
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.roles import UserRole

from app.core.security import hash_password
from app.core.security import verify_password
from app.models.user import User


logger = logging.getLogger("cloudops.auth")
email_adapter = TypeAdapter(EmailStr)


class DuplicateRegistrationError(Exception):
    pass


class RegistrationError(Exception):
    pass


def create_user(
    db: Session,
    full_name: str,
    email: str,
    password: str,
) -> User:
    user = User(
        full_name=full_name,
        email=email,
        password_hash=hash_password(password),
        role=UserRole.USER,
        is_active=True,
    )

    try:
        try:
            db.add(user)
            db.commit()
        except IntegrityError:
            db.rollback()

            existing_user = (
                db.query(User)
                .filter(User.email == email)
                .first()
            )

            if existing_user is not None:
                logger.warning("Registration conflict")
                raise DuplicateRegistrationError() from None

            raise

        db.refresh(user)

    except SQLAlchemyError:
        db.rollback()
        logger.error("Registration database operation failed")
        raise RegistrationError() from None

    logger.info("Registration successful")

    return user


def authenticate_user(
    db: Session,
    email: str,
    password: str,
) -> User | None:
    try:
        password_bytes = password.encode("utf-8")
    except UnicodeEncodeError:
        logger.warning("Authentication failed: invalid credentials")
        return None

    if (
        not password_bytes
        or len(password_bytes) > 72
        or chr(0) in password
    ):
        logger.warning("Authentication failed: invalid credentials")
        return None

    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if user is None:
        try:
            normalized_email = email_adapter.validate_python(email)
        except ValidationError:
            normalized_email = None

        if normalized_email and normalized_email != email:
            user = (
                db.query(User)
                .filter(User.email == normalized_email)
                .first()
            )

    if user is None:
        logger.warning("Authentication failed: invalid credentials")
        return None

    try:
        password_valid = verify_password(
            password,
            user.password_hash,
        )
    except ValueError:
        logger.warning("Authentication failed: invalid credentials")
        return None

    if not password_valid or user.is_active is not True:
        logger.warning("Authentication failed: invalid credentials")
        return None

    logger.info("Authentication successful")

    return user
