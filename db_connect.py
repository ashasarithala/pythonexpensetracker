import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Asha@321",
    database="asha_db"
)

cursor = db.cursor()
