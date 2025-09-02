from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Database helper function
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Home page route
@app.route('/')
def home():
    conn = get_db_connection()
    transactions = conn.execute('SELECT description, amount FROM transactions').fetchall()
    conn.close()
    balance = sum([t['amount'] for t in transactions])
    return render_template("index.html", transactions=transactions, balance=balance)

# Add transaction route
@app.route('/add', methods=['POST'])
def add_transaction():
    description = request.form.get("description")
    amount = int(request.form.get("amount"))
    conn = get_db_connection()
    conn.execute('INSERT INTO transactions (description, amount) VALUES (?, ?)', (description, amount))
    conn.commit()
    conn.close()
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)