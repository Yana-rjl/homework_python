from sqlalchemy import create_engine
from sqlalchemy import text


db_connection_string = "postgresql://postgres:5224@localhost:5432/QA"
db = create_engine(db_connection_string)

def test_edit_subject():

    sql = text("INSERT INTO subject(\"subject_id\", \"subject_title\") VALUES (:new_id,:new_title)")
    new_title = db.execute(sql, new_id = 17, new_title = 'Botanika')

    sql = text("EDIT subject SET subject_title = :edit_title WHERE subject_id = :new_id")
    edit = db.execute(sql, edit_title = 'Botan', new_id = 17)

    # Выполняем SELECT-запрос, чтобы получить обновленное значение
sql = text("SELECT subject_title FROM subject WHERE subject_id = :new_id")
result = db.execute(sql, new_id=17)
edit_title = result.fetchone()[0] 

# Проверяем, что обновленное название соответствует ожидаемому
assert edit_title == 'Botan', f"Expected 'Botan', but got '{edit_title}'"