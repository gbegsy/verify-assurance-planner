from pathlib import Path

import streamlit as st
from streamlit.components.v1 import html

st.set_page_config(page_title="VERIFY Assurance Planner", layout="wide")

st.html("""
<style>
[data-testid="stMainBlockContainer"] {
    padding-top: 3.5rem;
    padding-inline: clamp(0.75rem, 2vw, 2rem);
}
</style>
""")

header_styles = """
<style>
.brand > .pdi-wordmark {
    display: inline-flex;
    align-items: center;
    flex-shrink: 0;
    padding-right: 16px;
    border-right: 1px solid #ffffff55;
}
.brand > .pdi-wordmark::before {
    content: "";
    width: 46px;
    height: 46px;
    border-radius: 4px;
    background: white url("https://decommission.net/wp-content/uploads/2023/08/pdi_logo.jpg")
        center / contain no-repeat;
}
.brand > .pdi-wordmark {
    font-size: 0;
}
.brand > .pdi-wordmark > span {
    display: none;
}
@media (max-width: 760px) {
    .topbar {
        height: auto;
        min-height: 68px;
        padding-block: 10px;
        flex-wrap: wrap;
        gap: 10px;
    }
    .top-actions {
        flex-wrap: wrap;
    }
    .tabs {
        overflow-x: auto;
    }
    .tabs button {
        flex-shrink: 0;
    }
}
</style>
"""

planner_path = Path(__file__).with_name("VERIFY_Assurance_Planner.html")
planner = planner_path.read_text(encoding="utf-8")
html(planner.replace("</head>", header_styles + "</head>", 1), height=1100, scrolling=True)
