"""
Streamlit app on the EU dependence on Chinese rare-earth magnets.

This file only declares the pages: the content of each page is in pages/.
Run it from the root of the project with: streamlit run app.py
"""

import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="EU Rare Earths", layout="wide")

# The charts of matplotlib take the colour of the page.
plt.rcParams.update(
    {
        "figure.facecolor": "none",
        "axes.facecolor": "none",
        "savefig.transparent": True,
        # Twice the default resolution: sharp charts on large screens.
        "savefig.dpi": 200,
        "text.color": "#222222",
    }
)

pages = [
    st.Page("pages/overview.py", title="Overview", default=True),
    st.Page("pages/dependence.py", title="Dependence"),
    st.Page("pages/restrictions.py", title="2025 restrictions"),
    st.Page("pages/countries.py", title="EU countries"),
]

st.navigation(pages).run()
