# Customer Database App

A simple CRUD (Create, Read, Update, Delete) app for managing customer records, built with **Python**, **SQLite**, and a **Streamlit** web frontend.

## Features

- 📋 View all customers in a clean, tabular layout
- ➕ Add new customers
- ✏️ Update existing customer records by rowid
- 🗑️ Delete customer records by rowid
- ⚠️ Built-in error handling — invalid input, missing rows, and database errors are caught and shown as clear messages instead of crashing

## Tech Stack

- **Python 3**
- **SQLite** (`sqlite3` standard library) for data storage
- **Streamlit** for the web interface

## Project Structure

```
.
├── app.py           # Streamlit frontend — the UI and menu
├── database2.py      # Database logic — all CRUD functions
├── requirements.txt  # Python dependencies
└── customer.db        # SQLite database file (created automatically, not tracked in git)
```

## Database Schema

```sql
CREATE TABLE IF NOT EXISTS customers(
    first_name text,
    last_name text,
    email text
)
```

There's no explicit primary key, so the app uses SQLite's built-in `rowid` to uniquely identify each record for updates and deletes.

## Setup

1. Clone the repo:
   ```bash
   git clone https://github.com/thesohailahmad/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   streamlit run app.py
   ```

4. It'll open automatically in your browser at `http://localhost:8501`.

The `customers` table is created automatically on first run if it doesn't already exist — no manual database setup needed.

## Usage

Use the sidebar menu to navigate between:
- **Show All** — view every customer record
- **Add Customer** — fill out a form to insert a new record
- **Update Customer** — pick a rowid from the displayed table and update its fields
- **Delete Customer** — pick a rowid from the displayed table and remove it

## Learning Notes

This project was built as a hands-on way to learn:
- Writing safe, parameterized SQL queries with `sqlite3`
- Handling database errors with `try / except / finally`
- Building a simple web frontend with Streamlit, including how forms batch input to avoid unnecessary reruns

## Author

Sohail Ahmad