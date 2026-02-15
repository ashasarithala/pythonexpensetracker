from db_connect import cursor, db
from datetime import date

print("---- Add Expense ----")

amount = int(input("Enter amount: "))
category = input("Enter category: ")

today = date.today()

query = "INSERT INTO expenses (amount,category,date) VALUES (%s,%s,%s)"
values = (amount, category, today)

cursor.execute(query, values)
db.commit()

print("Expense added successfully!")
