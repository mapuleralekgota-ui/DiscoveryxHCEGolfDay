from pathlib import Path
import base64


BASE = Path(__file__).resolve().parent
HTML = BASE / "index.html"
ASSETS = {
    "course": "golf-course.jpg",
    "recovery": "recovery.jpg",
    "lifestyle": "golf-lifestyle.jpg",
}

html = HTML.read_text(encoding="utf-8")

variables = []
for key, name in ASSETS.items():
    data = base64.b64encode((BASE / "source-assets" / name).read_bytes()).decode("ascii")
    variables.append(f'      --image-{key}: url("data:image/jpeg;base64,{data}");')

marker = "      --shadow: 0 26px 72px rgba(16,32,51,.16);"
if "--image-course:" not in html:
    html = html.replace(marker, marker + "\n" + "\n".join(variables))

for key, name in ASSETS.items():
    html = html.replace(f"url('source-assets/{name}')", f"var(--image-{key})")

HTML.write_text(html, encoding="utf-8")
print(f"Embedded images into {HTML}")
