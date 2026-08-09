# Import the built-in tool that allows Python to talk to a local database file.
# Think of sqlite3 as the librarian that manages our digital filing cabinet.
import sqlite3

def init_db():
    """
    Setup Function: 
    This creates the main 'customers' spreadsheet (table) inside our database file 
    if it doesn't already exist. It is safe to run every time the app starts.
    """
    # Open a connection to the database file named 'customer.db'
    connection = sqlite3.connect('customer.db')
    
    # Create a cursor, which is like a digital pen we use to write commands to the database
    connect = connection.cursor()
    
    # Execute a command to create our customer table with three text columns: 
    # first name, last name, and email. 
    # "IF NOT EXISTS" ensures it won't accidentally overwrite existing data.
    connect.execute("""
        CREATE TABLE IF NOT EXISTS customers(
            first_name text,
            last_name text,
            email text
        )
    """)
    
    # Save (commit) these changes to the file
    connection.commit()
    
    # Close the connection to the database to free up memory
    connection.close()


def show_all():
    """
    Retrieve Function:
    This fetches every single customer record saved in the database and hands it back 
    to the website so it can be displayed.
    """
    connection = sqlite3.connect('customer.db')
    connect = connection.cursor()
    
    try:
        # Ask the database for all columns (*), plus the unique 'rowid' 
        # (an automatic ID number the database assigns to every new entry)
        connect.execute("SELECT rowid, * FROM customers")
        
        # Gather all the results the database found and return them
        return connect.fetchall()
        
    except sqlite3.Error as e:
        # If something goes wrong (like a corrupt file), print an error message 
        # and return an empty list so the app doesn't crash
        print(f"Database error while fetching data: {e}")
        return []
        
    finally:
        # 'finally' ensures the database connection is always closed, 
        # even if an error happened above
        connection.close()


def add_data(first_name, last_name, email):
    """
    Create Function:
    This takes a new customer's details from the website and saves them as a new row 
    in the database. It tells the website if it succeeded or failed.
    """
    connection = sqlite3.connect('customer.db')
    connect = connection.cursor()
    
    try:
        # Insert the new details into the 'customers' table. 
        # The question marks (?) are placeholders for the data to prevent hacking.
        connect.execute(
            "INSERT INTO customers VALUES (?, ?, ?)",
            (first_name, last_name, email)
        )
        
        # Save the new entry
        connection.commit()
        
        # Return 'True' for success, along with a friendly confirmation message
        return True, f"'{first_name} {last_name}' added successfully."
        
    except sqlite3.Error as e:
        # If the save fails, return 'False' and an error message
        return False, f"Database error while inserting data: {e}"
        
    finally:
        connection.close()


def update_data(row_id, first_name, last_name, email):
    """
    Update Function:
    This looks for a specific customer using their unique ID number (rowid) and 
    overwrites their old information with new details provided by the user.
    """
    connection = sqlite3.connect('customer.db')
    connect = connection.cursor()
    
    try:
        # Tell the database to UPDATE the first name, last name, and email 
        # ONLY WHERE the unique ID matches the one the user selected
        connect.execute("""
            UPDATE customers
            SET first_name = ?, last_name = ?, email = ?
            WHERE rowid = ?
        """, (first_name, last_name, email, row_id))

        # 'rowcount' checks how many rows were actually changed. 
        # If it's 0, it means the ID number didn't exist in the database.
        if connect.rowcount == 0:
            return False, f"No customer found with rowid {row_id}. Nothing updated."

        # Save the changes
        connection.commit()
        return True, f"Rowid {row_id} updated successfully."
        
    except sqlite3.Error as e:
        return False, f"Database error while updating data: {e}"
        
    finally:
        connection.close()


def delete_data(row_id):
    """
    Delete Function:
    This permanently removes a specific customer from the database using their unique ID.
    """
    connection = sqlite3.connect('customer.db')
    connect = connection.cursor()
    
    try:
        # Tell the database to DELETE the record where the ID matches
        connect.execute("DELETE FROM customers WHERE rowid = ?", (row_id,))

        # Check if a record was actually deleted. If 0, the ID didn't exist.
        if connect.rowcount == 0:
            return False, f"No customer found with rowid {row_id}. Nothing deleted."

        # Save the deletion
        connection.commit()
        return True, f"Rowid {row_id} deleted successfully."
        
    except sqlite3.Error as e:
        return False, f"Database error while deleting data: {e}"
        
    finally:
        connection.close()