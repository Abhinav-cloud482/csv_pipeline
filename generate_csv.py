import pandas as pd
from faker import Faker
import random

fake = Faker()

rows = []

for i in range(1200):
    rows.append({
        "id": i + 1,
        "name": fake.name(),
        "email": fake.email(),
        "age": random.choice([None, random.randint(18, 65)]),
        "salary": random.choice([None, round(random.uniform(20000, 100000), 2)]),
        "join_date": fake.date_between(start_date='-5y', end_date='today')
    })

df = pd.DataFrame(rows)

# Add dirty data
df.loc[10:20, "email"] = None
df.loc[30:40, "join_date"] = "invalid_date"

df.to_csv("data.csv", index=False)

print("CSV generated (1200 rows)")