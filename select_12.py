from selects import execute_query

sql = """
SELECT
	t.title,
	u.full_name,
	s.name
FROM tasks t
INNER JOIN status s
ON t.status_id = s.id
INNER JOIN users u
ON t.user_id = u.id
WHERE
	s.name = 'in progress'
;
"""

print(execute_query(sql))


