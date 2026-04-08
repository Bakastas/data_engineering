import re
import json
import sqlite3

with open('task1_d.json', 'r', encoding='utf-8') as f:
    raw_content = f.read()

clean_content = re.sub(r':([a-z_]+)=>', r'"\1":', raw_content)

data = json.loads(clean_content)

conn = sqlite3.connect('books_database.db')
cursor = conn.cursor()

cursor.execute('DROP TABLE IF EXISTS books')
cursor.execute('''
    CREATE TABLE books (
        id TEXT,
        title TEXT,
        author TEXT,
        genre TEXT,
        publisher TEXT,
        year INTEGER,
        price TEXT
    )
''')

for item in data:
    cursor.execute('''
        INSERT INTO books (id, title, author, genre, publisher, year, price)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (str(item['id']), item['title'], item['author'], item['genre'], 
          item['publisher'], item['year'], item['price']))

conn.commit()
print(f"Successfully ingested {len(data)} rows into 'books' table.")
conn.close()