import sqlite3

conn=sqlite3.connect("tasks.db",check_same_thread=False)
cursor=conn.cursor()

cursor.execute(""" Create Table if not exists tasks(id integer primary key, title text not null,description text not null,completed boolean not null)""")

conn.commit()