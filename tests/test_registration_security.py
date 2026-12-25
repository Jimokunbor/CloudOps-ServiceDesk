"""Regression tests for registration and login security."""

import pytest

from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.api.auth import router
from app.core.roles import UserRole
from app.core.security import hash_password, verify_password
from app.db.base import Base
from app.db.session import get_db
from app.models.user import User
from app.services.auth_service import (
    DuplicateRegistrationError,
    create_user,
)


TEST_PASSWORD = "Synthetic-Test-Password-2026"


@pytest.fixture
def registration_client():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    Base.metadata.create_all(
        engine,
        tables=[User.__table__],
    )

    def override_get_db():
        with Session(engine) as db:
            yield db

    app = FastAPI()
    app.include_router(router)
    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            yield client, engine
    finally:
        engine.dispose()


def registration_payload(**changes):
    payload = {
        "full_name": "Test User",
        "email": "test.user@example.com",
        "password": TEST_PASSWORD,
    }

    payload.update(changes)
    return payload


def test_secure_registration(registration_client):
    client, engine = registration_client

    response = client.post(
        "/auth/register",
        json=registration_payload(
            full_name="  Test User  ",
            email="test.user@EXAMPLE.COM",
        ),
    )

    assert response.status_code == 200
    assert response.json()["email"] == "test.user@example.com"
    assert TEST_PASSWORD not in response.text
    assert "password_hash" not in response.json()

    with Session(engine) as db:
        user = db.query(User).one()

        assert user.full_name == "Test User"
        assert user.email == "test.user@example.com"
        assert user.role == UserRole.USER
        assert user.is_active is True
        assert user.password_hash != TEST_PASSWORD
        assert verify_password(TEST_PASSWORD, user.password_hash)


@pytest.mark.parametrize(
    "changes",
    [
        {"full_name": ""},
        {"full_name": "   "},
        {"full_name": "N" * 101},
        {"full_name": "Invalid" + chr(0) + "Name"},
        {"email": "invalid-email"},
        {"email": ""},
        {"email": "a" * 256 + "@example.com"},
        {"password": "short"},
        {"password": " " * 15},
        {"password": "P" * 73},
        {"password": chr(233) * 37},
        {"password": TEST_PASSWORD + chr(0)},
        {"role": "admin"},
        {"is_active": False},
        {"password_hash": "injected-hash"},
    ],
)
def test_invalid_registration(registration_client, changes):
    client, engine = registration_client

    response = client.post(
        "/auth/register",
        json=registration_payload(**changes),
    )

    assert response.status_code == 422
    assert response.json() == {
        "detail": "Invalid authentication request"
    }
    assert TEST_PASSWORD not in response.text

    with Session(engine) as db:
        assert db.query(User).count() == 0


@pytest.mark.parametrize(
    "missing_field",
    ["full_name", "email", "password"],
)
def test_missing_registration_field(
    registration_client,
    missing_field,
):
    client, engine = registration_client

    payload = registration_payload()
    payload.pop(missing_field)

    response = client.post(
        "/auth/register",
        json=payload,
    )

    assert response.status_code == 422
    assert TEST_PASSWORD not in response.text

    with Session(engine) as db:
        assert db.query(User).count() == 0


@pytest.mark.parametrize(
    "password",
    [
        "P" * 15,
        "P" * 72,
        chr(233) * 36,
    ],
)
def test_valid_password_boundaries(
    registration_client,
    password,
):
    client, engine = registration_client

    response = client.post(
        "/auth/register",
        json=registration_payload(password=password),
    )

    assert response.status_code == 200

    with Session(engine) as db:
        user = db.query(User).one()
        assert verify_password(password, user.password_hash)


def test_duplicate_registration(registration_client):
    client, engine = registration_client

    first = client.post(
        "/auth/register",
        json=registration_payload(),
    )

    second = client.post(
        "/auth/register",
        json=registration_payload(
            email="test.user@EXAMPLE.COM"
        ),
    )

    assert first.status_code == 200
    assert second.status_code == 409
    assert second.json() == {
        "detail": "Registration could not be completed"
    }

    with Session(engine) as db:
        assert db.query(User).count() == 1


def test_duplicate_transaction_recovery(registration_client):
    _, engine = registration_client

    with Session(engine) as db:
        create_user(
            db,
            "Test User",
            "first@example.com",
            TEST_PASSWORD,
        )

        with pytest.raises(DuplicateRegistrationError):
            create_user(
                db,
                "Duplicate User",
                "first@example.com",
                TEST_PASSWORD,
            )

        create_user(
            db,
            "Second User",
            "second@example.com",
            TEST_PASSWORD,
        )

        assert db.query(User).count() == 2


def test_normalized_email_login(registration_client):
    client, _ = registration_client

    assert client.post(
        "/auth/register",
        json=registration_payload(),
    ).status_code == 200

    response = client.post(
        "/auth/login",
        data={
            "username": "test.user@EXAMPLE.COM",
            "password": TEST_PASSWORD,
        },
    )

    assert response.status_code == 200
    assert response.json()["access_token"]
    assert response.json()["token_type"] == "bearer"


def test_legacy_account_login(registration_client):
    client, engine = registration_client

    with Session(engine) as db:
        db.add(
            User(
                full_name="Legacy Test User",
                email="legacy@EXAMPLE.COM",
                password_hash=hash_password("Legacy123"),
                role=UserRole.USER,
                is_active=True,
            )
        )
        db.commit()

    response = client.post(
        "/auth/login",
        data={
            "username": "legacy@EXAMPLE.COM",
            "password": "Legacy123",
        },
    )

    assert response.status_code == 200


def test_password_truncation_bypass_rejected(
    registration_client,
):
    client, _ = registration_client

    password = "P" * 72

    assert client.post(
        "/auth/register",
        json=registration_payload(password=password),
    ).status_code == 200

    response = client.post(
        "/auth/login",
        data={
            "username": "test.user@example.com",
            "password": password + "extra",
        },
    )

    assert response.status_code == 401
    assert "access_token" not in response.json()


def test_login_validation_does_not_expose_password(
    registration_client,
):
    client, _ = registration_client

    response = client.post(
        "/auth/login",
        data={"password": TEST_PASSWORD},
    )

    assert response.status_code == 422
    assert TEST_PASSWORD not in response.text
