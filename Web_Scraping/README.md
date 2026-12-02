# Programming Languages Salary Analysis | Python Web Scraping

A Python web scraping project that extracts programming language names and reported average annual salaries from an HTML table and exports the results to CSV.

## Tools
- Python, Requests, BeautifulSoup, Pandas, Jupyter Notebook

## Workflow
1. Download the HTML page using Requests.
2. Parse the HTML with BeautifulSoup.
3. Extract language names and salary values from table rows.
4. Exclude the repeated header row and build a Pandas DataFrame.
5. Export the data to CSV without an additional index column.

## Results
![Web Scraping Output](./output.png)

The supplied sample contains 10 programming languages. Swift has the highest reported salary ($130,801) in this sample. These are historical educational sample values, not current market salary estimates. Salary values are retained as formatted strings.

[View extracted CSV](popular-languages.csv) | [View notebook](Web-Scraping-Lab.ipynb)

## Run locally
```bash
pip install -r requirements.txt
jupyter notebook Web-Scraping-Lab.ipynb
```
Run all cells with an internet connection to regenerate the CSV.

## Source and attribution
[IBM Skills Network sample dataset](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DA0321EN-SkillsNetwork/labs/datasets/Programming_Languages.html). Completed as an educational lab. Original notebook: Ramesh Sannareddy; contributor: Rav Ahuja; copyright 2020 IBM Corporation, MIT License as stated in the original notebook. Original attribution is retained.
