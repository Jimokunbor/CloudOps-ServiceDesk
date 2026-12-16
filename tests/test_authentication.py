from datetime import datetime, timedelta, timezone

import jwt
import pytest

from fastapi import HTTPException, status

from app.config import settings
from app.core.security import create_access_token
from app.api.dependencies import get_token_payload


TEST_EMAIL = "test@example.com"


# Verify successful JWT token generation.
def test_create_access_token():

    token = create_access_token(
        data={"sub": TEST_EMAIL}
    )

    assert isinstance(token, str)
    assert len(token.split(".")) == 3


# Verify successful JWT token validation.
def test_valid_token_payload():

    token = create_access_token(
        data={"sub": TEST_EMAIL}
    )

    payload = get_token_payload(token=token)

    assert payload["sub"] == TEST_EMAIL
    assert "exp" in payload


# Verify expired token rejection.
def test_expired_token():

    token = create_access_token(
        data={"sub": TEST_EMAIL},
        expires_delta=timedelta(minutes=-5),
    )

    with pytest.raises(HTTPException) as exc:

        get_token_payload(token=token)

    assert exc.value.status_code == status.HTTP_401_UNAUTHORIZED


# Verify malformed token rejection.
def test_malformed_token():

    with pytest.raises(HTTPException) as exc:

        get_token_payload(token="invalid-token")

    assert exc.value.status_code == status.HTTP_401_UNAUTHORIZED


# Verify incorrectly signed token rejection.
def test_invalid_token_signature():

    token = jwt.encode(
        {
            "sub": TEST_EMAIL,
            "exp": datetime.now(timezone.utc)
            + timedelta(minutes=30),
        },
        "invalid-test-signing-key-not-for-production",
        algorithm="HS256",
    )

    with pytest.raises(HTTPException) as exc:

        get_token_payload(token=token)

    assert exc.value.status_code == status.HTTP_401_UNAUTHORIZED


# Verify missing expiration claim rejection.
def test_missing_expiration_claim():

    token = jwt.encode(
        {"sub": TEST_EMAIL},
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )

    with pytest.raises(HTTPException) as exc:

        get_token_payload(token=token)

    assert exc.value.status_code == status.HTTP_401_UNAUTHORIZED


# Verify missing subject claim rejection.
def test_missing_subject_claim():

    token = jwt.encode(
        {
            "exp": datetime.now(timezone.utc)
            + timedelta(minutes=30),
        },
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )

    with pytest.raises(HTTPException) as exc:

        get_token_payload(token=token)

    assert exc.value.status_code == status.HTTP_401_UNAUTHORIZED


# Verify empty subject rejection.
def test_empty_subject_claim():

    token = create_access_token(
        data={"sub": ""}
    )

    with pytest.raises(HTTPException) as exc:

        get_token_payload(token=token)

    assert exc.value.status_code == status.HTTP_401_UNAUTHORIZED


# Verify unauthorized signing algorithm rejection.
def test_invalid_signing_algorithm():

    token = jwt.encode(
        {
            "sub": TEST_EMAIL,
            "exp": datetime.now(timezone.utc)
            + timedelta(minutes=30),
        },
        key=None,
        algorithm="none",
    )

    with pytest.raises(HTTPException) as exc:

        get_token_payload(token=token)

    assert exc.value.status_code == status.HTTP_401_UNAUTHORIZED