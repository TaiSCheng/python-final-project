"""
Step 1 of the project: clean the raw Zillow files.

What this script does (the same steps for both files):
  1. Keep only Florida cities.
  2. Turn the wide table (one column per month) into a long table
     (one row per city per month).
  3. Turn the Date text into real dates and keep 2017 and later.
  4. Drop rows that have no value.
  5. Tidy the city names (trim spaces, Title Case).

Input  (download from Zillow Research > Data, city level, put in this folder):
  City_zhvi_uc_sfrcondo_tier_0.33_0.67_sm_sa_month.csv   (home values)
  City_zori_uc_sfrcondomfr_sm_sa_month.csv               (rents)

Output (used by build_master_quarterly.py):
  FL_ZHVI_2017_onwards.csv
  FL_ZORI_2017_onwards.csv

Run:  python clean_zillow_data.py
"""
import pandas as pd


def clean_zillow_file(raw_file, value_name, out_file):
    df = pd.read_csv(raw_file)

    # 1. Florida only
    florida = df[df["StateName"] == "FL"].copy()

    # The month columns look like "2017-01-31" (they start with a digit and
    # have a dash). Every other column is a label we keep as it is.
    label_cols = [c for c in florida.columns if not (c[0].isdigit() and "-" in c)]

    # 2. Wide -> long (melt): one row per city per month
    long = pd.melt(florida, id_vars=label_cols,
                   var_name="Date", value_name=value_name)

    # 3. Real dates, then keep 2017 onward
    long["Date"] = pd.to_datetime(long["Date"])
    long = long[long["Date"] >= "2017-01-01"]

    # 4. Remove rows with no value (we do not fill them with 0)
    long = long.dropna(subset=[value_name])

    # 5. Clean city names
    long["RegionName"] = long["RegionName"].str.strip().str.title()

    long.to_csv(out_file, index=False)
    print(f"Saved {out_file} ({len(long)} rows)")


if __name__ == "__main__":
    clean_zillow_file("City_zhvi_uc_sfrcondo_tier_0.33_0.67_sm_sa_month.csv",
                      "HomeValue", "FL_ZHVI_2017_onwards.csv")
    clean_zillow_file("City_zori_uc_sfrcondomfr_sm_sa_month.csv",
                      "RentIndex", "FL_ZORI_2017_onwards.csv")
