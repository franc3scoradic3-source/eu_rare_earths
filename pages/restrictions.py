"""
Monthly imports from China around the licences of April 2025.
"""

import streamlit as st

from rare_earths.cleaning import load_table
from rare_earths.metrics import year_over_year
from rare_earths.plots import plot_monthly


@st.cache_data
def load(name):
    """Read a clean table once: the next runs reuse it."""
    return load_table(f"data/clean/{name}.csv")


st.title("The 2025 export restrictions")

monthly = load("magnets_monthly")
st.pyplot(
    plot_monthly(
        monthly,
        "In 2025 imports from China fell below every other year, then peaked",
    )
)
st.caption(
    "April 2025: licences for 7 rare earths · June: partial easing (London "
    "talks) · 9 October: new controls announced · 30 October: Busan truce, "
    "October controls suspended · 2026: the April licences are still in force"
)

with st.expander("Change from the same month of the year before (%)"):
    changes = year_over_year(monthly).dropna().round(0)
    changes = changes.rename(columns={"CN": "China", "EXT_EU": "All extra-EU"})
    st.dataframe(changes)

st.caption(
    "Source: Eurostat Comext, rare-earth magnets (CN 85051110), tonnes."
)
