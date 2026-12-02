# 🌊 MerTerre Impact Dashboard

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://merterre-impact-dashboard.streamlit.app/)
![Python](https://img.shields.io/badge/python-3670A0?style=flat&logo=python&logoColor=ffdd54)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

Prototype dashboard built as a volunteer during a visit to Marseille, to show the NGO **MerTerre** how its *Zéro Déchet Sauvage* / *Adopt'1 Spot* data could be explored on a map.

**▶ Live demo:** https://merterre-impact-dashboard.streamlit.app/

> **Scope:** this is a proof of concept. The five locations and waste figures in `app.py` are illustrative sample data, not MerTerre's official records.

## What it shows

- **Interactive map (Folium):** adopted spots around Marseille and Les Calanques, colour-coded by status (adopted, action scheduled, needs action), with a popup per location.
- **Waste breakdown (Plotly):** kilograms collected per location, coloured by main waste type (plastic, glass, metal, cigarette butts).
- **Tablet-friendly layout:** a single wide page meant to be opened in the field.

## Run locally

```bash
git clone https://github.com/enoGuarana/MerTerre-Impact-Dashboard
cd MerTerre-Impact-Dashboard
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Streamlit app: sample data, map and chart |
| `ProjetoMERTERRE.ipynb` | Exploration notebook |
| `requirements.txt` | Dependencies (Streamlit, Pandas, Folium, streamlit-folium, Plotly) |

## Next steps

- Load real collection data from a CSV or the NGO's export instead of the embedded sample.
- Filters by date, waste type and status.
- Aggregated indicators (total kg, spots adopted over time).

## License

MIT
