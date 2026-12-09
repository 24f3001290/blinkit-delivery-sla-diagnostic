
import sqlite3

connection = sqlite3.connect("blinkit_sla.db")

with open("04_trend.sql", "r") as file:
    sql = file.read()

rows = connection.execute(sql).fetchall()

first_7 = rows[:7]
last_7 = rows[-7:]

first_7_avg = sum(row[1] * row[2] for row in first_7) / sum(row[1] for row in first_7)
last_7_avg = sum(row[1] * row[2] for row in last_7) / sum(row[1] for row in last_7)

print("First 7 days weighted average:", round(first_7_avg, 2))
print("Last 7 days weighted average:", round(last_7_avg, 2))

connection.close()

