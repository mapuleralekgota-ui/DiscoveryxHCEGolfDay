from pathlib import Path
import base64
import re


BASE = Path(__file__).resolve().parent
HTML = BASE / "index.html"
ASSETS = {
    "course": "golf-course.jpg",
    "recovery": "recovery.jpg",
    "lifestyle": "golf-lifestyle.jpg",
}

html = HTML.read_text(encoding="utf-8")
for key, name in ASSETS.items():
    data = base64.b64encode((BASE / "source-assets" / name).read_bytes()).decode("ascii")
    html = re.sub(
        rf'      --image-{key}: url\("data:image/jpeg;base64,[^"]+"\);',
        f'      --image-{key}: url("data:image/jpeg;base64,{data}");',
        html,
    )

HTML.write_text(html, encoding="utf-8")
print("Updated embedded images")
