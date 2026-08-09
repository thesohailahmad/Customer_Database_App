import sqlite3

connection = sqlite3.connect('customer.db')

connect = connection.cursor()

# create table
connect.execute("""CREATE TABLE customers(
              first_name text,
              last_name text,
              email text



              )
""")
# commit the changes
connection.commit()

# close the connection
connection.close()

#Datatype

# NULL it exists, it will not create a new one
# TEXT Alphabets 
# INTEGER whole numbers
# BLOB binary data
# REAL decimal numbers