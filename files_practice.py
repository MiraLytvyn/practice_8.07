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

with open("files/users.json", "r", encoding="utf-8") as file:
    users = json.load(file)
for user in users:
    if user["balance"] > 1000:
        user["status"] = "VIP"
    else:
        user["status"] = "Regular"


with open ("files/new_users.json", "w", encoding="utf-8") as file:
    json.dump(users, file, ensure_ascii=False, indent=2)

with open ("files/clients.csv", "r", encoding="utf-8") as file:
    users = list(csv.DictReader(file))

with open ("files/history.json", "r", encoding="utf-8") as file:
    data = json.load(file)

for user in users:
    for item in data:
        if user["client_id"] == item["client_id"]:
            user["total_spend"] += item["total_spend"]