# Florida Housing Market Dynamics (2017–2025)

Interactive D3.js line chart comparing home values (Zillow ZHVI) and rents (Zillow ZORI) for major Florida cities before and after COVID. Group project for COP 4283.

## Features
- Metric dropdown: switch between Home Value Index (ZHVI) and Rent Index (ZORI)
- City dropdown: view all cities or filter to one (Miami, Orlando, Tampa, Jacksonville, Naples)

## Files
- `index.html` – page layout and dropdown controls
- `main.js` – loads the CSVs and draws the chart with D3
- `style.css` – styling
- `FL_ZHVI_2017_onwards.csv` – home value data
- `FL_ZORI_2017_onwards.csv` – rent data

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
