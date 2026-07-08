import mysql.connector

try:
    database = mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_PASSWORD",
        database="expense_tracker"
    )

    cursor_obj = database.cursor()
    print("Database connected successfully!")

except mysql.connector.Error as err:
    print(f"Error: {err}")
