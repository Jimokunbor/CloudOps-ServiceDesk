"""HTTP integration tests for ticket authorization."""

from datetime import timedelta

import pytest

from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_db
from app.api.ticket import router
from app.core.security import create_access_token
from app.models.ticket import Ticket


@pytest.fixture
def ticket_http_client(ticket_database):
    db, users, tickets = ticket_database

    engine = db.get_bind()

    user_details = {
        name: {
            "id": str(user.id),
            "email": user.email,
        }
        for name, user in users.items()
    }

    ticket_ids = {
        name: str(ticket.id)
        for name, ticket in tickets.items()
    }

    db.commit()

    def override_get_db():
        with Session(engine) as session:
            yield session

    app = FastAPI()
    app.include_router(router)
    app.dependency_overrides[get_current_db] = override_get_db

    with TestClient(app) as client:
        yield client, db, users, user_details, ticket_ids


def authorization(email):
    token = create_access_token(
        data={"sub": email},
        expires_delta=timedelta(minutes=30),
    )

    return {"Authorization": f"Bearer {token}"}


def ticket_payload():
    return {
        "title": "HTTP Test Ticket",
        "description": "Synthetic integration test",
        "priority": "Medium",
    }


ENDPOINTS = [
    ("GET", "/tickets/"),
    ("GET", "/tickets/my"),
    ("GET", "/tickets/my/dashboard"),
    ("GET", "/tickets/{id}"),
    ("POST", "/tickets/"),
    ("PUT", "/tickets/{id}"),
    ("POST", "/tickets/{id}/assign"),
    ("PATCH", "/tickets/{id}/status"),
    ("DELETE", "/tickets/{id}"),
]


@pytest.mark.parametrize("method,route", ENDPOINTS)
@pytest.mark.parametrize(
    "identity",
    ["anonymous", "invalid_token", "missing", "disabled"],
)
def test_ticket_authentication_required(
    ticket_http_client,
    method,
    route,
    identity,
):
    client, db, users, details, ids = ticket_http_client

    headers = {}

    if identity == "invalid_token":
        headers = {"Authorization": "Bearer invalid-token"}

    elif identity == "missing":
        headers = authorization("missing@example.com")

    elif identity == "disabled":
        users["admin"].is_active = False
        db.commit()

        headers = authorization(details["admin"]["email"])

    url = route.format(id=ids["user_own"])
    payload = None

    if route.endswith("/assign"):
        payload = {
            "technician_id": details["technician"]["id"]
        }

    elif route.endswith("/status"):
        payload = {"status": "In Progress"}

    elif method in {"POST", "PUT"}:
        payload = ticket_payload()

    response = client.request(
        method,
        url,
        headers=headers,
        json=payload,
    )

    assert response.status_code == 401


@pytest.mark.parametrize(
    "role,expected",
    [
        ("user", {"user_own"}),
        (
            "technician",
            {
                "user_own",
                "technician_own",
                "technician_assigned",
            },
        ),
        (
            "manager",
            {
                "user_own",
                "other_own",
                "technician_own",
                "technician_assigned",
                "manager_own",
                "admin_own",
            },
        ),
        (
            "admin",
            {
                "user_own",
                "other_own",
                "technician_own",
                "technician_assigned",
                "manager_own",
                "admin_own",
            },
        ),
    ],
)
def test_http_ticket_visibility(
    ticket_http_client,
    role,
    expected,
):
    client, _, _, details, ids = ticket_http_client

    response = client.get(
        "/tickets/",
        headers=authorization(details[role]["email"]),
    )

    assert response.status_code == 200

    assert {
        ticket["id"] for ticket in response.json()
    } == {ids[name] for name in expected}

    assert "password_hash" not in response.text


@pytest.mark.parametrize(
    "role,expected",
    [
        ("user", {"user_own"}),
        (
            "technician",
            {
                "user_own",
                "technician_own",
                "technician_assigned",
            },
        ),
        ("manager", {"manager_own"}),
        ("admin", {"admin_own"}),
    ],
)
def test_http_personal_ticket_visibility(
    ticket_http_client,
    role,
    expected,
):
    client, _, _, details, ids = ticket_http_client

    response = client.get(
        "/tickets/my",
        headers=authorization(details[role]["email"]),
    )

    assert response.status_code == 200

    assert {
        ticket["id"] for ticket in response.json()
    } == {ids[name] for name in expected}


