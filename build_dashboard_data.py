"""Build the small data files used by dashboard.html.
Input : FL_quarterly_master.csv, FL_city_pre_post_summary.csv, FL_ZHVI_2017_onwards.csv
Output: FL_top25_pre_post.csv, FL_county_quarterly.csv, FL_heatmap_top25.csv, FL_transition_index.csv
Course methods only: pandas merge/groupby/agg/pivot/pct_change (L10, L12, L14, L15).
"""
import pandas as pd

q = pd.read_csv("FL_quarterly_master.csv")
summ = pd.read_csv("FL_city_pre_post_summary.csv")
size = pd.read_csv("FL_ZHVI_2017_onwards.csv", usecols=["RegionID", "SizeRank"]).drop_duplicates("RegionID")

# ---- top 25 largest cities (by Zillow SizeRank) that have home-value data ----
top = summ.merge(size, left_on="region_id", right_on="RegionID").drop(columns="RegionID")
top = top.dropna(subset=["Home_pre", "Home_post"]).sort_values("SizeRank").head(25)
top.to_csv("FL_top25_pre_post.csv", index=False)
top_ids = top["region_id"].tolist()

# ---- county x quarter (equal-weight mean of the cities in each county) ----
FIPS = {"Alachua":12001,"Baker":12003,"Bay":12005,"Bradford":12007,"Brevard":12009,"Broward":12011,"Calhoun":12013,
"Charlotte":12015,"Citrus":12017,"Clay":12019,"Collier":12021,"Columbia":12023,"Desoto":12027,"Dixie":12029,"Duval":12031,
"Escambia":12033,"Flagler":12035,"Franklin":12037,"Gadsden":12039,"Gilchrist":12041,"Glades":12043,"Gulf":12045,
"Hamilton":12047,"Hardee":12049,"Hendry":12051,"Hernando":12053,"Highlands":12055,"Hillsborough":12057,"Holmes":12059,
"Indian River":12061,"Jackson":12063,"Jefferson":12065,"Lafayette":12067,"Lake":12069,"Lee":12071,"Leon":12073,"Levy":12075,
"Liberty":12077,"Madison":12079,"Manatee":12081,"Marion":12083,"Martin":12085,"Miami-Dade":12086,"Monroe":12087,
"Nassau":12089,"Okaloosa":12091,"Okeechobee":12093,"Orange":12095,"Osceola":12097,"Palm Beach":12099,"Pasco":12101,
"Pinellas":12103,"Polk":12105,"Putnam":12107,"St. Johns":12109,"St. Lucie":12111,"Santa Rosa":12113,"Sarasota":12115,
"Seminole":12117,"Sumter":12119,"Suwannee":12121,"Taylor":12123,"Union":12125,"Volusia":12127,"Wakulla":12129,
"Walton":12131,"Washington":12133}
FIPS_L = {k.lower(): v for k, v in FIPS.items()}
FIPS_L.update({"de soto": 12027, "saint johns": 12109, "saint lucie": 12111})
q["county_key"] = q["County"].str.replace(" County", "", regex=False).str.strip().str.lower()
q["fips"] = q["county_key"].map(FIPS_L)
print("unmatched counties:", sorted(q.loc[q.fips.isna(), "County"].unique()))

quarters = sorted(q["Quarter"].unique())
qidx = {x: i for i, x in enumerate(quarters)}
cq = (q.dropna(subset=["fips"]).groupby(["fips", "County", "Quarter"])
        .agg(HomeValue=("HomeValue", "mean"), RentIndex=("RentIndex", "mean"),
             HomeYoY=("HomeValue_YoY_pct", "mean"), Cities=("region_id", "nunique")).reset_index())
cq["fips"] = cq["fips"].astype(int)
cq["qidx"] = cq["Quarter"].map(qidx)
cq["County"] = cq["County"].str.replace(" County", "", regex=False)
cq.round(2).to_csv("FL_county_quarterly.csv", index=False)

# ---- heat map: YoY home value growth, top 25 cities x quarter ----
h = q[q.region_id.isin(top_ids)][["City", "Quarter", "HomeValue_YoY_pct", "HomeValue"]].dropna(subset=["HomeValue_YoY_pct"])
h.round(2).to_csv("FL_heatmap_top25.csv", index=False)

# ---- transition chart: home value & rent indexed to 2019Q4 = 100 ----
t = q[q.region_id.isin(top_ids)][["region_id", "City", "Quarter", "HomeValue", "RentIndex"]].copy()
base = t[t.Quarter == "2019Q4"].set_index("region_id")[["HomeValue", "RentIndex"]]
t["Home value"] = t["HomeValue"] / t["region_id"].map(base["HomeValue"]) * 100
t["Rent"] = t["RentIndex"] / t["region_id"].map(base["RentIndex"]) * 100
long = t.melt(id_vars=["City", "Quarter"], value_vars=["Home value", "Rent"], var_name="Series", value_name="Index").dropna()
fl = long.groupby(["Quarter", "Series"], as_index=False)["Index"].mean()
fl["City"] = "Florida (avg of 25 largest cities)"
out = pd.concat([long, fl], ignore_index=True)
out["Date"] = pd.PeriodIndex(out["Quarter"], freq="Q").to_timestamp().strftime("%Y-%m-%d")
out.round(2).to_csv("FL_transition_index.csv", index=False)
print(len(top), len(cq), len(h), len(out), "counties w/ data:", cq.fips.nunique())
