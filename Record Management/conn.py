import mysql.connector as mysql

try:
    base_con = mysql.connect(
        host="localhost",
        user="root",
        password="",
        port=3307
    )
    cursor = base_con.cursor()

    cursor.execute("CREATE DATABASE IF NOT EXISTS db_users")
    cursor.execute("USE db_users")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tbl_users (
        ID INT AUTO_INCREMENT PRIMARY KEY,
        FNAME VARCHAR(100),
        LNAME VARCHAR(100),
        CPNO VARCHAR(50),
        EMAIL VARCHAR(100),
        AGE INT,
        COURSE VARCHAR(50)
    )
    """)
    cursor.close()
    base_con.close()
    print("Database connection verified and ready!")

except Exception as e:
    print(f"Database Auto-Setup Error: {e}")

con = mysql.connect(
    host="localhost",
    user="root",
    password="",
    database="db_users",
    port=3307
)