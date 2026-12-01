# Florida Housing Market Dynamics (2017–2025)

Group project for COP 4283 (Data Science Programming). We compare home values (Zillow ZHVI) and rents (Zillow ZORI) for Florida cities before and after COVID, using a D3.js line chart and five interactive Vega-Lite visuals (map, transition line chart, heat map, bar chart, dumbbell chart).

## Data
Source: Zillow Research public data (ZHVI home value index, ZORI observed rent index), city level, Florida only, 2017 onward (data runs through Sept 2026).

| File | What it is |
|---|---|
| `FL_ZHVI_2017_onwards.csv` | Cleaned monthly home values (long format, one row per city per month) |
| `FL_ZORI_2017_onwards.csv` | Cleaned monthly rents (long format) |
| `FL_quarterly_master.csv` | Quarterly master dataset, one row per city per quarter (see columns below) |
| `FL_city_pre_post_summary.csv` | One row per city: average value and rent before vs. after COVID, with % change |
| `clean_zillow_data.py` | Step 1: cleans the raw Zillow files into the two cleaned monthly CSVs above |
| `build_master_quarterly.py` | Step 2: builds the two quarterly files above from the cleaned monthly CSVs |
| `build_dashboard_data.py` | Script that builds the small chart data files used by the visual pages (see Visuals) |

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

### Rebuild everything from the raw data
The raw Zillow files are not in this repo (the home value file is about 94 MB). Download the city-level ZHVI and ZORI files from Zillow Research (zillow.com/research/data) and put them in the same folder as the scripts, then run them in order:

    pip install pandas
    python clean_zillow_data.py
    python build_master_quarterly.py
    python build_dashboard_data.py

`clean_zillow_data.py` keeps Florida only, turns the monthly columns into rows (`melt`), keeps 2017 onward, and drops rows with no value. Running it reproduces the two cleaned CSVs in this repo exactly.

### Rebuild only the quarterly files
    pip install pandas
    python build_master_quarterly.py
Run it in the folder that holds the two cleaned monthly CSVs. Uses pandas only (`merge`, `to_period('Q')`, `groupby().agg()`, `pct_change`, `cut`).

## D3 line chart (`index.html`)
- Metric dropdown: switch between Home Value Index (ZHVI) and Rent Index (ZORI)
- City dropdown: view all cities or filter to one (Miami, Orlando, Tampa, Jacksonville, Naples)

## Visuals (Vega-Lite)
Five pages, each with one chart. Run `python3 -m http.server 8000` (Windows: `py -m http.server 8000`) and open them at http://localhost:8000/:
- `visual_1_map.html` - Florida county map with a quarter slider
- `visual_2_transition.html` - home value and rent indexed to 2019 Q4 = 100, with a city dropdown
- `visual_2b_cities_hover.html` - all 25 cities as lines, hover to highlight one (home value or rent dropdown)
- `visual_3_heatmap.html` - year-over-year home value growth by city and quarter
- `visual_4_bar.html` - pre- to post-COVID growth by city (home value or rent dropdown)
- `visual_5_dumbbell.html` - before/after average home value, with a minimum-value slider

The data files they read are built by `build_dashboard_data.py` from the quarterly master file: `FL_top25_pre_post.csv`, `FL_county_quarterly.csv`, `FL_heatmap_top25.csv`, `FL_transition_index.csv`. County values are the equal-weight average of the cities in each county. Each page's code is commented with the lecture it comes from.

## Files
- `index.html` – page layout and dropdown controls
- `main.js` – loads the CSVs and draws the chart with D3
- `style.css` – styling
- `FL_ZHVI_2017_onwards.csv` – home value data
- `FL_ZORI_2017_onwards.csv` – rent data
- `FL_quarterly_master.csv`, `FL_city_pre_post_summary.csv`, `build_master_quarterly.py` – see Data section
- `visual_*.html`, `FL_top25_pre_post.csv`, `FL_county_quarterly.csv`, `FL_heatmap_top25.csv`, `FL_transition_index.csv`, `build_dashboard_data.py` – see Visuals section

## Notes and limitations
- Pre-COVID and post-COVID averages are the mean of each city's quarterly averages (2017-2019 and 2021-2025). Using monthly values instead changes a few tiny towns by up to 1 percentage point and does not change any of the 25 charted cities.
- The bar, dumbbell, heat map and transition charts cover the 25 largest Florida cities (Zillow size rank) that have both pre- and post-COVID home values.
- County map values are the equal-weight average of the cities Zillow lists in each county, not an official county index. Six counties are based on a single city.
- Rent data exists for about 300 of the 560 cities, so rent views show fewer cities, and the Florida rent average uses 22-24 cities depending on the quarter.
- A few small, very expensive places (for example Boca Grande, Manalapan, Jupiter Inlet Colony) show 60-70% year-over-year growth in 2022 Q2. These are real Zillow values. The map's color scale is capped at $700k so they do not wash out the other counties.
- The calculations were checked against Zillow's raw files: every cleaned value matched the raw data, and the quarterly averages and growth rates were recomputed independently.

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
The cleaning script (`clean_zillow_data.py`) is the team's original cleaning code, tidied and commented with help from Claude (Anthropic). The quarterly dataset script (`build_master_quarterly.py`), the dashboard data script (`build_dashboard_data.py`), and the five Vega-Lite visual pages (`visual_*.html`) were written with help from Claude (Anthropic) and reviewed by the team. 
