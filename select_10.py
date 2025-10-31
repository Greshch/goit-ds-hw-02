from selects import execute_query

sql = """
SELECT
	t.title,
	t.description
FROM tasks t
JOIN users u
ON t.user_id = u.id
WHERE
	u.email LIKE '%yahoo%'
;
"""

print(execute_query(sql))


