import sqlite3

connection = sqlite3.connect('books.db')

cursor = connection.cursor()

cursor.execute('SELECT * FROM titles')

columns = [column[0] for column in cursor.description]

rows = cursor.fetchall()

print(' | '.join(columns))
print('-' * 80)

for row in rows:
    print(' | '.join(str(value) for value in row))

connection.close()
