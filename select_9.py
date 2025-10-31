from selects import execute_query

sql = """
SELECT
	s.name,
	COUNT(*)
FROM tasks t
JOIN status s
ON t.status_id = s.id
GROUP BY 1;
"""

print(execute_query(sql))


