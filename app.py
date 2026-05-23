from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)

# Create database
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    available INTEGER
)
''')

# Insert users first time only
cursor.execute("SELECT COUNT(*) FROM users")
count = cursor.fetchone()[0]

if count == 0:
    users = [
        ('Rahul', 1),
        ('Priya', 0),
        ('Kiran', 1),
        ('Sneha', 0)
    ]

    cursor.executemany(
        "INSERT INTO users(name, available) VALUES (?, ?)",
        users
    )

conn.commit()
conn.close()

# Home page
@app.route('/')
def home():

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    conn.close()

    return render_template(
        'index.html',
        users=users
    )

# Toggle availability
@app.route('/toggle/<int:id>')
def toggle(id):

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT available FROM users WHERE id=?",
        (id,)
    )

    current = cursor.fetchone()[0]

    if current == 1:
        new_value = 0
    else:
        new_value = 1

    cursor.execute(
        "UPDATE users SET available=? WHERE id=?",
        (new_value, id)
    )

    conn.commit()
    conn.close()

    return redirect('/')

app.run(debug=True)