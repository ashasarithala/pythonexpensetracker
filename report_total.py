from db_connect import cursor

cursor.execute("SELECT * FROM expenses")
data = cursor.fetchall()

total = 0

for row in data:
    total += row[1]

print("Total money spent:", total)
