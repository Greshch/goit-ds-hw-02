from selects import execute_query

sql = """
SELECT
	t.title,
	t.description,
	s.name status,
	u.full_name
FROM tasks t
INNER JOIN status s
ON t.status_id = s.id
INNER JOIN users u
ON t.user_id = u.id
WHERE
	s.name = 'new'
;
"""

print(execute_query(sql))


