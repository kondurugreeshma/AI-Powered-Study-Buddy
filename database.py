import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Greeshma@2005",
        database="study_buddy"
    )
