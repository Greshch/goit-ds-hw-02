from selects import execute_query

sql = """
SELECT
	u.full_name
FROM users u
WHERE
	u.id NOT IN (
	SELECT
	t.user_id
	FROM tasks t
	)
;
"""

print(execute_query(sql))


