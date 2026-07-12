from flask import Flask, render_template, request, redirect
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

# ----------------------------
# DATABASE CONNECTION
# ----------------------------

def get_db_connection():
    conn = sqlite3.connect("expenses.db")
    conn.row_factory = sqlite3.Row
    return conn


# ----------------------------
# CREATE TABLE IF NOT EXISTS
# ----------------------------

def create_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT
        )
    """)
    conn.commit()
    conn.close()

create_table()


# ----------------------------
# HOME PAGE
# ----------------------------

@app.route('/')
def home():
    return render_template("index.html")


# ----------------------------
# ADD EXPENSE
# ----------------------------

@app.route('/add', methods=['POST'])
def add_expense():
    date = request.form['date']
    category = request.form['category']
    amount = request.form['amount']
    description = request.form['description']

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)",
        (date, category, amount, description)
    )
    conn.commit()
    conn.close()

    return redirect('/dashboard')


# ----------------------------
# DASHBOARD
# ----------------------------

@app.route('/dashboard')
def dashboard():
    conn = get_db_connection()
    expenses = conn.execute("SELECT * FROM expenses").fetchall()
    conn.close()

    total = 0
    for expense in expenses:
        total += expense['amount']

    # Create chart if data exists
    if expenses:
        expense_list = [dict(row) for row in expenses]
        df = pd.DataFrame(expense_list)

        category_data = df.groupby("category")["amount"].sum()

        plt.figure()
        category_data.plot(kind="pie", autopct="%1.1f%%")
        plt.ylabel("")
        plt.title("Category Wise Spending")

        if not os.path.exists("static"):
            os.makedirs("static")

        plt.savefig("static/chart.png")
        plt.close()

    return render_template("dashboard.html", expenses=expenses, total=total)


# ----------------------------
# DELETE EXPENSE
# ----------------------------

@app.route('/delete/<int:id>')
def delete_expense(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM expenses WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return redirect('/dashboard')


# ----------------------------
# EDIT EXPENSE (SAFE VERSION)
# ----------------------------

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_expense(id):
    conn = get_db_connection()

    expense = conn.execute(
        "SELECT * FROM expenses WHERE id = ?",
        (id,)
    ).fetchone()

    # If ID does not exist
    if expense is None:
        conn.close()
        return redirect('/dashboard')

    if request.method == 'POST':
        date = request.form['date']
        category = request.form['category']
        amount = request.form['amount']
        description = request.form['description']

        conn.execute("""
            UPDATE expenses
            SET date = ?, category = ?, amount = ?, description = ?
            WHERE id = ?
        """, (date, category, amount, description, id))

        conn.commit()
        conn.close()

        return redirect('/dashboard')

    conn.close()
    return render_template("edit.html", expense=expense)


# ----------------------------
# RUN APP
# ----------------------------

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
