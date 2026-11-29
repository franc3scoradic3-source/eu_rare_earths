"""
Map of the EU countries most exposed to Chinese rare-earth magnets.
"""

import streamlit as st

from rare_earths.cleaning import load_table
from rare_earths.metrics import CHINA, china_share, industry_exposure
from rare_earths.plots import COUNTRY_NAMES, plot_country_map

# The three measures of the selector: column, title of the map, unit.
MEASURES = {
    "China's share": (
        "china_share_pct",
        "How much each country depends on China",
        "% of extra-EU imports",
    ),
    "Imports from China": (
        "imports_meur",
        "Where the Chinese magnets arrive",
        "million euros",
    ),
    "Exposure of industry": (
        "exposure",
        "Which industries are the most exposed",
        "euros of Chinese magnets per 1,000 euros of value added",
    ),
}
# Below this value the share of a country is too noisy to compare.
MIN_IMPORTS_MEUR = 1


@st.cache_data
def load(name):
    """Read a clean table once: the next runs reuse it."""
    return load_table(f"data/clean/{name}.csv")


st.title("EU countries")

countries = load("magnets_countries")
value_added = load("value_added")

col_map, col_panel = st.columns([3, 1])

# --- Panel on the right ---
with col_panel:
    with st.container(border=True):
        choice = st.radio("Show", list(MEASURES))
        column, title, unit = MEASURES[choice]
        exposure = industry_exposure(countries, value_added)
        if choice == "Exposure of industry":
            years = sorted(exposure["period"].unique())
        else:
            years = sorted(countries["period"].unique())
        year = st.selectbox("Year", years, index=len(years) - 1)

# One row per country, with the three measures.
in_year = countries[countries["period"] == year]
shares = china_share(in_year, "value_eur")
imports = in_year[in_year["partner"] == CHINA].assign(
    imports_meur=lambda table: table["value_eur"] / 1e6
)
table = shares.merge(imports[["reporter", "imports_meur"]], on="reporter")
table = table.merge(
    exposure[exposure["period"] == year][["reporter", "exposure"]],
    on="reporter",
    how="left",
)
table = table.assign(china_share_pct=table["china_share"] * 100)
if choice == "China's share":
    table = table[table["imports_meur"] >= MIN_IMPORTS_MEUR]
table = table.dropna(subset=[column])

with col_map:
    st.plotly_chart(plot_country_map(table, column, title), width="stretch")
    st.caption(f"{choice}, {year}: {unit}. Grey: outside the EU or no data.")

with col_panel:
    with st.container(border=True):
        st.markdown("**Top 5**")
        top = table.nlargest(5, column)
        for _, row in top.iterrows():
            name = COUNTRY_NAMES[row["reporter"]]
            st.markdown(f"{name} · {row[column]:.1f}")

st.caption(
    "Sources: Eurostat Comext (rare-earth magnets, CN 85051110) and national "
    "accounts (nama_10_a64, value added of sectors C27–C30). Luxembourg, "
    "Ireland and Malta have no complete value added."
)
