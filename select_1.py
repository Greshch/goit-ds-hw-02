from selects import execute_query

sql = """
SELECT
	t.title,
	t.description,
	s.name,
	u.full_name
FROM tasks t
INNER JOIN users u
ON t.user_id = u.id
INNER JOIN status s
ON t.status_id = s.id
WHERE
	t.user_id = 1
;
"""

print(execute_query(sql))


