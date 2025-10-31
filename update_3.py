from selects import execute_query

sql = """
UPDATE tasks
SET
	status_id = (
	SELECT
		id
	FROM status
	WHERE
		name = 'in progress'
	)
WHERE
	id = 3
;
"""

print(execute_query(sql))


