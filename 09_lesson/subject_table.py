from sqlalchemy import create_engine, text

class SubjectTable:

    _scripts = {
        "select_all": text("SELECT * FROM subject"),
        "select_by_id": text("SELECT * FROM subject WHERE subject_id = :id"),
        "insert": text("INSERT INTO subject (subject_title) VALUES (:title) RETURNING subject_id"),
        "update": text("UPDATE subject SET subject_title = :new_title WHERE subject_id = :id"),
        "delete": text("DELETE FROM subject WHERE subject_id = :id")                        
    }

    def __init__(self, connection_string):
        self.db = create_engine(connection_string)

    def get_all_subjects(self):
        with self.db.connect()as conn:
            result = conn.execute(self._scripts["select_all"])
            return result.mappings().all()

    def get_subject_by_id(self, subject_id):
        with self.db.connect()as conn:
            result = conn.execute(self._scripts["select_by_id"], {"id": subject_id})
            return result.mappings().first()

    def add_subject(self, title):
          with self.db.connect()as conn:
              result = conn.execute(self._scripts["insert"], {"title": title})
              conn.commit()
              return result.scalar_one()   

    def update_subject(self, subject_id, new_title):
              with self.db.connect()as conn:
                  conn.execute(self._scripts["update"], {"id": subject_id, "new_title": new_title})
                  conn.commit()

    def delete_subject(self, subject_id):
                  with self.db.connect()as conn:
                      conn.execute(self._scripts["delete"], {"id": subject_id})
                      conn.commit()              
               