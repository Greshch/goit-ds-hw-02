from selects import execute_query

sql = """
SELECT
	*
FROM tasks
WHERE
	description IS NULL;
"""

print(execute_query(sql))


