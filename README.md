# Interactive BI Dashboard

A portfolio-ready Streamlit dashboard built from the supplied synthetic Data Analytics Dashboard Pack.

## Features
- Total Revenue
- Active Users
- Churn Rate
- Average Ticket Size
- Date, Region, and Traffic Source filters
- Traffic trend
- Source and regional analysis
- Customer churn by contract
- Checkout A/B test comparison
- Regional market opportunity map

## Data cleaning
- Removed duplicate customer IDs from the churn dataset.
- Filled missing customer Region values with `Unknown`.
- Converted non-numeric `TotalChargesINR` values such as `unknown` to 0.
- Converted date/time and geographic fields to suitable types.
- The four supplied datasets do not share a reliable common transaction key, so they are analyzed independently rather than artificially joined.
- The web traffic data has no Category field; Traffic Source is used as the acquisition filter.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Assignment submission
Record a 2–3 minute walkthrough showing the KPI cards, filters, charts, A/B test section, and regional map. Optionally deploy to Streamlit Community Cloud and submit the public URL.

All data is synthetic and intended for learning/demo purposes.
