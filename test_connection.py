from database import get_db_connection


connection = get_db_connection()

if connection:
    print("Successfully connected to MySQL!")

    cursor = connection.cursor()

    # Check the selected database
    cursor.execute("SELECT DATABASE()")
    print("Database:", cursor.fetchone()[0])

    # Display available tables
    cursor.execute("SHOW TABLES")

    print("\nAvailable tables:")
    for table in cursor.fetchall():
        print(table[0])

    # Count default categories
    cursor.execute("SELECT COUNT(*) FROM categories")
    print("\nTotal categories:", cursor.fetchone()[0])

    cursor.close()
    connection.close()

    print("\nDatabase connection closed.")

else:
    print("Unable to connect to the database.")