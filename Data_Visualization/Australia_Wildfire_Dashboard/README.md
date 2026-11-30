# Australia Wildfire Statistics Dashboard

An interactive Python dashboard for exploring historical wildfire activity across Australian regions and years. Developed as a hands-on practice project in IBM's Data Visualization with Python course on Coursera.

## Project objectives

- Explore monthly estimated fire area and satellite pixel counts for presumed vegetation fires.
- Compare seasonal patterns within a selected region and year.
- Build an interactive web application with Plotly and Dash.

## Dashboard preview

<!-- Upload images/wildfire_dashboard.png and uncomment the following line to display your actual screenshot. -->
<!-- ![Australia Wildfire Dashboard](images/wildfire_dashboard.png) -->

## Dataset

[Historical Wildfires CSV — IBM Skills Network](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/Historical_Wildfires.csv)

| Field | Purpose |
|---|---|
| Date | Observation date |
| Region | Australian region code |
| Estimated_fire_area | Estimated fire area |
| Count | Pixel count for presumed vegetation fires |
| Month | Month name derived from Date |
| Year | Year derived from Date |

## Dashboard features

- Region selection using radio buttons (seven Australian regions).
- Year selection using a dropdown populated from the dataset.
- Two interactive charts that update automatically when either selection changes.
- Plotly hover information and chart controls.

### Monthly average estimated fire area

A pie chart shows each month's share of the sum of monthly mean estimated fire areas for the selected region and year. This is not a share of total annual burned area.

### Monthly average pixel count

A bar chart compares mean pixel counts for presumed vegetation fires across months. Pixel counts are not counts of individual wildfire incidents.

## Technical workflow

1. Load the historical CSV using Pandas.
2. Extract month names and years from the date column.
3. Build the dashboard layout with `html.Div`, `html.H1`, `dcc.RadioItems`, and `dcc.Dropdown`.
4. Register a callback with two inputs (region and year) and two outputs (chart containers).
5. Filter observations by region and year, then calculate monthly means with `groupby()`.
6. Create figures with `px.pie()` and `px.bar()` and return them as `dcc.Graph` components.

```mermaid
flowchart LR
    A[Region and year selection] --> B[Dash callback]
    B --> C[Filter and aggregate with Pandas]
    C --> D[Plotly pie chart]
    C --> E[Plotly bar chart]
```

## Technologies

| Tool | Purpose |
|---|---|
| Python | Application logic |
| Pandas | Data preparation and aggregation |
| Plotly Express | Interactive visualizations |
| Dash | Web layout and reactive callbacks |

## Run locally

Install Python 3 and run these commands from the project directory:

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:8050` in your browser. Internet access is required to load the remote dataset.

## Analytical interpretation

The dashboard helps users identify months with relatively high estimated fire area or pixel counts and compare patterns by changing the selected region and year. Specific peak months and regional differences should be verified against the displayed data before drawing conclusions.

## Limitations and future improvements

- Month names are grouped alphabetically in the original code; chronological ordering would improve readability.
- Add explicit handling for empty selections and missing data.
- Consider a line chart for comparing monthly fire-area trends over time.
- The application is a historical exploratory tool, not a real-time fire monitoring or forecasting system.

## Repository structure

```text
Australia_Wildfire_Dashboard/
├── README.md
├── app.py
└── requirements.txt
```

## Acknowledgments

Based on the IBM Skills Network Australia wildfire dashboard practice lab, Data Visualization with Python (Coursera). The lab template and dataset are credited to IBM and their respective authors. This repository documents a learning project.
