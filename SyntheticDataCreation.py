"""
#Meta Data
| Column             | Type    | Meaning                             |
| ------------------ | ------- | ----------------------------------- |
| run_id             | int     | CI run identifier                   |
| test_id            | string  | Unique test case ID                 |
| module             | string  | CRM module (Leads, Deals, etc.)     |
| run_date           | date    | Execution date                      |
| status             | string  | PASS / FAIL                         |
| duration_sec       | int     | Execution time                      |
| failure_type       | string  | Product / Automation / Infra / None |
| commit_risk        | string  | High / Medium / Low                 |
| is_release_blocker | boolean | Release impact                      |
"""


import random
import csv
from datetime import datetime, timedelta

def syntheticDataCreation() -> None:
    modules = ["Leads", "Deals", "Contacts", "Accounts", "Reports"]
    statuses = ["PASS", "FAIL"]
    failure_types = ["Product", "Automation", "Infra", "None"]
    rows = [] # we are using rows so that each row is a list and each element in the list is a value for that column - 2d array - to store values in the table
    for i in range(1, 5001):
        status = random.choices(statuses, weights = [0.85,0.15])[0]
        if status == "FAIL":
            failure_type = random.choice(["Product", "Automation", "Infra"])
        else:
            failure_type = "None"

        # decide release impact
        if failure_type == "Product":
            is_release_blocker = True
        elif failure_type == "Infra":
            is_release_blocker = random.random() < 0.5
        else:
            is_release_blocker = False
        # appending another list in a row.
        rows.append([
            i,
            f"T{i}",
            random.choice(modules),
            datetime.now().date() - timedelta(days=random.randint(0, 90)), #Give me a random date between today and 90 days ago.
            status,
            random.randint(5, 300),
            failure_type,
            random.choice(["High", "Medium", "Low"]),
            is_release_blocker
        ])
    with open("SyntheticTestData.csv", 'w', newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
        "run_id","test_id","module","run_date","status",
        "duration_sec","failure_type","commit_risk","is_release_blocker"
    ]) #header row
        writer.writerows(rows) #values.

if __name__ == "__main__":
    syntheticDataCreation()