@pytest.mark.parametrize(
    "role,ticket,expected",
    [
        ("user", "user_own", 200),
        ("user", "other_own", 404),
        ("technician", "user_own", 200),
        ("technician", "other_own", 404),
        ("manager", "other_own", 200),
        ("admin", "other_own", 200),
    ],
)
def test_http_individual_ticket_access(
    ticket_http_client,
    role,
    ticket,
    expected,
):
    client, _, _, details, ids = ticket_http_client

    response = client.get(
        f"/tickets/{ids[ticket]}",
        headers=authorization(details[role]["email"]),
    )

    assert response.status_code == expected


@pytest.mark.parametrize(
    "role",
    ["user", "technician", "manager", "admin"],
)
def test_http_ticket_creation(ticket_http_client, role):
    client, _, _, details, _ = ticket_http_client

    response = client.post(
        "/tickets/",
        headers=authorization(details[role]["email"]),
        json=ticket_payload(),
    )

    assert response.status_code == 200
    assert response.json()["created_by"] == details[role]["id"]


@pytest.mark.parametrize(
    "role,ticket,expected",
    [
        ("user", "user_own", 403),
        ("user", "other_own", 404),
        ("other", "other_own", 200),
        ("technician", "user_own", 200),
        ("technician", "other_own", 404),
        ("manager", "other_own", 200),
        ("admin", "other_own", 200),
    ],
)
def test_http_ticket_edit(
    ticket_http_client,
    role,
    ticket,
    expected,
):
    client, _, _, details, ids = ticket_http_client

    response = client.put(
        f"/tickets/{ids[ticket]}",
        headers=authorization(details[role]["email"]),
        json=ticket_payload(),
    )

    assert response.status_code == expected


@pytest.mark.parametrize(
    "role,expected",
    [
        ("user", 403),
        ("technician", 403),
        ("manager", 200),
        ("admin", 200),
    ],
)
def test_http_ticket_assignment(
    ticket_http_client,
    role,
    expected,
):
    client, _, _, details, ids = ticket_http_client

    response = client.post(
        f"/tickets/{ids['other_own']}/assign",
        headers=authorization(details[role]["email"]),
        json={"technician_id": details["technician"]["id"]},
    )

    assert response.status_code == expected


@pytest.mark.parametrize(
    "role,expected",
    [
        ("user", 403),
        ("technician", 200),
        ("manager", 200),
        ("admin", 200),
    ],
)
def test_http_ticket_status(
    ticket_http_client,
    role,
    expected,
):
    client, _, _, details, ids = ticket_http_client

    response = client.patch(
        f"/tickets/{ids['user_own']}/status",
        headers=authorization(details[role]["email"]),
        json={"status": "In Progress"},
    )

    assert response.status_code == expected


@pytest.mark.parametrize(
    "role,expected",
    [
        ("user", 403),
        ("technician", 403),
        ("manager", 403),
        ("admin", 200),
    ],
)
def test_http_ticket_deletion(
    ticket_http_client,
    role,
    expected,
):
    client, db, _, details, ids = ticket_http_client

    response = client.delete(
        f"/tickets/{ids['user_own']}",
        headers=authorization(details[role]["email"]),
    )

    assert response.status_code == expected

    db.expire_all()

    remaining = db.query(Ticket).count()

    assert remaining == (5 if role == "admin" else 6)


def test_http_status_bypass_rejected(ticket_http_client):
    client, _, _, details, ids = ticket_http_client

    payload = ticket_payload()
    payload["status"] = "Closed"

    response = client.put(
        f"/tickets/{ids['other_own']}",
        headers=authorization(details["admin"]["email"]),
        json=payload,
    )

    assert response.status_code == 422


@pytest.mark.parametrize("method", ["POST", "PUT"])
@pytest.mark.parametrize(
    "changes",
    [
        {"title": ""},
        {"title": "   "},
        {"title": "T" * 201},
        {"title": "Invalid" + chr(0) + "Title"},
        {"description": ""},
        {"description": "   "},
        {"description": "D" * 10001},
        {"description": "Invalid" + chr(0) + "Description"},
        {"priority": "Unknown"},
        {"priority": ""},
        {"created_by": "unauthorized-owner"},
        {"assigned_to": "unauthorized-assignee"},
        {"status": "Closed"},
    ],
)
def test_http_invalid_ticket_input(
    ticket_http_client,
    method,
    changes,
):
    client, db, _, details, ids = ticket_http_client

    payload = ticket_payload()
    payload.update(changes)

    url = (
        "/tickets/"
        if method == "POST"
        else f"/tickets/{ids['other_own']}"
    )

    response = client.request(
        method,
        url,
        headers=authorization(details["admin"]["email"]),
        json=payload,
    )

    assert response.status_code == 422

    db.expire_all()

    assert db.query(Ticket).count() == 6

    assert {
        ticket.title for ticket in db.query(Ticket).all()
    } == set(ids)


