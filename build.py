#!/usr/bin/env python3
"""Génère le site statique dans docs/ à partir de content/, assets/ et site.json.
Usage : python3 -I build.py   (aucune dépendance)."""
import html, json, re, shutil
from pathlib import Path

RACINE = Path(__file__).resolve().parent
CFG = json.loads((RACINE / "site.json").read_text(encoding="utf-8"))
SORTIE = RACINE / "docs"
BASE = CFG["base"].rstrip("/")
URL = CFG["url"].rstrip("/")
INDEXABLE = bool(CFG["indexable"])
NOM = CFG["nom"]

NAV = [("services", "Services"), ("a-propos", "À propos"), ("blog", "Blog"), ("contact", "Contact")]
PIED = [("contact", "Contact"), ("blog", "Blog"), ("mentions-legales", "Mentions légales"), ("confidentialite", "Confidentialité")]
e = html.escape


def lire(chemin):
    entete, corps = chemin.read_text(encoding="utf-8").split("\n---\n", 1)
    meta = dict(l.split(": ", 1) for l in entete.splitlines() if ": " in l)
    return meta, corps.strip()


def remplacer(texte):
    return texte.replace("{{base}}", BASE).replace("{{email}}", CFG["email"]).replace("{{formulaire}}", formulaire())


def formulaire():
    if not CFG.get("formspree"):
        return ('<p class="card">Le formulaire sera disponible prochainement. En attendant, écrivez-nous à '
                f'<a href="mailto:{CFG["email"]}">{CFG["email"]}</a>.</p>')
    return f'''<form action="https://formspree.io/f/{CFG["formspree"]}" method="POST" class="form">
<label>Nom<input type="text" name="nom" required autocomplete="name"></label>
<label>E-mail<input type="email" name="email" required autocomplete="email"></label>
<label>Entreprise (facultatif)<input type="text" name="entreprise" autocomplete="organization"></label>
<label>Message<textarea name="message" required></textarea></label>
<input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
<input type="hidden" name="_subject" value="Nouveau message via le site Agence R-P Visibility">
<button type="submit">Envoyer</button>
</form>'''


def page(chemin_url, titre, description, corps, robots=None, accueil=False):
    """chemin_url : '' pour l'accueil, sinon 'services' ou 'blog/mon-article'."""
    canon = f"{URL}/{chemin_url}/" if chemin_url else f"{URL}/"
    titre_complet = f"{NOM} – {titre}" if accueil else f"{titre} – {NOM}"
    if not INDEXABLE and not robots:
        robots = "noindex,nofollow"
    balise_robots = f'<meta name="robots" content="{robots}">\n' if robots else ""
    nav = "".join(f'<a href="{BASE}/{s}/">{n}</a>\n      ' for s, n in NAV)
    pied = " ·\n    ".join(f'<a href="{BASE}/{s}/">{n}</a>' for s, n in PIED)
    jsonld = ""
    if accueil:
        donnees = {"@context": "https://schema.org", "@type": "Organization", "name": NOM, "url": f"{URL}/",
                   "description": description, "areaServed": "Luxembourg"}
        jsonld = f'<script type="application/ld+json">{json.dumps(donnees, ensure_ascii=False)}</script>\n'
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre_complet)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canon}">
{balise_robots}<meta property="og:type" content="website">
<meta property="og:locale" content="fr_LU">
<meta property="og:site_name" content="{e(NOM)}">
<meta property="og:title" content="{e(titre_complet)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canon}">
<link rel="icon" type="image/svg+xml" href="{BASE}/favicon.svg">
<link rel="stylesheet" href="{BASE}/style.css">
{jsonld}</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{BASE}/">{e(NOM)}</a>
    <nav>
      {nav.rstrip()}
    </nav>
  </div>
</header>
<main class="wrap">
{corps}
</main>
<footer class="foot">
  <div class="wrap">
    <p>{pied}</p>
    <p>Édité par {e(NOM)} · Luxembourg · © {CFG["annee"]}</p>
  </div>
</footer>
</body>
</html>
'''


def ecrire(chemin_url, contenu):
    dossier = SORTIE / chemin_url if chemin_url else SORTIE
    dossier.mkdir(parents=True, exist_ok=True)
    (dossier / "index.html").write_text(contenu, encoding="utf-8")


def main():
    if SORTIE.exists():
        shutil.rmtree(SORTIE)
    SORTIE.mkdir()
    for f in ("style.css", "favicon.svg"):
        shutil.copy(RACINE / "assets" / f, SORTIE / f)
    (SORTIE / ".nojekyll").write_text("", encoding="utf-8")

    indexables = []
    for fichier in sorted((RACINE / "content").glob("*.html")):
        meta, corps = lire(fichier)
        slug = "" if fichier.stem == "index" else fichier.stem
        robots = meta.get("robots")
        ecrire(slug, page(slug, meta["titre"], meta["description"], remplacer(corps), robots, accueil=(slug == "")))
        if not robots:
            indexables.append(slug)

    # Blog : une page de liste + un fichier par article (content/articles/*.html, hors fichiers _*)
    articles = []
    for fichier in sorted((RACINE / "content" / "articles").glob("*.html")):
        if fichier.name.startswith("_"):
            continue
        meta, corps = lire(fichier)
        articles.append((fichier.stem, meta, corps))
    if articles:
        liste = "\n".join(
            f'<div class="card"><h3><a href="{BASE}/blog/{s}/">{e(m["titre"])}</a></h3><p>{e(m["description"])}</p></div>'
            for s, m, _ in articles)
    else:
        liste = '<p class="card">Aucun article pour le moment.</p>'
    ecrire("blog", page("blog", "Blog", "Articles de l'Agence R-P Visibility sur les relations publiques et la visibilité en ligne.",
                        f"<h1>Blog</h1>\n{liste}", None if articles else "noindex,follow"))
    if articles:
        indexables.append("blog")
    for slug, meta, corps in articles:
        chemin = f"blog/{slug}"
        ecrire(chemin, page(chemin, meta["titre"], meta["description"],
                            f'<p class="crumbs"><a href="{BASE}/blog/">Blog</a></p>\n<h1>{e(meta["titre"])}</h1>\n{remplacer(corps)}'))
        indexables.append(chemin)

    # 404 (à la racine du site ; GitHub Pages ne la sert que sur un domaine à la racine)
    (SORTIE / "404.html").write_text(page("404", "Page introuvable", "Cette page n'existe pas.",
        f'<h1>Page introuvable</h1>\n<p>La page demandée n\'existe pas. <a href="{BASE}/">Retour à l\'accueil</a>.</p>',
        "noindex,follow"), encoding="utf-8")

    # robots.txt et sitemap.xml
    if INDEXABLE:
        urls = "\n".join(f"  <url><loc>{URL}/{s + '/' if s else ''}</loc></url>" for s in sorted(indexables))
        (SORTIE / "sitemap.xml").write_text(
            f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
            encoding="utf-8")
        (SORTIE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    else:
        (SORTIE / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")

    cname = CFG.get("domaine")
    if cname:
        (SORTIE / "CNAME").write_text(cname + "\n", encoding="utf-8")
    print(f"OK : {len(list(SORTIE.rglob('*.html')))} pages dans docs/ (indexable={INDEXABLE})")


if __name__ == "__main__":
    main()
