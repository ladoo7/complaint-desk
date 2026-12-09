import asyncio
from pathlib import Path

import pandas as pd

from desk.llm import classify_all, make_client
from desk.loader import load_complaints
from desk.report import score

complaints, refused = load_complaints("data/complaints.csv")
print(f"Loaded {len(complaints)} complaints, refused {len(refused)}:")
for r in refused:
    print("  ", r["row"], "-", r["reason"])

client, model = make_client()
rows = asyncio.run(classify_all(client, model, complaints))

labels = pd.read_csv("data/complaints.csv")[["ComplaintID", "TrueCategory", "TrueUrgency"]]
results = labels.merge(pd.DataFrame(rows), on="ComplaintID")
Path("results").mkdir(exist_ok=True)
results.to_csv("results/results.csv", index=False)

report = score(results)
print("\nModel:", model)
print("Category accuracy:", round(report["accuracy"], 2))
for cat, acc in report["by_category"].items():
    print(f"  {cat:<8} {acc:.2f}")
print("Urgency accuracy :", round(report["urgency_accuracy"], 2))
print("Cost (Rs)        :", round(report["cost_inr"], 4))
print("p50 / p95 seconds:", round(report["p50_seconds"], 2), "/", round(report["p95_seconds"], 2))
