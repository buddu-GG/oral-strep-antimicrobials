import json
from pathlib import Path
import pandas as pd

input_dir = Path("data/antismash")
rows = []

for file_path in input_dir.glob("*.json"):
    strain = file_path.stem

    with open(file_path) as f:
        data = json.load(f)

    for record in data["records"]:
        for area in record.get("areas", []):
            rows.append({
                "strain": strain,
                "record_id": record["id"],
                "products": ", ".join(area["products"]),
                "start": area["start"],
                "end": area["end"],
                "length": area["end"] - area["start"],
            })

df = pd.DataFrame(rows)
df.to_csv("results/bgc_summary.csv", index=False)
print(f"Saved {len(df)} BGCs to results/bgc_summary.csv")