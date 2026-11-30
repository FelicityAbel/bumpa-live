# Builds bumpa-live.html (artifact body) and bumpa-live-standalone.html (open directly in a browser).
import pathlib
here = pathlib.Path(__file__).parent
page = (here / "bumpa-live.template.html").read_text().replace("__RINGS__", (here / "land-rings.json").read_text().strip())
(here.parent / "bumpa-live.html").write_text(page)
head = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>body{margin:0}[hidden]{display:none!important}</style></head><body>'
(here.parent / "bumpa-live-standalone.html").write_text(head + page + "</body></html>")
print("built")
