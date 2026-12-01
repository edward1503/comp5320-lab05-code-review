"""HTTP contract tests for task pagination."""

import pytest
from fastapi.testclient import TestClient
from httpx import Response

from tasks_api.app import app

client = TestClient(app)


def ids(response: Response) -> list[int]:
    # This helper assumes a successful JSON response.
    return [task["id"] for task in response.json()]


def test_default_page_returns_first_50():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert ids(response) == list(range(1, 51))


def test_second_page_returns_21_to_40():
    response = client.get("/tasks?page=2&size=20")
    assert response.status_code == 200
    assert ids(response) == list(range(21, 41))


def test_page_zero_rejected():
    response = client.get("/tasks?page=0")
    assert response.status_code == 422


@pytest.mark.parametrize(
    ("query", "expected_ids"),
    [
        ("page=1&size=20", list(range(1, 21))),
        ("page=3&size=50", list(range(101, 121))),
        ("page=4&size=50", []),
        ("page=100000000000000000000&size=100", []),
        ("page=120&size=1", [120]),
        ("size=100", list(range(1, 101))),
    ],
)
def test_valid_pagination_boundaries(query: str, expected_ids: list[int]):
    response = client.get(f"/tasks?{query}")
    assert response.status_code == 200
    assert ids(response) == expected_ids


@pytest.mark.parametrize(
    ("query", "parameter"),
    [
        ("page=-1", "page"),
        ("page=1.5", "page"),
        ("size=0", "size"),
        ("size=101", "size"),
    ],
)
def test_invalid_query_returns_422(query: str, parameter: str):
    response = client.get(f"/tasks?{query}")
    assert response.status_code == 422
    assert any(
        error["loc"] == ["query", parameter] for error in response.json()["detail"]
    )
