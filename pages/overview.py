"""
The key numbers of the EU dependence on Chinese rare-earth magnets.
"""

import streamlit as st

from rare_earths.cleaning import load_table
from rare_earths.metrics import china_share, hhi
from rare_earths.plots import CRMA_LIMIT


@st.cache_data
def load(name):
    """Read a clean table once: the next runs reuse it."""
    return load_table(f"data/clean/{name}.csv")


st.title("EU dependence on Chinese rare-earth magnets")
st.markdown(
    "Permanent magnets made with rare earths drive electric cars, wind "
    "turbines and industrial motors. Almost all of those that the EU buys "
    "outside its borders come from China."
)

magnets = load("magnets")
partners = load("magnets_partners")
share = china_share(magnets, "value_eur")["china_share"].iloc[-1] * 100
index = hhi(partners, "value_eur")["hhi"].iloc[-1]
year = magnets["period"].max()

# --- Key numbers ---
col_share, col_hhi, col_suppliers = st.columns(3)
col_share.metric(
    f"China's share of extra-EU imports, {year}",
    f"{share:.0f}%",
    delta=f"+{share - CRMA_LIMIT:.0f} points above the EU target of 65%",
    delta_color="inverse",
)
col_hhi.metric(
    "Concentration of suppliers (HHI)",
    f"{index:,.0f}",
    delta="highly concentrated above 2,500",
    delta_color="off",
)
col_suppliers.metric(
    "Equivalent number of suppliers",
    f"{10000 / index:.2f}",
    delta="as if the EU bought from one country",
    delta_color="off",
)

st.divider()

# --- The project ---
st.header("Why it matters")
st.markdown(
    """
Rare earths are a group of seventeen metals. Some of them, such as
neodymium, praseodymium, dysprosium and terbium, make the strongest
permanent magnets known. These magnets are inside the motors of electric
cars, the generators of wind turbines, industrial robots, drones and many
defence systems: they are one of the building blocks of the green and
digital transition.

China mines most of the world's rare earths, and refines and turns into
magnets an even larger part of them. Europe produces almost none: it
depends on imports, and above all on China. When a single country supplies
almost everything, trade becomes a lever of political pressure, what
political scientists call *weaponized interdependence*. China already used
it in 2010, when it stopped exports to Japan for two months, and again in
April 2025, when it made exports of seven rare earths and of the magnets
that contain them subject to a licence.

The EU answered with the **Critical Raw Materials Act** (2024): by 2030, no
single country outside the EU should supply more than **65%** of a strategic
raw material.
"""
)

st.header("From the mine to the motor")
st.markdown(
    "Rare earths travel a long way before they end up in a car or a wind "
    "turbine. China controls every step, and above all the last ones."
)
# The value chain, drawn as a diagram: red where China dominates.
st.graphviz_chart(
    """
    digraph {
        rankdir=LR;
        node [shape=box, style="rounded,filled", fontname="Helvetica",
              fillcolor="#F4F5F7", color="#A3ADBB", fontcolor="#222222"];
        edge [color="#A3ADBB"];
        mine [label="Mining\nrare-earth ores"];
        refining [label="Separation and refining\noxides and compounds",
                  fillcolor="#E6A39B"];
        metals [label="Metals and alloys", fillcolor="#E6A39B"];
        magnets [label="Permanent magnets\nNdFeB, SmCo",
                 fillcolor="#D62828", fontcolor="white", color="#D62828"];
        uses [label="Electric motors\ncars, wind turbines,\nrobots, defence"];
        mine -> refining -> metals -> magnets -> uses;
    }
    """
)
st.caption(
    "The darker the red, the larger the share of China. This app follows "
    "the magnets, the step where the EU depends on China the most."
)

st.header("What we measure")
col_products, col_elements = st.columns(2)
with col_products:
    st.subheader("Products")
    st.markdown(
        """
| Code | Product | Years |
|---|---|---|
| CN 85051110 | Permanent magnets of rare earths | 2023–2026 |
| CN 850511 | All metal permanent magnets | 2010–2025 |

Customs classify every product with a code: rare-earth magnets have
their own code only since 2023, so the long series uses the wider group of
all metal permanent magnets.
"""
    )
with col_elements:
    st.subheader("Elements in the magnets")
    st.markdown(
        """
| Element | Role in the magnet | Licence since April 2025 |
|---|---|---|
| Neodymium, praseodymium | the magnetic core | no |
| Dysprosium, terbium | resistance to heat | **yes** |
| Samarium | magnets for high temperatures | **yes** |
"""
    )

st.header("Data sources")
st.markdown(
    """
- **Eurostat Comext**, the trade statistics of the EU: imports of every EU
  country by product and by country of origin, in euros and in tonnes,
  yearly and monthly.
- **Eurostat national accounts**: the value added of the industries that
  use the magnets, i.e. electrical equipment, machinery, motor vehicles and
  other transport equipment.

Both are open data, downloaded through the public APIs of Eurostat, without
any registration.
"""
)

st.header("What this app shows")
st.markdown(
    """
1. **Concentration**: how much of the magnets that the EU buys outside its
   borders come from China, and how far this is from the 65% target.
2. **Diversification**: whether the EU has reduced its dependence since
   2010, or increased it.
3. **The 2025 restrictions**: what the Chinese licences changed in the
   imports month by month, and how quickly they recovered.
4. **EU countries**: which countries, and which of their industries, are
   the most exposed to a stop in the supply.
"""
)

st.caption(
    "Data: Eurostat, EU trade statistics and national accounts, "
    "2010–2026."
)
