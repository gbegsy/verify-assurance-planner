from pathlib import Path

import streamlit as st
from streamlit.components.v1 import html

st.set_page_config(page_title="VERIFY Assurance Planner", layout="wide")

planner_path = Path(__file__).with_name("VERIFY_Assurance_Planner.html")
html(planner_path.read_text(encoding="utf-8"), height=1100, scrolling=True)
