from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from fastapi import HTTPException, status

from app.api.auth import login
from app.api.dependencies import (
    get_current_user,
    get_token_payload,
)
from app.core.security import (
    create_access_token,
    hash_password,
)


TEST_EMAIL = "account-security@example.com"
TEST_PASSWORD = "SyntheticAccountPassword123!"


@pytest.fixture(scope="module")
def password_hash():
    return hash_password(TEST_PASSWORD)


def create_test_session(account_state, password_hash):
    user = None

    if account_state != "missing":
        user = SimpleNamespace(
            email=TEST_EMAIL,
            password_hash=password_hash,
            is_active=account_state,
        )

    db = MagicMock()

    db.query.return_value.filter.return_value.first.return_value = (
        user
    )

    return db, user


@pytest.mark.parametrize(
    "account_state",
    [True, False, None, "missing"],
    ids=["active", "disabled", "undefined", "missing"],
)
def test_account_state_login(
    account_state,
    password_hash,
):
    db, user = create_test_session(
        account_state,
        password_hash,
    )

    form_data = SimpleNamespace(
        username=TEST_EMAIL,
        password=TEST_PASSWORD,
    )

    if account_state is True:
        response = login(
            form_data=form_data,
            db=db,
        )

        assert response["token_type"] == "bearer"

        payload = get_token_payload(
            token=response["access_token"],
        )

        assert payload["sub"] == TEST_EMAIL

    else:
        with pytest.raises(HTTPException) as exc:
            login(
                form_data=form_data,
                db=db,
            )

        assert exc.value.status_code == (
            status.HTTP_401_UNAUTHORIZED
        )

        assert exc.value.detail == (
            "Invalid email or password"
        )


@pytest.mark.parametrize(
    "account_state",
    [True, False, None, "missing"],
    ids=["active", "disabled", "undefined", "missing"],
)
def test_account_state_protected_access(
    account_state,
    password_hash,
):
    db, user = create_test_session(
        account_state,
        password_hash,
    )

    token = create_access_token(
        data={"sub": TEST_EMAIL},
    )

    payload = get_token_payload(token=token)

    if account_state is True:
        current_user = get_current_user(
            db=db,
            payload=payload,
        )

        assert current_user is user

    else:
        with pytest.raises(HTTPException) as exc:
            get_current_user(
                db=db,
                payload=payload,
            )

        assert exc.value.status_code == (
            status.HTTP_401_UNAUTHORIZED
        )

        assert exc.value.detail == (
            "Invalid authentication credentials"
        )

        assert exc.value.headers == {
            "WWW-Authenticate": "Bearer"
        }
