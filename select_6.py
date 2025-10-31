from selects import execute_query

sql = """
SELECT
	t.title
FROM tasks t
WHERE 
	t.status_id NOT IN (
	SELECT
		id
	FROM status
	WHERE 
		name = 'completed'
	)
;
"""

print(execute_query(sql))


