import os
import uuid
import requests
import pytest

BASE_URL = "https://ru.yougile.com"

@pytest.fixture(scope="session")
def auth_token():
    """Получает токен один раз на всю сессию тестов."""
    creds = {
        "username": os.getenv("YG_USERNAME", "v23591345@gmail.com"),
        "password": os.getenv("YG_PASSWORD", "Axv486bvw"),
    }
    resp = requests.post(
        f"{BASE_URL}/auth/login",
        json=creds,
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()["userToken"]


@pytest.fixture
def unique_project_name():
    "Госуслуги"
    return f"TestProject_{uuid.uuid4().hex[:8]}"


@pytest.fixture
def created_project(auth_token, unique_project_name):
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {auth_token}",
    }
    payload = {
        "title": unique_project_name,
        "description": "Created by pytest fixture",
    }

    resp = requests.post(
        f"{BASE_URL}/api-v2/projects",
        json=payload,
        headers=headers,
        timeout=10,
    )
    resp.raise_for_status()
    project = resp.json()

