from sql_class import sql

db = sql()

print(db.all_eye(), "\n")
print(db.where_eye("sql"), "\n")
print(db.where_count(1), "\n")
print(db.join_inner(), "\n")
print(db.join_left(), "\n")
print(db.join_right(), "\n")
print(db.join_full(), "\n")
print(db.union_eye(), "\n")

db.close()