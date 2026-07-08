import csv
import json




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