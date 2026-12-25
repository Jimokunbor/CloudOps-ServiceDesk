import logging

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from app.core.security import hash_password
from app.services.auth_service import authenticate_user


TEST_EMAIL = "security-test@example.com"
TEST_PASSWORD = "SyntheticTestPassword123!"


@pytest.mark.parametrize(
    "scenario",
    [
        "successful_authentication",
        "incorrect_password",
        "unknown_user",
    ],
)
def test_authentication_does_not_expose_credentials(
    scenario,
    caplog,
    capsys,
):
    password_hash = hash_password(TEST_PASSWORD)

    user = SimpleNamespace(
        email=TEST_EMAIL,
        password_hash=password_hash,
        is_active=True,
    )

    db = MagicMock()

    db.query.return_value.filter.return_value.first.return_value = (
        None if scenario == "unknown_user" else user
    )

    submitted_password = (
        "IncorrectSyntheticPassword123!"
        if scenario == "incorrect_password"
        else TEST_PASSWORD
    )

    with caplog.at_level(
        logging.INFO,
        logger="cloudops.auth",
    ):
        result = authenticate_user(
            db=db,
            email=TEST_EMAIL,
            password=submitted_password,
        )

    if scenario == "successful_authentication":
        assert result is user
        assert "Authentication successful" in caplog.text
    else:
        assert result is None
        assert "Authentication failed" in caplog.text

    captured = capsys.readouterr()

    output = (
        caplog.text
        + captured.out
        + captured.err
    )

    for sensitive_value in (
        TEST_EMAIL,
        TEST_PASSWORD,
        submitted_password,
        password_hash,
    ):
        assert sensitive_value not in output
