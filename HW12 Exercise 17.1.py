import sqlite3

connection = sqlite3.connect('books.db')
cursor = connection.cursor()

print("1. Authors' Last Names (Descending)")
print("-----------------------------------")

cursor.execute('''
    SELECT last
    FROM authors
    ORDER BY last DESC
''')

for row in cursor.fetchall():
    print(row[0])

print("\n2. Book Titles (Ascending)")
print("--------------------------")

cursor.execute('''
    SELECT title
    FROM titles
    ORDER BY title ASC
''')

for row in cursor.fetchall():
    print(row[0])

print("\n3. Books by Deitel")
print("------------------")

cursor.execute('''
    SELECT titles.title, titles.copyright, titles.isbn
    FROM authors
    INNER JOIN author_ISBN
        ON authors.id = author_ISBN.id
    INNER JOIN titles
        ON author_ISBN.isbn = titles.isbn
    WHERE authors.last = 'Deitel'
    ORDER BY titles.title ASC
''')

for row in cursor.fetchall():
    print(f"Title: {row[0]}")
    print(f"Copyright: {row[1]}")
    print(f"ISBN: {row[2]}")
    print()

print("4. Inserting New Author")
print("-----------------------")

cursor.execute('''
    INSERT INTO authors (first, last)
    VALUES ('Kevin', 'Lehr')
''')

connection.commit()

print("New author inserted: Kevin Lehr")

print("\n5. Inserting New Title")
print("----------------------")

cursor.execute('''
    SELECT id
    FROM authors
    WHERE first = 'Kevin' AND last = 'Lehr'
''')

author_id = cursor.fetchone()[0]

new_isbn = '0123483739'

cursor.execute('''
    INSERT INTO titles (isbn, title, edition, copyright)
    VALUES (?, ?, ?, ?)
''', (new_isbn, 'ough', 1, '2026'))

cursor.execute('''
    INSERT INTO author_ISBN (id, isbn)
    VALUES (?, ?)
''', (author_id, new_isbn))

connection.commit()

print("New title inserted: ough")

print("\nVerification")
print("------------")

cursor.execute('''
    SELECT authors.first,
           authors.last,
           titles.title,
           titles.copyright,
           titles.isbn
    FROM authors
    INNER JOIN author_ISBN
        ON authors.id = author_ISBN.id
    INNER JOIN titles
        ON author_ISBN.isbn = titles.isbn
    WHERE authors.id = ?
''', (author_id,))

for row in cursor.fetchall():
    print(f"Author: {row[0]} {row[1]}")
    print(f"Title: {row[2]}")
    print(f"Copyright: {row[3]}")
    print(f"ISBN: {row[4]}")
    print()

connection.close()

print("Database connection closed.")
