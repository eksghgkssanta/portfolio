"""site 폴더의 HTML, CSS, JS, 이미지를 한 페이지로 합친다."""
import base64
import re
from pathlib import Path

SITE = Path(__file__).parent / "site"

# 페이지가 iframe 안에서 열리므로, 목차 이동과 외부 링크를 직접 처리한다.
LINK_SCRIPT = """
document.addEventListener("click", event => {
  const link = event.target.closest("a");
  if (!link) return;
  const href = link.getAttribute("href");
  if (href.startsWith("#")) {
    event.preventDefault();
    document.querySelector(href)?.scrollIntoView();
  } else if (href.startsWith("http")) {
    link.target = "_blank";
    link.rel = "noopener";
  }
});
"""


def _read(path: str) -> str:
    return (SITE / path).read_text(encoding="utf-8")


def _image(path: str) -> str:
    data = base64.b64encode((SITE / path).read_bytes()).decode()
    return f"data:image/png;base64,{data}"


def build_page() -> str:
    html = _read("index.html")
    html = re.sub(
        r'<link rel="stylesheet" href="(css/[^"]+)">',
        lambda m: f"<style>{_read(m[1])}</style>",
        html,
    )
    html = re.sub(
        r'<script src="(js/[^"]+)"></script>',
        lambda m: f"<script>{_read(m[1])}</script>",
        html,
    )
    html = re.sub(r'src="(img/[^"]+)"', lambda m: f'src="{_image(m[1])}"', html)
    return html.replace("</body>", f"<script>{LINK_SCRIPT}</script></body>")