@pytest.mark.parametrize(
    "submitted,expected",
    [
        ("low", "Low"),
        (" MEDIUM ", "Medium"),
        ("HIGH", "High"),
        ("critical", "Critical"),
    ],
)
def test_http_priority_normalization(
    ticket_http_client,
    submitted,
    expected,
):
    client, _, _, details, _ = ticket_http_client

    payload = ticket_payload()
    payload["priority"] = submitted

    response = client.post(
        "/tickets/",
        headers=authorization(details["user"]["email"]),
        json=payload,
    )

    assert response.status_code == 200
    assert response.json()["priority"] == expected


def test_http_default_priority(ticket_http_client):
    client, _, _, details, _ = ticket_http_client

    payload = ticket_payload()
    payload.pop("priority")

    response = client.post(
        "/tickets/",
        headers=authorization(details["user"]["email"]),
        json=payload,
    )

    assert response.status_code == 200
    assert response.json()["priority"] == "Medium"


def test_http_valid_ticket_boundaries(ticket_http_client):
    client, _, _, details, _ = ticket_http_client

    payload = {
        "title": "T" * 200,
        "description": "D" * 10000,
        "priority": "High",
    }

    response = client.post(
        "/tickets/",
        headers=authorization(details["user"]["email"]),
        json=payload,
    )

    assert response.status_code == 200
    assert response.json()["title"] == payload["title"]
    assert response.json()["description"] == payload["description"]


@pytest.mark.parametrize(
    "operation,changes",
    [
        ("assign", {"technician_id": "invalid-uuid"}),
        ("assign", {"status": "Closed"}),
        ("assign", {"created_by": "unauthorized-owner"}),
        ("status", {"status": "Unknown"}),
        ("status", {"assigned_to": "unauthorized-assignee"}),
        ("status", {"priority": "Critical"}),
    ],
)
def test_http_invalid_ticket_operation(
    ticket_http_client,
    operation,
    changes,
):
    client, db, _, details, ids = ticket_http_client

    if operation == "assign":
        method = "POST"
        payload = {
            "technician_id": details["technician"]["id"]
        }
    else:
        method = "PATCH"
        payload = {"status": "In Progress"}

    payload.update(changes)

    response = client.request(
        method,
        f"/tickets/{ids['user_own']}/{operation}",
        headers=authorization(details["admin"]["email"]),
        json=payload,
    )

    assert response.status_code == 422

    db.expire_all()

    ticket = (
        db.query(Ticket)
        .filter(Ticket.title == "user_own")
        .one()
    )

    assert ticket.status.value == "Assigned"
    assert str(ticket.assigned_to) == details["technician"]["id"]


def test_http_ticket_response_contract(ticket_http_client):
    client, _, _, details, ids = ticket_http_client

    headers = authorization(details["admin"]["email"])

    expected_fields = {
        "id",
        "title",
        "description",
        "status",
        "priority",
        "created_by",
        "assigned_to",
        "created_at",
        "updated_at",
    }

    response = client.get(
        f"/tickets/{ids['user_own']}",
        headers=headers,
    )

    assert response.status_code == 200
    assert set(response.json()) == expected_fields

    response = client.get(
        "/tickets/",
        headers=headers,
    )

    assert response.status_code == 200

    for ticket in response.json():
        assert set(ticket) == expected_fields


@pytest.mark.parametrize(
    "role,expected",
    [
        ("user", (1, 0, 0, 0)),
        ("technician", (1, 1, 0, 0)),
        ("manager", (0, 0, 1, 0)),
        ("admin", (0, 0, 0, 1)),
    ],
)
def test_http_dashboard_authorization(
    ticket_http_client,
    role,
    expected,
):
    client, _, _, details, _ = ticket_http_client

    response = client.get(
        "/tickets/my/dashboard",
        headers=authorization(details[role]["email"]),
    )

    assert response.status_code == 200

    assert response.json() == dict(
        zip(
            ["assigned", "in_progress", "resolved", "closed"],
            expected,
        )
    )
