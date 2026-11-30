# Automobile Sales Analysis During Economic Recessions

An exploratory data analysis and interactive dashboard project built with Python, Pandas, Matplotlib, Seaborn, Plotly and Dash.

## Project Overview

This project investigates how economic recessions affect automobile sales for XYZAutomotives, a fictional automotive company. The objective is to transform historical sales and economic indicators into clear visual insights that support business decision-making.

The project was developed as the final assignment of IBM's **Data Visualization with Python** course on Coursera.

## Business Questions

- How do automobile sales change during recessions compared with non-recession periods?
- Which vehicle categories are more resilient during economic downturns?
- How do advertising expenditure, seasonality, consumer confidence and vehicle prices relate to sales?
- How do GDP and unemployment vary alongside automobile sales?
- How can an interactive dashboard make these patterns accessible to stakeholders?

## Dataset

The [automobile sales dataset](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/d51iMGfp_t0QpO30Lym-dw/automobile-sales.csv) is provided by IBM Skills Network. It is synthetic and intended for educational analysis, not actual market forecasting.

The assignment identifies recession periods in 1980, 1981–1982, 1991, 2000–2001, late 2007–mid-2009 and February–April 2020.

| Variable | Description |
|---|---|
| `Date` | Month-end observation date |
| `Year`, `Month` | Time attributes |
| `Recession` | 1 = recession; 0 = non-recession |
| `Automobile_Sales` | Number of vehicles sold |
| `GDP` | GDP per capita in USD |
| `unemployment_rate` | Monthly unemployment rate |
| `Consumer_Confidence` | Synthetic consumer confidence index |
| `Seasonality_Weight` | Seasonal sales weight; 1 represents neutral seasonality |
| `Price` | Average vehicle price |
| `Advertising_Expenditure` | Company advertising expenditure |
| `Vehicle_Type` | Vehicle category |
| `Competition` | Market competition indicator |

Vehicle categories: SuperMiniCar, SmallFamilyCar, MediumFamilyCar, ExecutiveCar and Sports.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming and analysis |
| Pandas | Filtering, grouping and aggregation |
| Matplotlib | Static charts and customization |
| Seaborn | Statistical and comparative visualizations |
| Plotly Express | Interactive charts |
| Dash | Web dashboard, layout and callbacks |
| Jupyter Notebook | Exploratory analysis and documentation |

## Part 1 — Exploratory Data Analysis

The analysis uses filtering, `groupby()`, `mean()`, `sum()`, `agg()` and `reset_index()` to prepare data for visualization.

| Task | Visualization | Analytical purpose |
|---|---|---|
| 1.1 | Line chart | Track average automobile sales by year |
| 1.2 | Dual-series line chart | Compare advertising expenditure and sales in non-recession periods |
| 1.3 | Grouped bar chart | Compare average sales by vehicle type and economic condition |
| 1.4 | Side-by-side line charts | Compare GDP trends during recession and non-recession periods |
| 1.5 | Bubble chart | Explore monthly sales and seasonality weights outside recessions |
| 1.6 | Scatter plots | Explore consumer confidence and vehicle price relationships with recession sales |
| 1.7 | Pie chart | Compare advertising expenditure shares across economic conditions |
| 1.8 | Pie chart | Examine advertising expenditure by vehicle type during recessions |
| 1.9 | Line chart | Explore unemployment and sales by vehicle type during recessions |

### Example: Comparing vehicle sales across economic conditions

```python
sales = df.groupby(['Recession', 'Vehicle_Type'])['Automobile_Sales'].mean().reset_index()
sns.barplot(data=sales, x='Recession', y='Automobile_Sales', hue='Vehicle_Type')
plt.xticks([0, 1], ['Non-Recession', 'Recession'])
plt.show()
```

## Part 2 — Interactive Dashboard

The **Automobile Sales Statistics Dashboard** provides two report modes through interactive dropdown menus.

### Recession Period Statistics

