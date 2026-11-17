"""Build the quarterly master dataset for the Florida housing project.
Uses only course methods: pandas merge, to_period('Q'), groupby/agg, pct_change, cut (L10, L12, L14, L15).
Run from the folder holding FL_ZHVI_2017_onwards.csv and FL_ZORI_2017_onwards.csv.
"""
import numpy as np
import pandas as pd

zhvi = pd.read_csv("FL_ZHVI_2017_onwards.csv", parse_dates=["Date"])
zori = pd.read_csv("FL_ZORI_2017_onwards.csv", parse_dates=["Date"])

keys = ["RegionID", "RegionName", "CountyName", "Date"]
monthly = pd.merge(
    zhvi[keys + ["HomeValue"]], zori[keys + ["RentIndex"]],
    on=keys, how="outer"            # outer keeps cities that have only one of the two series
)

# Quarter label like 2018Q2 (L15 to_period)
monthly["Quarter"] = monthly["Date"].dt.to_period("Q").astype(str)
monthly["Year"] = monthly["Date"].dt.year

# Monthly -> quarterly: mean of available months, plus how many months were present
g = monthly.groupby(["RegionID", "RegionName", "CountyName", "Quarter", "Year"])
q = g.agg(
    HomeValue=("HomeValue", "mean"),
    RentIndex=("RentIndex", "mean"),
    Home_months=("HomeValue", "count"),
    Rent_months=("RentIndex", "count"),
).reset_index()
# groupby count of 0 months -> value is NaN already (mean of nothing); keep NaN, not 0

# COVID period (Julianna's definition): 2017-19 pre, 2020 transition, 2021-25 post
q["Covid_Period"] = pd.cut(
    q["Year"], bins=[2016, 2019, 2020, 2025, 3000],
    labels=["Pre-COVID", "Transition", "Post-COVID", "2026 (partial year)"]
)

# Growth rates within each city (L15 pct_change)
q = q.sort_values(["RegionID", "Quarter"]).reset_index(drop=True)
grp = q.groupby("RegionID")
q["HomeValue_growth_pct"] = grp["HomeValue"].pct_change(fill_method=None) * 100
q["Rent_growth_pct"] = grp["RentIndex"].pct_change(fill_method=None) * 100
q["HomeValue_YoY_pct"] = grp["HomeValue"].pct_change(4, fill_method=None) * 100
q["Rent_YoY_pct"] = grp["RentIndex"].pct_change(4, fill_method=None) * 100
q["Price_to_Rent"] = q["HomeValue"] / (q["RentIndex"] * 12)

q = q.rename(columns={"RegionID": "region_id", "RegionName": "City", "CountyName": "County"})
q.round(4).to_csv("FL_quarterly_master.csv", index=False)

# Per-city before/after summary (feeds the bar chart and dumbbell chart)
def avg(df, col, period):
    return df[df.Covid_Period == period].groupby("region_id")[col].mean()

s = q.groupby(["region_id", "City", "County"]).size().rename("n").reset_index().drop(columns="n")
s = s.set_index("region_id")
for col, tag in [("HomeValue", "Home"), ("RentIndex", "Rent")]:
    s[f"{tag}_pre"] = avg(q, col, "Pre-COVID")
    s[f"{tag}_post"] = avg(q, col, "Post-COVID")
    s[f"{tag}_change_pct"] = (s[f"{tag}_post"] / s[f"{tag}_pre"] - 1) * 100
s = s.reset_index()
s.round(3).to_csv("FL_city_pre_post_summary.csv", index=False)
print(q.shape, s.shape)
