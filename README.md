# MerTerre · Cleanup planning and measured waste

> **The problem:** Plan cleanups, log completed weigh-ins and inspect locations on a map. The app separates scheduled actions from completed work.
>
> **See it:** [Desktop dashboard](docs/screenshots/dashboard-desktop.png) · [Record screen](docs/screenshots/record-desktop.png) · [Mobile dashboard](docs/screenshots/dashboard-mobile.png) · [Source code](https://github.com/enoGuarana/MerTerre-Impact-Dashboard)

## What works

- Add and correct records in a local Streamlit interface backed by SQLite.
- Filter by date and relevant operational fields; export the current selection to CSV.
- Switch to **Explore demo** to inspect fictional examples without writing them to the operational database.
- Duplicate submissions are ignored. CSV imports, where available, are validated as a batch before saving.

## Metrics and evidence

Kilograms removed in completed actions, number of completed actions, planned actions and kilograms per team work hour. Indicators follow the selected date and filters and reflect the current record state. They are calculated from local operator-entered data; there is no independent organizational audit. A missing record does not prove that no activity occurred.

**Limits:** Coordinates and weights are entered by an operator. Demo data is fictional, not official NGO impact. The hosted Streamlit demo may lag behind this repository.

## Run locally

Python 3.12+ is recommended. Validated on Python 3.14.

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m streamlit run app.py --server.address 127.0.0.1
```

Open the local URL printed by Streamlit, usually http://127.0.0.1:8501. The database starts empty at `data/operations.sqlite3`. Set `APP_DB` to use another path; back up the database with the app stopped.

## Data handling and next steps

The map tiles require internet access. Data entry, local storage and CSV export work locally. This is a local operator prototype. Shared or internet use still requires authentication, role-based access, managed persistence, backups and a retention policy. No production deployment is confirmed.

The [historical notebook prototype](impact-prototype.ipynb) uses fictional English-language data. The Streamlit app above is the maintained operational prototype.

## Screens

The screenshots use **fictional demo records**:

![Desktop impact dashboard](docs/screenshots/dashboard-desktop.png)

![Add or edit record](docs/screenshots/record-desktop.png)

[Mobile dashboard](docs/screenshots/dashboard-mobile.png)

## Run the existing checks

```powershell
.venv/Scripts/python -m pip install -r requirements-dev.txt
.venv/Scripts/python -m pytest -q
```

The checks cover persistence, duplicate submissions, corrections, atomic imports, date and numeric validation, metric formulas, CSV export and the Streamlit flow. The workshop app also checks image validation and storage. Test databases are temporary.
