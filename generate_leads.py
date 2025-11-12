import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Random seed for reproducibility
rng = np.random.default_rng(42)

# ---------- CONFIG ----------
N_LEADS = 600
start_date = datetime(2024, 1, 1)
end_date   = datetime(2025, 11, 1)

regions     = ["North", "South", "East", "West"]
industries  = ["Tech", "Healthcare", "Finance", "Retail", "Manufacturing", "Education"]
sources     = ["Website", "Referral", "Outbound", "Event", "Ads", "Partner"]
owners      = ["A. Lee", "M. Patel", "J. Gomez", "S. Nguyen", "K. Johnson", "R. Davis", "T. Brown"]

# ---------- HELPERS ----------
def random_date(start, end, size=1):
    """Return list of random datetimes between start and end."""
    delta = (end - start).days
    days = rng.integers(0, delta + 1, size=size)
    seconds = rng.integers(0, 24*3600, size=size)
    return [start + timedelta(days=int(d), seconds=int(s)) for d, s in zip(days, seconds)]

# ---------- DATA GENERATION ----------
lead_ids = [f"LEAD-{i:04d}" for i in range(1, N_LEADS+1)]
created  = random_date(start_date, end_date, N_LEADS)

qualified_mask    = rng.random(N_LEADS) < 0.55
disqualified_mask = (~qualified_mask) & (rng.random(N_LEADS) < 0.20)

status = np.where(disqualified_mask, "Disqualified",
         np.where(qualified_mask, "Qualified", "New"))

qualified_date = []
converted_flag = []
for i in range(N_LEADS):
    if status[i] == "Qualified":
        qdate = created[i] + timedelta(days=int(rng.integers(5, 60)))
        if qdate > end_date:
            qdate = end_date
        qualified_date.append(qdate)
        converted_flag.append(rng.random() < 0.45)
    else:
        qualified_date.append(None)
        converted_flag.append(False)

leads = pd.DataFrame({
    "lead_id": lead_ids,
    "created_date": created,
    "region": rng.choice(regions, N_LEADS),
    "industry": rng.choice(industries, N_LEADS),
    "source": rng.choice(sources, N_LEADS),
    "owner": rng.choice(owners, N_LEADS),
    "lead_status": status,
    "qualified_date": qualified_date,
    "converted_to_opportunity": converted_flag
})

# ---------- OUTPUT ----------
leads.to_csv("leads.csv", index=False)
print("✅ leads.csv generated successfully!")
