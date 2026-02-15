from db_connect import cursor

print("---- All Expenses ----")

cursor.execute("SELECT * FROM expenses")
data = cursor.fetchall()

for row in data:
    print(row)
