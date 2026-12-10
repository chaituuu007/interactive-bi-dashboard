# Interactive BI Dashboard


<p align="center">
  <img src="assets/project-overview.svg" alt="interactive bi dashboard project overview" width="100%">
</p>


<p align="center">
  <img src="assets/project-overview.svg" alt="interactive bi dashboard project overview" width="100%">
</p>

A Streamlit portfolio dashboard that brings together four synthetic datasets to demonstrate KPI reporting, traffic analysis, churn segmentation, A/B experiment comparison and regional market visualization.

## Dashboard sections

- KPI cards: revenue, registered users, churn rate and average order ticket size
- Website traffic trend by date
- Sessions by traffic source and region
- Customer churn rate by contract type
- Checkout conversion rate and revenue by experiment variant
- Regional market opportunity map

## Data handling

The app reads four prepared CSV files from the `data/` directory:

- `web_traffic_clean.csv`
- `customer_churn_clean.csv`
- `regional_market_clean.csv`
- `checkout_ab_test_clean.csv`

The datasets are analyzed independently because they do not share a reliable common transaction key. The date, region and traffic-source filters apply to the web-traffic section; they do not filter the other source datasets.

The registered-user KPI counts unique traffic sessions where `Registered` is `Yes`. Revenue and average ticket size are calculated from checkout experiment rows with a positive order value. Churn rate is calculated from the customer dataset.

## Tech stack

- Python
- Streamlit
- Pandas
- Plotly

## Run locally

From the repository root:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies and start the dashboard:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit in your browser.

## Suggested walkthrough

1. Review the KPI cards.
2. Change the traffic date range, region and source filters.
3. Compare traffic sources and regional sessions.
4. Inspect churn by contract type.
5. Compare checkout conversion and revenue by variant.
6. Explore the regional market map.

## Important limitations

All included data is synthetic and intended for learning and demonstration. The KPIs are calculated from separate datasets and should not be interpreted as a unified company-wide financial report. The regional opportunity map is exploratory, not a real-world forecast.

## Future improvements

- Add a data dictionary and source-to-metric definitions.
- Add input validation and friendly error messages for missing files/columns.
- Include a deployment link after the app is deployed.
- Add screenshots or a short demo GIF after capturing the working dashboard.
