"""Images de partage 1200x630 (réseaux sociaux) -> content/images/partage/.
À relancer après l'ajout d'une illustration d'article : python3 tools/partage.py (rsvg-convert et Pillow)."""
import io, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "content" / "images" / "partage"
LOGO = Image.open(RACINE / "content" / "images" / "logo-agence-rp-visibility.png").convert("RGBA")
FOND, ACCENT, PRUNE = "#f6f0f9", "#6b3f87", "#2e1a3d"


def police(taille):
    return ImageFont.truetype("DejaVuSans-Bold.ttf", taille)


def centre(dessin, texte, y, taille, couleur):
    dessin.text((600, y), texte, font=police(taille), fill=couleur, anchor="mm")


def logo(im, largeur, y, x=None):
    l = LOGO.resize((largeur, round(LOGO.height * largeur / LOGO.width)), Image.LANCZOS)
    im.paste(l, (x if x is not None else (1200 - largeur) // 2, y), l)


def defaut():
    im = Image.new("RGB", (1200, 630), "white")
    d = ImageDraw.Draw(im)
    logo(im, 800, 110)
    centre(d, "Référencement SEO au Luxembourg", 410, 44, PRUNE)
    d.rectangle((0, 500, 1200, 630), fill=ACCENT)
    centre(d, "agence-r-p-visibility.eu", 565, 38, "white")
    im.save(SORTIE / "defaut.png")


def article(svg):
    png = subprocess.run(["rsvg-convert", "-w", "1200", "-h", "450", str(svg)], check=True, capture_output=True).stdout
    dessin = Image.open(io.BytesIO(png)).convert("RGBA")
    im = Image.new("RGB", (1200, 630), "white")
    im.paste(Image.new("RGB", (1200, 450), FOND), (0, 0))
    im.paste(dessin, (0, 0), dessin)
    ImageDraw.Draw(im).rectangle((0, 450, 1200, 457), fill=ACCENT)
    logo(im, 480, 484)
    im.save(SORTIE / f"{svg.stem}.png")



def ebook():
    im = Image.new("RGB", (1200, 630), PRUNE)
    couv = Image.open(RACINE / "content" / "images" / "ebook-seo-geo.webp").convert("RGB")
    couv = couv.resize((round(couv.width * 530 / couv.height), 530), Image.LANCZOS)
    im.paste(couv, (70, 50))
    d = ImageDraw.Draw(im)
    d.rectangle((69, 49, 70 + couv.width, 580), outline="#8e5ba8", width=2)
    x = 70 + couv.width + 60
    d.text((x, 170), "SEO & GEO", font=police(84), fill="white")
    d.text((x, 290), "L'essentiel pour ceux qui\nn'ont pas le temps", font=police(38), fill="#e9deef", spacing=12)
    d.text((x, 430), "E-book gratuit · PDF de 10 pages", font=police(28), fill="#ffd5a3")
    im.save(SORTIE / "ebook-seo-geo.png")


SORTIE.mkdir(parents=True, exist_ok=True)
defaut()
ebook()
for f in sorted((RACINE / "content" / "illustrations").glob("*.svg")):
    if not f.stem.startswith("schema-"):
        article(f)
print("OK :", len(list(SORTIE.glob("*.png"))), "images")
