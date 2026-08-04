import requests
import uuid

BASE_URL = "https://ru.yougile.com"

# --- POSITIVE: POST /api-v2/projects ---
def test_post_create_project_positive(auth_token, unique_project_name):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {auth_token}",
    }
    payload = {
        "title": unique_project_name,
        "description": "Positive test POST",
    }

    resp = requests.post(
        f"{BASE_URL}/api-v2/projects",
        json=payload,
        headers=headers,
        timeout=10,
    )
    resp.raise_for_status()
    data = resp.json()

    assert data["title"] == unique_project_name
    assert "id" in data

    # Очистка: удаляем созданный проект
    requests.delete(
        f"{BASE_URL}/api-v2/projects/{data['id']}",
        headers=headers,
        timeout=10,
    )


# --- NEGATIVE: POST /api-v2/projects (пустой title) ---
def test_post_create_project_negative_empty_title(auth_token):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {auth_token}",
    }
    payload = {
        "title": "",
        "description": "Negative test POST empty title",
    }

    resp = requests.post(
        f"{BASE_URL}/api-v2/projects",
        json=payload,
        headers=headers,
        timeout=10,
    )

    # Ожидается ошибка (4xx) — не делаем raise_for_status, чтобы проверить статус
    assert resp.status_code >= 400


# --- POSITIVE: PUT /api-v2/projects/{id} ---
def test_put_update_project_positive(created_project, auth_token):
    project_id = created_project["id"]
    new_title = f"Updated_{uuid.uuid4().hex[:6]}"
    new_description = "Updated description via PUT"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {auth_token}",
    }
    payload = {
        "title": new_title,
        "description": new_description,
    }

    resp = requests.put(
        f"{BASE_URL}/api-v2/projects/{project_id}",
        json=payload,
        headers=headers,
        timeout=10,
    )
    resp.raise_for_status()
    data = resp.json()

    assert data["title"] == new_title
    assert data["description"] == new_description
    # created_project уже будет удалён в teardown фикстуры


# --- NEGATIVE: PUT /api-v2/projects/{id} (несуществующий ID) ---
def test_put_update_project_negative_nonexistent_id(auth_token):
    fake_id = "nonexistent-12345"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {auth_token}",
    }
    payload = {
        "title": "Fake update",
        "description": "Fake description",
    }

    resp = requests.put(
        f"{BASE_URL}/api-v2/projects/{fake_id}",
        json=payload,
        headers=headers,
        timeout=10,
    )

    assert resp.status_code >= 400  # ожидается ошибка, т.к. проект не найден


# --- POSITIVE: GET /api-v2/projects/{id} ---
def test_get_project_positive(created_project, auth_token):
    project_id = created_project["id"]
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {auth_token}",
    }

    resp = requests.get(
        f"{BASE_URL}/api-v2/projects/{project_id}",
        headers=headers,
        timeout=10,
    )
    resp.raise_for_status()
    data = resp.json()

    assert data["id"] == project_id
    assert data["title"] == created_project["title"]
    # created_project будет удалён в teardown фикстуры


# --- NEGATIVE: GET /api-v2/projects/{id} (несуществующий ID) ---
def test_get_project_negative_nonexistent_id(auth_token):
    fake_id = "nonexistent-67890"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {auth_token}",
    }

    resp = requests.get(
        f"{BASE_URL}/api-v2/projects/{fake_id}",
        headers=headers,
        timeout=10,
    )

    assert resp.status_code >= 400  # ожидается ошибка, т.к. проект не найден
