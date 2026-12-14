"""The inner pages take each site's dealt look (sites/deals/<site>.html: its Google Fonts link and
:root palette), so the tool pages match the redesigned home page."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))


def theme(site):
    deal = open(os.path.join(HERE, "deals", f"{site}.html"), encoding="utf-8").read()
    v = dict(re.findall(r"--(p-[a-z-]+|font-[a-z]+):\s*([^;]+);", deal))
    href = re.search(r'href="(https://fonts\.googleapis\.com/css2\?[^"]+)"', deal).group(1)
    fonts = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             f'<link href="{href}" rel="stylesheet">')
    bg, ink, acc = v["p-bg"].strip(), v["p-ink"].strip(), v["p-accent"].strip()
    root = (f':root{{--paper:{bg};--card:color-mix(in oklab,{bg} 25%,white);--ink:{ink};--soft:{v["p-muted"].strip()};'
            f'--line:color-mix(in oklab,{ink} 16%,{bg});--accent:{acc};--accent-bg:color-mix(in oklab,{acc} 12%,white);--sage:{acc};'
            f'--serif:{v["font-display"].strip()};--sans:{v["font-text"].strip()}}}')
    head = f'<meta name="theme-color" content="{bg}"><link rel="icon" href="/favicon.svg" type="image/svg+xml">'
    return fonts, root, head
