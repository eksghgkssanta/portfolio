"""Streamlit 기본 여백과 메뉴를 숨기고 포트폴리오를 화면 전체에 띄우는 스타일."""

FULL_SCREEN_CSS = """
<style>
header[data-testid="stHeader"], [data-testid="stToolbar"], footer {display: none;}
.block-container, [data-testid="stMainBlockContainer"] {padding: 0; max-width: none;}
iframe {position: fixed; inset: 0; width: 100vw; height: 100vh; height: 100dvh; border: 0; background: #f7f7f7;}
</style>
"""
