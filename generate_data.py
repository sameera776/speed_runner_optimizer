import os
import random

os.makedirs("bulk_data", exist_ok=True)

for i in range(200):
    with open(f"bulk_data/file_{i}.csv", "w") as f:
        f.write("value\n")
        for _ in range(10000):
            f.write(f"{random.randint(1, 100)}\n")