from importlib import import_module
from types import SimpleNamespace
from unittest.mock import MagicMock
from uuid import uuid4

import pytest

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.api.dependencies import get_current_db
from app.core.roles import UserRole
from app.core.security import create_access_token


ai_module = import_module("app.api.ai")

AI_ENDPOINTS = [
    "/ai/classify",
    "/ai/summarize",
    "/ai/priority",
]

TEST_EMAIL = "ai-security@example.com"

VALID_PAYLOAD = {
    "title": "Synthetic network issue",
    "description": "Synthetic support request",
}


@pytest.fixture
def ai_client(monkeypatch):
    provider = MagicMock()

    provider.generate.return_value = {
        "provider": "test-provider",
        "model": "test-model",
        "response": "Synthetic AI response",
        "success": True,
    }

    monkeypatch.setattr(
        ai_module,
        "ai_service",
        provider,
    )

    db = MagicMock()

    db.query.return_value.filter.return_value.first.return_value = (
        SimpleNamespace(
            id=uuid4(),
            email=TEST_EMAIL,
            role=UserRole.TECHNICIAN,
            is_active=True,
        )
    )

    app = FastAPI()

    app.include_router(ai_module.router)

    app.dependency_overrides[get_current_db] = lambda: db

    with TestClient(app) as client:
        yield client, provider, db


def auth_headers():
    token = create_access_token(
        data={"sub": TEST_EMAIL},
    )

    return {"Authorization": f"Bearer {token}"}


@pytest.mark.parametrize("endpoint", AI_ENDPOINTS)
@pytest.mark.parametrize(
    "scenario,expected",
    [
        ("anonymous", 401),
        ("invalid_token", 401),
        ("missing_account", 401),
        ("disabled_account", 401),
        ("user", 403),
        ("unknown_role", 403),
        ("technician", 200),
        ("manager", 200),
        ("admin", 200),
    ],
)
def test_ai_endpoint_permissions(
    ai_client,
    endpoint,
    scenario,
    expected,
):
    client, provider, db = ai_client

    headers = auth_headers()
    query = db.query.return_value.filter.return_value

    if scenario == "anonymous":
        headers = {}

    elif scenario == "invalid_token":
        headers = {
            "Authorization": "Bearer invalid-test-token"
        }

    elif scenario == "missing_account":
        query.first.return_value = None

    else:
        query.first.return_value = SimpleNamespace(
            id=uuid4(),
            email=TEST_EMAIL,
            role=(
                "unknown"
                if scenario == "unknown_role"
                else UserRole.TECHNICIAN
                if scenario == "disabled_account"
                else UserRole(scenario)
            ),
            is_active=scenario != "disabled_account",
        )

    response = client.post(
        endpoint,
        json=VALID_PAYLOAD,
        headers=headers,
    )

    assert response.status_code == expected

    if expected == 200:
        provider.generate.assert_called_once()
        assert response.json()["success"] is True

    else:
        provider.generate.assert_not_called()


@pytest.mark.parametrize("endpoint", AI_ENDPOINTS)
@pytest.mark.parametrize(
    "payload",
    [
        {"description": "Missing title"},
        {"title": "Missing description"},
        {"title": "   ", "description": "Example"},
        {"title": "Example", "description": "   "},
        {"title": "x" * 201, "description": "Example"},
        {"title": "Example", "description": "x" * 10001},
        {
            "title": "Example",
            "description": "Example",
            "unexpected": True,
        },
    ],
)
def test_invalid_ai_requests(
    ai_client,
    endpoint,
    payload,
):
    client, provider, db = ai_client

    response = client.post(
        endpoint,
        json=payload,
        headers=auth_headers(),
    )

    assert response.status_code == 422

    provider.generate.assert_not_called()


@pytest.mark.parametrize("endpoint", AI_ENDPOINTS)
def test_ai_query_only_input_is_rejected(ai_client, endpoint):
    client, provider, db = ai_client

    response = client.post(
        endpoint,
        params=VALID_PAYLOAD,
        headers=auth_headers(),
    )

    assert response.status_code == 422

    provider.generate.assert_not_called()


@pytest.mark.parametrize("endpoint", AI_ENDPOINTS)
def test_ai_request_whitespace_normalization(
    ai_client,
    endpoint,
):
    client, provider, db = ai_client

    response = client.post(
        endpoint,
        json={
            "title": "   Network failure   ",
            "description": "   Synthetic issue   ",
        },
        headers=auth_headers(),
    )

    assert response.status_code == 200

    provider.generate.assert_called_once()

    prompt = provider.generate.call_args.args[0]

    assert "Network failure" in prompt
    assert "Synthetic issue" in prompt

    assert "   Network failure   " not in prompt
    assert "   Synthetic issue   " not in prompt
