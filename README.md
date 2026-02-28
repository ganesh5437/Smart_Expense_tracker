Smart Expense Tracker is a simple web-based expense management system built using Python Flask, SQLite, Pandas, and Matplotlib.
It allows users to add, edit, delete, and analyze their daily expenses through a clean and responsive interface.

Features

Add new expenses (date, category, amount, description)
View all expenses in a structured dashboard
Edit existing expense records
Delete expenses
Automatic pie chart visualization of category-wise spending
Real-time total expense calculation
Clean UI using HTML + CSS

Tech Stack
Backend: Python (Flask)
Database: SQLite
Data Analysis: Pandas
Visualization: Matplotlib
Frontend: HTML, CSS (Jinja2 Templates)


smart_expense_tracker/
│
├── app.py
├── expenses.db
├── static/
│   ├── style.css
│   └── chart.png
└── templates/
    ├── index.html
    ├── dashboard.html
    └── edit.html
