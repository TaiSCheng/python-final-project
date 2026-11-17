# Florida Housing Market Dynamics (2017–2025)

Interactive D3.js line chart comparing home values (Zillow ZHVI) and rents (Zillow ZORI) for major Florida cities before and after COVID. Group project for COP 4283.

## Data
Source: Zillow Research public data (ZHVI home value index, ZORI observed rent index), city level, Florida only, 2017 onward (data runs through Sept 2026).

| File | What it is |
|---|---|
| `FL_ZHVI_2017_onwards.csv` | Cleaned monthly home values (long format, one row per city per month) |
| `FL_ZORI_2017_onwards.csv` | Cleaned monthly rents (long format) |
| `FL_quarterly_master.csv` | Quarterly master dataset, one row per city per quarter (see columns below) |
| `FL_city_pre_post_summary.csv` | One row per city: average value and rent before vs. after COVID, with % change |
| `build_master_quarterly.py` | Script that builds the two files above from the cleaned monthly CSVs |

### COVID periods
- Pre-COVID: 2017-2019
- Transition: 2020
- Post-COVID: 2021-2025
- 2026 is labeled "2026 (partial year)" and left out of the pre/post averages.

### `FL_quarterly_master.csv` columns
`region_id`, `City`, `County`, `Quarter` (e.g. 2018Q2), `Year`, `HomeValue` (mean of the quarter's months), `RentIndex` (mean of the quarter's months), `Home_months` and `Rent_months` (months of data in the quarter), `Covid_Period`, `HomeValue_growth_pct` and `Rent_growth_pct` (quarter over quarter), `HomeValue_YoY_pct` and `Rent_YoY_pct` (vs. same quarter a year earlier), `Price_to_Rent` (home value / annual rent).

Missing values are left blank (NaN), never filled with 0. Only about 300 of the 560 cities have rent data, so rent columns are blank for the rest.

### `FL_city_pre_post_summary.csv` columns
`region_id`, `City`, `County`, `Home_pre`, `Home_post`, `Home_change_pct`, `Rent_pre`, `Rent_post`, `Rent_change_pct` (pre = 2017-2019 average, post = 2021-2025 average).

### Rebuild the quarterly files
    pip install pandas
    python build_master_quarterly.py
Run it in the folder that holds the two cleaned monthly CSVs. Uses pandas only (`merge`, `to_period('Q')`, `groupby().agg()`, `pct_change`, `cut`).

## Features
- Metric dropdown: switch between Home Value Index (ZHVI) and Rent Index (ZORI)
- City dropdown: view all cities or filter to one (Miami, Orlando, Tampa, Jacksonville, Naples)

## Planned visuals (in progress)
Florida housing map, bar chart of pre/post growth, heat map, before/after dumbbell chart, and a line chart of the COVID transition. Only the D3 line chart above is finished so far.

## Files
- `index.html` – page layout and dropdown controls
- `main.js` – loads the CSVs and draws the chart with D3
- `style.css` – styling
- `FL_ZHVI_2017_onwards.csv` – home value data
- `FL_ZORI_2017_onwards.csv` – rent data
- `FL_quarterly_master.csv`, `FL_city_pre_post_summary.csv`, `build_master_quarterly.py` – see Data section

## How to Run Locally
1. Clone the repo: `git clone https://github.com/TaiSCheng/python-final-project.git`
2. Open a terminal in the project folder.
3. Start a local server:
   - Windows: `py -m http.server 8000`
   - Mac/Linux: `python3 -m http.server 8000`
4. Open http://localhost:8000/ in your browser.

The page must be opened through the server. Double-clicking `index.html` won't load the CSV files.

## Team Workflow
1. Pull the latest code: `git pull origin main`
2. Make your own branch: `git checkout -b your-branch-name`
3. Commit and push your branch, then open a pull request on GitHub for the group to review.


## Team (Group 6)
Tai Cheng - data cleaning; Muhammad Mohsin - analysis and features; Julianna Walas - interactive visuals; Jacob Buckner - geographic/regional analysis; Ryen Van - repo and README; Hayden Jose - video.

## AI assistance disclosure
The quarterly dataset script (`build_master_quarterly.py`) was written with help from Claude (Anthropic) and reviewed by the team. 
