"""Shared look for every profile SVG: colours, fonts, and small drawing helpers.

Each image is drawn twice, once for GitHub's light theme and once for dark,
and the README picks one with <picture> + prefers-color-scheme.
Backgrounds are transparent so the images sit on GitHub's own page colour.
"""
import base64
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
WIDTH = 896

THEMES = {
    "light": {
        "fg": "#1F2328", "muted": "#59636E", "rule": "#D1D9E0",
        "accent": "#C2410C", "shade": "#F6F8FA", "heat0": "#EBEEF1",
        "tile_edge": "#C9C3B8", "tile_shadow": "0.30",
    },
    "dark": {
        "fg": "#F0F6FC", "muted": "#9198A1", "rule": "#3D444D",
        "accent": "#F0883E", "shade": "#151B23", "heat0": "#1C2128",
        "tile_edge": "#8A847A", "tile_shadow": "0.70",
    },
}

SANS = "'Plex Sans', -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'Plex Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def _font(family, weight, file):
    data = base64.b64encode((ASSETS / "fonts" / file).read_bytes()).decode()
    return (f"@font-face{{font-family:'{family}';font-weight:{weight};"
            f"src:url(data:font/woff2;base64,{data}) format('woff2');}}")


FONT_CSS = "".join([
    _font("Plex Sans", 400, "plex-sans-400.woff2"),
    _font("Plex Sans", 600, "plex-sans-600.woff2"),
    _font("Plex Mono", 400, "plex-mono-400.woff2"),
    _font("Plex Mono", 500, "plex-mono-500.woff2"),
])


def svg(height, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
            f'viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{escape(label)}">'
            f"<style>{FONT_CSS}</style>{body}</svg>\n")


def text(x, y, s, size, fill, family="sans", weight=400, anchor="start", spacing=0, upper=False):
    fam = SANS if family == "sans" else MONO
    s = s.upper() if upper else s
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{ls}>{escape(s)}</text>')


def hline(y, fill, x1=0, x2=WIDTH):
    return f'<rect x="{x1}" y="{y}" width="{x2 - x1}" height="1" fill="{fill}"/>'


def vline(x, y1, y2, fill):
    return f'<rect x="{x}" y="{y1}" width="1" height="{y2 - y1}" fill="{fill}"/>'


def section_head(num, title, t, right=None):
    out = text(0, 26, num, 13, t["accent"], "mono", 500)
    out += text(40, 26, title, 22, t["fg"], "sans", 600, spacing=-0.2)
    if right:
        out += text(WIDTH, 26, right, 12, t["muted"], "mono", anchor="end")
    return out


def icon_path(slug):
    raw = (ASSETS / "icons" / f"{slug}.svg").read_text()
    return re.search(r'<path[^>]* d="([^"]+)"', raw).group(1)


def write(name, theme, content):
    out = ASSETS / f"{name}-{theme}.svg"
    out.write_text(content)
    return out
