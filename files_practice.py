import csv
import json

# Ваш код для завдань нижче:
with open("files/transactions.csv", "r", encoding="utf-8") as file:
    transactions = list(csv.DictReader(file))
transactions_fail = [tr for tr in transactions if tr["status"] == "failed"]

with open ("files/transactions_fail.csv", "w", encoding="utf-8", newline="") as file:
    columns = list(transactions_fail[0].keys())
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(transactions_fail)

print(transactions_fail)