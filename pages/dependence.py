"""
Concentration of the suppliers and its trend since 2010.
"""

import streamlit as st

from rare_earths.cleaning import load_table
from rare_earths.metrics import china_share, hhi, trend
from rare_earths.plots import plot_china_share, plot_hhi


@st.cache_data
def load(name):
    """Read a clean table once: the next runs reuse it."""
    return load_table(f"data/clean/{name}.csv")


st.title("Dependence on China, 2010–2025")

with st.sidebar:
    st.header("Options")
    unit = st.radio("Measure imports in", ["euros", "tonnes"])
measure = "value_eur" if unit == "euros" else "tonnes"

permanent_magnets = load("permanent_magnets")
shares = china_share(permanent_magnets, measure)
index = hhi(permanent_magnets, measure)
share_fit = trend(shares, "china_share")
hhi_fit = trend(index, "hhi")

# --- Trends ---
col_share, col_hhi = st.columns(2)
col_share.metric(
    "Change of China's share per year",
    f"{share_fit.slope * 100:+.2f} points",
    delta=f"p-value {share_fit.pvalue:.1g}",
    delta_color="off",
)
col_hhi.metric(
    "Change of the HHI per year",
    f"{hhi_fit.slope:+.0f}",
    delta=f"p-value {hhi_fit.pvalue:.1g}",
    delta_color="off",
)

st.pyplot(
    plot_china_share(
        shares, "China's share keeps rising, far above the target"
    )
)
st.space("large")
st.pyplot(plot_hhi(index, "EU magnet imports are more and more concentrated"))

if unit == "tonnes":
    st.warning(
        "In 2019 the tonnes from China jump to almost four times the usual "
        "level while the value barely moves: a recording error in the data."
    )
st.caption(
    "Source: Eurostat Comext, all permanent magnets (CN 850511). "
    "Trends: least-squares lines (scipy.stats.linregress)."
)
