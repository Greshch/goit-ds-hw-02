from selects import execute_query

sql = """
DELETE FROM tasks
WHERE
	id = 5;
"""

print(execute_query(sql))


