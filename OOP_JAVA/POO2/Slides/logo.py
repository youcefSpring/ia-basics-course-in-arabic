"""Logo « Dr Benabderrezak Youcef » : monogramme BY dans un hexagone ouvert + nom.
python3 logo.py écrit ../logos/youcef_*.svg et .png. logo_svg() sert aussi aux tee-shirts (art.py)."""
import base64
import sys
from pathlib import Path

FONT = "/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf"
HEX = "M35,-35.7 L0,-56 L-48.5,-28 L-48.5,28 L0,56 L48.5,28 L48.5,-10"
B = "M-29,-22 L-29,22 L-13,22 A11.5,11.5 0 0 0 -13,-1 L-27,-1 M-13,-1 A10.5,10.5 0 0 0 -13,-22 L-29,-22"
Y = "M7,-22 L20,-1 L33,-22 M20,-1 L20,22"


def words(t, x, y, width, size, fill):
    """Texte centré en x, étiré à la largeur width."""
    return (f'<text x="{x - width / 2}" y="{y}" textLength="{width}" lengthAdjust="spacing" font-family="Ubuntu" font-weight="700" '
            f'font-size="{size}" fill="{fill}">{t}</text>')


def logo_svg(c1="#ffffff", c2=None, dot=None, text=None):
    """Dessin centré en x=0, de y=-60 à y=103, large de 150."""
    c2, dot, text = c2 or c1, dot or c1, text or c1
    s = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return (f'<path d="{HEX}" {s} stroke="{c1}" stroke-width="6.5"/><circle cx="48.5" cy="-27" r="6.5" fill="{dot}"/>'
            f'<path d="{B}" {s} stroke="{c1}" stroke-width="8.5"/><path d="{Y}" {s} stroke="{c2}" stroke-width="8.5"/>'
            + words("Dr BENABDERREZAK", 0, 80, 148, 15.2, text) + words("YOUCEF", 0, 102, 78, 15.2, text))


VARIANTS = {"couleur": ("#77216f", "#e95420", "#e95420", "#3b1038"), "blanc": ("#ffffff",), "noir": ("#17171b",)}


def main():
    from playwright.sync_api import sync_playwright
    out = Path(__file__).resolve().parent.parent / "logos"
    font = base64.b64encode(Path(FONT).read_bytes()).decode()     # police intégrée : le SVG s'affiche partout
    css = f"<style>@font-face{{font-family:Ubuntu;font-weight:700;src:url(data:font/ttf;base64,{font})}}</style>"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1600, "height": 1700})
        for n, c in VARIANTS.items():
            svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-80 -64 160 170">{css}{logo_svg(*c)}</svg>'
            (out / f"youcef_{n}.svg").write_text(svg)
            pg.set_content(f'<body style="margin:0">{svg.replace("<svg", "<svg width=1600 height=1700", 1)}</body>')
            pg.screenshot(path=str(out / f"youcef_{n}.png"), omit_background=True)
        b.close()


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()
