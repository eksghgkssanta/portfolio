"""허정윤 포트폴리오 - Streamlit 실행 파일."""
import streamlit as st

from page_builder import build_page
from page_style import FULL_SCREEN_CSS

st.set_page_config(page_title="허정윤 포트폴리오", page_icon="📁", layout="wide")
st.markdown(FULL_SCREEN_CSS, unsafe_allow_html=True)


@st.cache_data
def load_page() -> str:
    return build_page()


st.iframe(load_page(), height=900)