- Average automobile sales by recession year (line chart).
- Average sales by vehicle type (bar chart).
- Advertising expenditure share by vehicle type (pie chart).
- Average sales by unemployment rate and vehicle type (bar chart).

![[Recession Period Statistics](images/RecessionReportgraphs.png)](https://github.com/RaziehSh1987/AI-Data-Analyst---Npower-Canada/blob/main/Data_Visualization/RecessionReportgraphs.png)

### Yearly Statistics

- Average yearly automobile sales across the full dataset (line chart).
- Total monthly automobile sales (line chart).
- Average sales by vehicle type for the selected year (bar chart).
- Total advertising expenditure by vehicle type for the selected year (pie chart).

![[Yearly Statistics](images/YearlyReportgraphs.png)
](https://github.com/RaziehSh1987/AI-Data-Analyst---Npower-Canada/blob/main/Data_Visualization/YearlyReportgraphs.png)
### How the Dashboard Works

| Dash component | Function |
|---|---|
| `dash.Dash(__name__)` | Initializes the application |
| `html.Div()` | Organizes dashboard components |
| `html.H1()` | Displays the dashboard title |
| `dcc.Dropdown()` | Allows report and year selection |
| `dcc.Graph()` | Displays interactive Plotly figures |
| `@app.callback()` | Registers reactive functions |
| `Input()` | Identifies properties that trigger updates |
| `Output()` | Identifies properties to update |

The year dropdown is enabled only when **Yearly Statistics** is selected. Selecting a report type or year triggers the output callback, which prepares the relevant data and returns the charts.

```python
@app.callback(
    Output('select-year', 'disabled'),
    Input('dropdown-statistics', 'value')
)
def update_input_container(selected_statistics):
    return selected_statistics != 'Yearly Statistics'
```

## Key Findings

- Average sales are substantially lower during recessions across all five vehicle categories.
- SuperMiniCar records the highest average sales during recession periods, suggesting smaller vehicles may be more resilient in this synthetic dataset.
- ExecutiveCar and Sports are the two lowest-selling categories in both economic conditions.
- Advertising expenditure and sales sometimes move together during non-recession periods, but their trends are not consistently aligned.
- GDP fluctuates in both economic conditions; the plots alone do not establish a causal relationship with sales.

## Business Implications

The findings suggest that an automotive business could investigate smaller-vehicle demand during downturns, monitor economic indicators when planning inventory, and evaluate advertising effectiveness by vehicle category. These are hypotheses for further investigation, not validated recommendations based on real market data.

## Suggested Repository Structure

```text
automobile-sales-recession-analysis/
├── README.md
├── requirements.txt
├── notebooks/
│   └── Automobile_Sales_Analysis.ipynb
├── dashboard/
│   └── app.py
└── images/
    ├── RecessionReportgraphs.png
    └── YearlyReportgraphs.png
```

## Installation and Usage

Install the dependencies:

```bash
pip install pandas matplotlib seaborn plotly dash more-itertools jupyter
```

Run the dashboard from the repository root:

```bash
python dashboard/app.py
```

Open `http://127.0.0.1:8050` in a browser. Select a report type and, for yearly statistics, a year. Internet access is required by the supplied code to load the dataset.

## Limitations and Future Improvements

- The data is synthetic, so the findings cannot be generalized to real automobile markets.
- Visual relationships do not establish causation.
- The current dashboard code aggregates monthly sales across all years. A future improvement is to use the selected year's filtered data for the monthly chart, as specified in the assignment.
- The year dropdown could be generated dynamically from available dataset years.
- Additional improvements could include responsive layouts, KPI cards and statistical correlation analysis.

## Skills Demonstrated

Data wrangling, exploratory data analysis, time-series visualization, categorical comparison, data storytelling, interactive dashboard development, reactive programming and communication of business insights.

## Acknowledgments

IBM Skills Network and Coursera — Data Visualization with Python. This educational portfolio project is based on the course's final assignment and supplied synthetic dataset.
