# EU dependence on Chinese rare-earth magnets

Rare-earth permanent magnets drive electric motors, wind turbines, cars and
industrial machines, and China produces almost all of them. In April 2025
China started to require a licence to export several rare earths. This
project measures, with the public trade data of Eurostat, how much the EU
depends on China for these magnets, and how this changed after the
restrictions.

## Research questions and results

| Question | Result |
|---|---|
| 1. How much does the EU depend on China today? | About **93%** of the value of the magnets bought outside the EU comes from China (2023–2025), against a limit of 65% in the Critical Raw Materials Act. The HHI of the suppliers is about **8,600**, equal to 1.2 equivalent suppliers. |
| 2. Has the EU diversified its suppliers since 2010? | No: for all metal permanent magnets (CN 850511), China's share rose from 73% in 2010 to 88% in 2025, **+1 point per year**, and the HHI by **186 points per year** (p-values below 0.001). |
| 3. What changed with the restrictions of April 2025? | Imports from China, in tonnes, fell from June to August 2025 (**−33%** in July, compared with July 2024), then came back to record levels: the restrictions delayed the purchases rather than cutting them. Other suppliers did not replace China. |
| 4. Which EU countries are the most exposed? | Germany imports the most, but compared with the size of the industry that uses the magnets, the most exposed countries are **Hungary** (5.0 euros of Chinese magnets per 1,000 euros of value added, against 1.1 for Germany), Slovenia and Poland. |

## Data

All the data come from two public APIs of Eurostat, which need no key:

- **Comext**, dataset DS-045409: EU imports by product, partner and
  period, in value (euros) and quantity (units of 100 kg);
- **National accounts**, dataset `nama_10_a64`: the value added of the
  sectors that use the magnets (C27 electrical equipment, C28 machinery,
  C29 motor vehicles, C30 other transport equipment), in millions of
  euros.

| Product code | Content | Years used | Used for |
|---|---|---|---|
| CN 85051110 | Permanent magnets containing neodymium, praseodymium, dysprosium or samarium (rare-earth magnets) | from 2023 | questions 1, 3, 4 |
| CN 850511 | All permanent magnets of metal, with or without rare earths | 2010–2025 | question 2 |

The raw answers of the APIs were downloaded between 11 and 23 November
2026. Eurostat revises the recent data, so a new download may give
slightly different numbers.

Notes on the data:

- **China's share** divides the imports from China by the Eurostat total
  of the countries outside the EU (`EXT_EU`). The sum of the single
  countries matches this total almost exactly (gap below 0.15%); the HHI
  uses the sum, so that the shares add up to exactly 1.
- **2019 anomaly:** in CN 850511, the tonnes from China jump to almost
  four times the usual level while the value barely moves, most likely a
  recording error. The long trend uses the value in euros.
- **Value added:** Greece is `EL` in the national accounts and `GR` in
  Comext. Ireland, Luxembourg and Malta are left out of the exposure,
  because their value added is incomplete or missing.
- **Limits:** magnets inside imported products (motors, cars, turbines) are
  not visible in these codes, so the real dependence is larger. The
  monthly data of 2025 and 2026 are provisional.

## Project structure

```text
eu_rare_earths/
├── rare_earths/           # the package: all the logic of the analysis
│   ├── data_loader.py     # requests to the Eurostat APIs
│   ├── cleaning.py        # from the JSON answers to clean tables
│   ├── metrics.py         # China's share, HHI, trends, exposure
│   └── plots.py           # charts (matplotlib) and map (Plotly)
├── notebooks/
│   └── eu_rare_earths_walkthrough.ipynb   # the analysis, step by step
├── app.py                 # Streamlit app: entry point
├── pages/                 # Streamlit app: one file per page
├── .streamlit/            # Streamlit app: theme
├── data/
│   ├── raw/               # API answers (not on GitHub, made by the notebook)
│   └── clean/             # clean tables (CSV), used by notebook and app
└── requirements.txt
```

The notebook and the app only call the functions of the package: none of
the modules imports Streamlit.

## Setup

The project uses Python 3.13. From the project folder:

```bash
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

**Notebook.** From the project folder, open
`notebooks/eu_rare_earths_walkthrough.ipynb` (in Jupyter Lab, with
`jupyter lab`, or in VS Code) and run all the cells from the top. The
first run downloads the data from Eurostat into `data/raw/` and saves
the clean tables in `data/clean/`; without an internet connection, the
notebook uses the clean tables already included in the repository. The
interactive map is not shown on GitHub: run the notebook to see it.

**App.** From the project folder:

```bash
streamlit run app.py
```

The app has four pages: an overview, the dependence since 2010, the 2025
restrictions and a map of the EU countries.

## Use of AI

I used Claude (Anthropic) as a tutor throughout the project. Together we
looked for solutions, and it helped me understand how the functions I
wanted to use work. It also helped me find the best free datasets for the
analysis, and choose the most suitable statistical measures of the EU
dependence on China. Finally, it gave me immediate feedback on the style of
the charts and of the Streamlit app.
