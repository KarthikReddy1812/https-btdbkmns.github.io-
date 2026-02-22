import streamlit as st
from pathlib import Path

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="Frontend to Streamlit",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------ Paths ------------------
BASE_DIR = Path(__file__).parent
ASSETS_DIR = BASE_DIR / "assets"

# ------------------ Helper Functions ------------------
def load_css():
    css_file = ASSETS_DIR / "style.css"
    if css_file.exists():
        with open(css_file, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def load_html(file_name):
    html_file = ASSETS_DIR / file_name
    if html_file.exists():
        with open(html_file, "r", encoding="utf-8") as f:
            return f.read()
    return "<h2>File not found</h2>"


# ------------------ Load CSS ------------------
load_css()

# ------------------ Sidebar Navigation ------------------
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ("Home", "About", "Detection")
)

# ------------------ Page Routing ------------------
if page == "Home":
    html_content = load_html("index.html")
    st.markdown(html_content, unsafe_allow_html=True)

elif page == "About":
    html_content = load_html("about.html")
    st.markdown(html_content, unsafe_allow_html=True)

elif page == "Detection":
    html_content = load_html("detection.html")
    st.markdown(html_content, unsafe_allow_html=True)
