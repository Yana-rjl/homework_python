import uuid
import pytest
from subject_table import SubjectTable
from sqlalchemy import text

CONNECTION_STRING = "postgresql://postgres:asdzxc000@localhost:5432/postgres"

@pytest.fixture
def subject_table():
    return SubjectTable(CONNECTION_STRING)

def test_create_subject(subject_table):
    title = f"Предмет_create_{uuid.uuid4().hex[:6]}"
    subject_id = subject_table.add_subject(title)

    assert subject_id is not None

    subject = subject_table.get_subject_by_id(subject_id)
    assert subject is not None
    assert subject["subject_title"] == title

    # Очистка после теста
    try:
        subject_table.delete_subject(subject_id)
    except Exception:
        raise

# Изменение предмета
def test_update_subject(subject_table):
    # 1. Создаём предмет
    initial_title = f"Предмет_update_initial_{uuid.uuid4().hex[:6]}"
    subject_id = subject_table.add_subject(initial_title)
    assert subject_id is not None

    # Проверяем, что он создан
    subject = subject_table.get_subject_by_id(subject_id)
    assert subject is not None
    assert subject["subject_title"] == initial_title

    # 2. Обновляем предмет
    new_title = f"Предмет_update_new_{uuid.uuid4().hex[:6]}"
    subject_table.update_subject(subject_id, new_title)

    # 3. Проверяем изменение
    updated = subject_table.get_subject_by_id(subject_id)
    assert updated is not None
    assert updated["subject_title"] == new_title

    # Очистка
    try:
        subject_table.delete_subject(subject_id)
    except Exception:
        raise


def test_delete_subject(subject_table):
    # удаление предмета.
    # 1. Создаём предмет для удаления
    title = f"Предмет_delete_{uuid.uuid4().hex[:6]}"
    subject_id = subject_table.add_subject(title)
    assert subject_id is not None

    # Проверяем, что предмет существует
    subject = subject_table.get_subject_by_id(subject_id)
    assert subject is not None
    assert subject["subject_title"] == title

    # 2. Удаляем предмет
    subject_table.delete_subject(subject_id)

    # 3. Проверяем, что его больше нет
    deleted = subject_table.get_subject_by_id(subject_id)
    assert deleted is None