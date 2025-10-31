import faker
from random import randint, choice, random
import sqlite3
from config import DB_NAME


STATUSES = [('new', ), ('in progress', ), ('completed', )]
NUMBER_USERS = 30
NUMBER_TASKS = 100
MIN_WORDS_IN_TITLE = 1
MAX_WORDS_IN_TITLE = 3
MIN_WORDS_IN_DESC = 5
MAX_WORDS_IN_DESC = 15

def generate_fake_data(number_users, number_tasks) -> tuple():
    fake_data = faker.Faker()
    fake_user_names = []
    fake_user_emails = []
    fake_task_titles = []
    fake_task_description = []



    for _ in range(number_users):
        fake_user_names.append(fake_data.name())
        fake_user_emails.append(fake_data.ascii_free_email())

    for _ in range(number_tasks):
        fake_task_titles.append(fake_data.sentence(nb_words=randint(MIN_WORDS_IN_TITLE, MAX_WORDS_IN_TITLE)))
        fake_task_description.append(fake_data.sentence(nb_words=randint(MIN_WORDS_IN_DESC, MAX_WORDS_IN_DESC)))

    return fake_user_names, fake_user_emails, fake_task_titles, fake_task_description

names, emails, titles, descriptions = generate_fake_data(NUMBER_USERS, NUMBER_TASKS)

def prepare_data(user_name_list, user_email_list, task_title_list, task_desc_list, status_tuple) -> tuple():
    for_users = []
    for_tasks = []

    for i in range(NUMBER_USERS):
        for_users.append((user_name_list[i], user_email_list[i]))

    for i in range(NUMBER_TASKS):
        for_tasks.append(
            (
                task_title_list[i], # title
                task_desc_list[i], # description
                randint(1, len(status_tuple)), # status_id
                randint(1, len(for_users)), # user_id
            )
        )

    return for_users, for_tasks,

def insert_data_to_db(status_list, user_list, task_list) -> None:
    with sqlite3.connect(DB_NAME) as conn:
        cur = conn.cursor()
        sql_to_status = """INSERT INTO status(name)
                        VALUES (?)"""
        cur.executemany(sql_to_status, status_list) # fill status table

        sql_to_users = """INSERT INTO users(full_name, email)
                                VALUES (?, ?)"""
        cur.executemany(sql_to_users, user_list)  # fill user table

        sql_to_tasks = """INSERT INTO tasks(title, description, status_id, user_id)
                                        VALUES (?, ?, ?, ?)"""
        cur.executemany(sql_to_tasks, task_list)  # fill tasks table

        conn.commit()

if __name__ == "__main__":
    users, tasks = prepare_data(names, emails, titles, descriptions, STATUSES)
    insert_data_to_db(STATUSES, users, tasks)
