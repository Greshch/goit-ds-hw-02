from selects import execute_query

sql = """
SELECT
	u.full_name,
	COUNT(t.user_id) count_tasks
FROM users u
LEFT JOIN tasks t
ON u.id = t.user_id
GROUP BY 1
;
"""

print(execute_query(sql))


