import psycopg

class sql:
    def __init__(self):
        self.conn = psycopg.connect("postgresql://slavik:1234567890@localhost:5432/class")
        self.cur = self.conn.cursor()

    def all_eye(self):
        self.cur.execute("SELECT * FROM eye")
        return self.cur.fetchall()

    def where_eye(self, name):
        self.cur.execute("SELECT * FROM eye WHERE name = %s", (name,))
        return self.cur.fetchall()
    
    def where_count(self, num):
        self.cur.execute("SELECT * FROM eye WHERE count = %s", (num,))
        return self.cur.fetchall()

    def join_inner(self):
        self.cur.execute("""SELECT * FROM eye INNER JOIN eye2 ON eye.id = eye2.id""")
        return self.cur.fetchall()

    def join_left(self):
        self.cur.execute("""SELECT * FROM eye LEFT JOIN eye2 ON eye.id = eye2.id""")
        return self.cur.fetchall()

    def join_right(self):
        self.cur.execute("""SELECT * FROM eye RIGHT JOIN eye2 ON eye.id = eye2.id""")
        return self.cur.fetchall()

    def join_full(self):
        self.cur.execute("""SELECT * FROM eye FULL OUTER JOIN eye2 ON eye.id = eye2.id""")
        return self.cur.fetchall()

    def union_eye(self):
        self.cur.execute("""SELECT name FROM eye UNION SELECT name FROM eye2""")
        return self.cur.fetchall()

    def close(self):
        self.cur.close()
        self.conn.close()