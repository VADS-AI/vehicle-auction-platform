# Vehicle Auction Decision System

A Flask and Jinja starter for the Weekly Auction Shortlist dashboard.

## Run locally

Install Python 3.9 or later. Open the extracted project folder in VS Code and run these commands in its terminal.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m flask --app app run
```

On macOS or Linux, use `python3 -m venv .venv` and replace `.\.venv\Scripts\python.exe` with `.venv/bin/python` in the last two commands. Open [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Try the dashboard

- Select an auction, make/model, or mileage limit and click **Apply**.
- Click a vehicle name or thumbnail for its valuation, cost breakdown, and comparable sales.
- Select **Export CSV** to download the vehicles matching the current filter selections.

The five vehicles, resale estimates, comparable sales, review count, and buying budget are demo data. The dashboard uses vehicle photos from the supplied mockup. The sidebar shows future sections for context. CSV import, authentication, model inference, and MySQL are outside this starter.

The maximum bid is estimated resale minus buyer fees, transport, reconditioning, and target profit, with a floor of zero. Estimated profit uses the current bid. GO meets the target. CAUTION earns at least 70% of the target. PASS falls below that threshold.

## Project files

- `app.py` handles filters, vehicle selection, and CSV export.
- `sample_data.py` defines vehicle records and bid calculations. Replace the sample collection with records loaded from the planned API or MySQL when the backend is ready.
- `templates/shortlist.html` renders the dashboard.
- `static/` contains the stylesheet and demo photos.
