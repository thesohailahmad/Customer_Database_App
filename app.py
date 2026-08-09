# Import the tools needed to run this application.
# 'streamlit' is the framework used to create the visual website interface.
# 'database2' is our custom file that handles saving and retrieving data.
import streamlit as st
import database2

# Before the website even loads, ensure our digital filing cabinet (the database table) 
# is set up and ready to hold information.
database2.init_db()

# Set up the basic properties of the website tab (what you see in your browser tab) 
# and make sure the content is centered on the screen.
st.set_page_config(page_title="Customer Database", layout="centered")

# Display the main, large heading at the top of the webpage.
st.title("📋 Customer Database")

# Create a navigation menu on the left side of the screen (a sidebar).
# This allows the user to click through different actions like viewing, adding, updating, or deleting.
menu = st.sidebar.radio(
    "Menu",
    ["Show All", "Add Customer", "Update Customer", "Delete Customer"]
)

def rows_to_table(rows):
    """
    Helper Function:
    When the database gives us data, it comes in a raw, computer-friendly format. 
    This function translates that raw data into a clean, labeled spreadsheet format 
    (with columns for RowID, First Name, Last Name, and Email) so it looks good on the website.
    """
    return [
        {"RowID": r[0], "First Name": r[1], "Last Name": r[2], "Email": r[3]}
        for r in rows
    ]

# SECTION 1: SHOW ALL CUSTOMERS

if menu == "Show All":
    st.subheader("All Customers") # Display a smaller heading for this section
    
    # Ask the database for all the customer records it has
    rows = database2.show_all()
    
    # If the database returns any records, format them and display them as a neat table
    if rows:
        st.table(rows_to_table(rows))
    # If there are no records, show a polite message letting the user know it's empty
    else:
        st.info("No customers found.")

# SECTION 2: ADD A NEW CUSTOMER
elif menu == "Add Customer":
    st.subheader("Add a New Customer")

    # Create a fillable form for the user to type in new customer details
    with st.form("add_form"):
        first_name = st.text_input("First Name")
        last_name = st.text_input("Last Name")
        email = st.text_input("Email")
        
        # A button to submit the form
        submitted = st.form_submit_button("Add")

        # When the user clicks the "Add" button, run these checks:
        if submitted:
            # Check if any of the boxes were left blank
            if not first_name or not last_name or not email:
                st.error("All fields are required.") # Show a red error message
            else:
                # If all boxes are filled, send the new information to the database to be saved
                success, message = database2.add_data(first_name, last_name, email)
                
                # Let the user know if the save was successful or if something went wrong
                if success:
                    st.success(message) # Show a green success message
                else:
                    st.error(message)   # Show a red error message


# SECTION 3: UPDATE AN EXISTING CUSTOMER

elif menu == "Update Customer":
    st.subheader("Update a Customer")

    # First, fetch and show all current customers so the user knows who they can update
    rows = database2.show_all()
    
    if not rows:
        # If the database is empty, tell the user there is no one to update
        st.info("No customers to update.")
    else:
        # Display the visual table of current customers
        st.table(rows_to_table(rows))

        # Create a fillable form to enter the updated information
        with st.form("update_form"):
            # Ask the user for the specific ID number of the person they want to change
            row_id = st.number_input("RowID to update", min_value=1, step=1)
            
            # Ask for the new details to replace the old ones
            first_name = st.text_input("New First Name")
            last_name = st.text_input("New Last Name")
            email = st.text_input("New Email")
            
            # A button to submit the updates
            submitted = st.form_submit_button("Update")

            # When the user clicks the "Update" button, run these checks:
            if submitted:
                # Make sure the user didn't leave the new detail boxes blank
                if not first_name or not last_name or not email:
                    st.error("All fields are required.")
                else:
                    # Send the specific ID and the new details to the database to be overwritten
                    success, message = database2.update_data(
                        int(row_id), first_name, last_name, email
                    )
                    
                    # Notify the user of the result (success or failure)
                    if success:
                        st.success(message)
                    else:
                        st.error(message)


# SECTION 4: DELETE A CUSTOMER

elif menu == "Delete Customer":
    st.subheader("Delete a Customer")

    # First, fetch and show all current customers so the user knows who they can delete
    rows = database2.show_all()
    
    if not rows:
        # If the database is empty, tell the user there is no one to delete
        st.info("No customers to delete.")
    else:
        # Display the visual table of current customers
        st.table(rows_to_table(rows))

        # Ask the user for the specific ID number of the person they want to permanently remove
        row_id = st.number_input("RowID to delete", min_value=1, step=1)
        
        # Create a prominent button to confirm the deletion
        if st.button("Delete", type="primary"):
            # Instruct the database to erase the record matching that ID number
            success, message = database2.delete_data(int(row_id))
            
            # Notify the user whether the deletion worked or failed
            if success:
                st.success(message)
            else:
                st.error(message)