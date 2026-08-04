import pytest
from sqlalchemy import create_engine, text

db_connection_string = "postgresql://postgres:asdzxc000@localhost:5432/postgres"
db = create_engine(db_connection_string)

initial_count = db.execute(text("SELECT COUNT(*) FROM subject")).scalar()

# Вставка новой сущности
db.execute(text("INSERT INTO subject (subject_id, subject_title) VALUES (:new_id, :new_title)"), {'new_id': 17,'new_title': 'Latin'})

# Удаление сущности
db.execute(text("DELETE FROM subject WHERE subject_id = :new_id"), {"new_id": 17})

final_count = db.execute(text("SELECT COUNT(*) FROM subject")).scalar()

assert initial_count == final_count