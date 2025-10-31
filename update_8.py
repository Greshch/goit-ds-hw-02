from selects import execute_query

sql = """
UPDATE users
SET
	full_name = 'Neo Incognito'
WHERE
	id = 5
;
"""

print(execute_query(sql))


