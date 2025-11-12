import pandas as pd
import numpy as np
from datetime import timedelta, datetime

# Random seed
rng = np.random.default_rng(42)

# ---------- READ LEADS ----------
leads = pd.read_csv("leads.csv", parse_dates=["created_date", "qualified_date"])

# Only leads that converted
converted = leads[leads["converted_to_opportunity"] == True]
N_DEALS = min(400, len(converted))

# ---------- CONFIG ----------
regions  = ["North", "South", "East", "West"]
owners   = ["A. Lee", "M. Patel", "J. Gomez", "S. Nguyen", "K. Johnson", "R. Davis", "T. Brown"]
products = ["Basic", "Pro", "Enterprise"]

# ---------- BUILD DEALS ----------
deal_ids = [f"DEAL-{i:04d}" for i in range(1, N_DEALS+1)]
linked_leads = rng.choice(converted["lead_id"], N_DEALS, replace=False)

oppty_created = []
for lid in linked_leads:
    row = converted.loc[converted["lead_id"] == lid].iloc[0]
    base = row["qualified_date"] if pd.notnull(row["qualified_date"]) else row["created_date"]
    oppty_created.append(base + timedelta(days=int(rng.integers(0, 21))))

# Close data
is_won = rng.random(N_DEALS) < 0.38
close_deltas = rng.integers(7, 120, size=N_DEALS)

closed_dates = [
    oppty_created[i] + timedelta(days=int(close_deltas[i]))
    for i in range(N_DEALS)
]
stages = ["Closed Won" if w else "Closed Lost" for w in is_won]

# Amounts
base_amounts = {"Basic": (1500, 6000), "Pro": (6000, 20000), "Enterprise": (20000, 120000)}
products_chosen = rng.choice(products, N_DEALS)
amounts = []
for i, prod in enumerate(products_chosen):
    lo, hi = base_amounts[prod]
    amt = rng.uniform(lo, hi)
    if is_won[i]:
        amt *= rng.uniform(1.05, 1.25)
    amounts.append(round(amt, 2))

deals = pd.DataFrame({
    "deal_id": deal_ids,
    "lead_id": linked_leads,
    "owner": rng.choice(owners, N_DEALS),
    "region": rng.choice(regions, N_DEALS),
    "product": products_chosen,
    "opportunity_created_date": oppty_created,
    "closed_date": closed_dates,
    "stage": stages,
    "amount": amounts,
})

deals["is_won"] = deals["stage"].eq("Closed Won")
deals["time_to_close_days"] = (
    pd.to_datetime(deals["closed_date"]) - pd.to_datetime(deals["opportunity_created_date"])
).dt.days

# ---------- OUTPUT ----------
deals.to_csv("deals.csv", index=False)
print("✅ deals.csv generated successfully!")
