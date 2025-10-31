from selects import execute_query

sql = """
INSERT INTO tasks(title, description, status_id, user_id)
VALUES('New task', 'Description new task', 1, 1);
"""

print(execute_query(sql))


