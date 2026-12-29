#!/usr/bin/env python3
"""Génère le site statique dans docs/ à partir de content/, assets/ et site.json.
Usage : python3 -I build.py   (aucune dépendance)."""
import html, json, re, shutil
from urllib.parse import urlparse
from pathlib import Path

RACINE = Path(__file__).resolve().parent
CFG = json.loads((RACINE / "site.json").read_text(encoding="utf-8"))
SORTIE = RACINE / "docs"
BASE = CFG["base"].rstrip("/")
URL = CFG["url"].rstrip("/")
INDEXABLE = bool(CFG["indexable"])
NOM = CFG["nom"]

NAV = [("services", "Services"), ("a-propos", "À propos"), ("blog", "Blog"), ("contact", "Contact")]
PIED_SERVICES = [("services", "Services"), ("site-vitrine", "Site vitrine"), ("landing-page", "Landing page"),
                 ("test-visibilite-ia-luxembourg", "Test de visibilité IA"),
                 ("ebook-seo-geo-luxembourg", "E-book SEO &amp; GEO")]
PIED = [("contact", "Contact"), ("blog", "Blog"), ("mentions-legales", "Mentions légales"), ("confidentialite", "Confidentialité")]
e = html.escape
import hashlib
VERSION_JS = hashlib.md5(b"".join((RACINE / "assets" / f).read_bytes() for f in ("site.js", "popup-ebook.js", "contact-audit.js", "test-ia.js"))).hexdigest()[:8]
VERSION_CSS = hashlib.md5((RACINE / "assets" / "style.css").read_bytes()).hexdigest()[:8]  # change à chaque modif du CSS : évite l'ancien CSS en cache
BLOG_ACTIF = any(not f.name.startswith("_") for f in (RACINE / "content" / "articles").glob("*.html"))  # lien Blog visible seulement s'il y a des articles

# Pictogrammes (SVG maison, remplissage = currentColor)
ICONES = {
    "bulles": '<path d="M26 26h30a6 6 0 0 1 6 6v14a6 6 0 0 1-6 6h-2l3 8-11-8H26a6 6 0 0 1-6-6V32a6 6 0 0 1 6-6z"/><path d="M10 8h34a6 6 0 0 1 6 6v20a6 6 0 0 1-6 6H26l-12 9 2-9h-6a6 6 0 0 1-6-6V14a6 6 0 0 1 6-6z" fill="#fff" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/><circle cx="19" cy="24" r="3"/><circle cx="27" cy="24" r="3"/><circle cx="35" cy="24" r="3"/>',
    "medias": '<circle cx="40" cy="24" r="19"/><path d="M26 38l-6 10 14-6z"/><circle cx="40" cy="24" r="12.5" fill="#fff"/><g fill="none" stroke="currentColor" stroke-width="2.6"><ellipse cx="40" cy="24" rx="5.5" ry="12.5"/><path d="M27.5 24h25M30 17h20M30 31h20"/></g><circle cx="15" cy="38" r="7.5"/><path d="M3 62c0-14 5-20 12-20s12 6 12 20z"/>',
    "marque": '<path d="M6 25h7v14H6z"/><path d="M15 25l22-11v36L15 39z"/><path d="M17 41l4 14h7l-3-13z"/><g fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round"><path d="M42 24q6 8 0 16"/><path d="M47 17q11 15 0 30"/><path d="M52 11q16 21 0 42"/></g>',
    "seo": '<g fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="8" width="54" height="40" rx="6"/><path d="M5 20h54M14 30h16M14 38h10"/><circle cx="43" cy="40" r="9" fill="#fff"/><path d="M50 47l9 9" stroke-width="6"/></g><circle cx="12" cy="14" r="2"/><circle cx="19" cy="14" r="2"/>',
    "courrier": '<g fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="12" width="48" height="34" rx="5"/><path d="M4 19l24 16 24-16"/><circle cx="44" cy="44" r="9" fill="#fff"/><path d="M51 51l9 9" stroke-width="5"/></g>',
    "site": '<g fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="8" width="54" height="48" rx="6"/><path d="M5 20h54M23 20v36M32 31h19M32 40h14"/></g><circle cx="12" cy="14" r="2"/><circle cx="19" cy="14" r="2"/>',
    "landing": '<g fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><rect x="13" y="4" width="38" height="56" rx="6"/><path d="M21 16h22M21 25h22"/><rect x="21" y="38" width="22" height="12" rx="6" fill="currentColor"/></g>',
    "lieu": '<g fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M32 58S12 39 12 25a20 20 0 0 1 40 0c0 14-20 33-20 33z"/><circle cx="32" cy="25" r="7"/></g>',
    "code": '<g fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M22 18L8 32l14 14M42 18l14 14-14 14M36 12L28 52"/></g>',
    "visibilite": '<g fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"><circle cx="27" cy="27" r="18"/><path d="M41 41l17 17" stroke-width="7"/></g><path d="M17 35v-5h4v5zM25 35V24h4v11zM33 35V19h4v16z"/>',
}


def icone(nom):
    return f'<span class="ico" aria-hidden="true"><svg viewBox="0 0 64 64" fill="currentColor">{ICONES[nom]}</svg></span>'



# ---------------------------------------------------------------- bio d'auteur (encart de fin d'article)
BIO_NOM = "Sébastien"
BIO_FIXE = ("Le référencement, le SEO, le GEO, c'est au quotidien. "
            "Vous souhaitez être plus visible ? N'hésitez pas à me contacter.")
_BIO_SVG = {
    "agence": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
    "x": '<path d="M4 4l16 16M20 4 4 20"/>',
}
BIO_LIENS = [("agence", "Agence RP", "https://agence-r-p-visibility.eu/", ""),
             ("linkedin", "LinkedIn", "https://lu.linkedin.com/in/seb-lux-77792818", "me "),
             ("x", "X", "https://x.com/Seb_Run_Nature", "me ")]


def bio_auteur(phrase):
    """Encart « À propos de l'auteur » : phrase fixe + phrase adaptée à l'article (champ `bio:`) + liens courts à pictogrammes SVG."""
    if not phrase:
        return ""
    lis = "".join(
        f'<li><a href="{u}" rel="{r}noopener"><svg viewBox="0 0 24 24" aria-hidden="true">{_BIO_SVG[i]}</svg>{n}</a></li>'
        for i, n, u, r in BIO_LIENS)
    return (f'<aside class="auteur-bio" aria-label="À propos de l\'auteur"><h2>À propos de l\'auteur</h2>'
            f'<p class="ab-nom">{BIO_NOM}</p><p>{BIO_FIXE} {html.escape(phrase)}</p><ul>{lis}</ul></aside>')


def en_bref(meta):
    """Encart « En bref » en tête d'article (champ `bref:`, et `question:` en option), en texte visible, sans balisage particulier."""
    r = meta.get("bref")
    if not r:
        return ""
    q = meta.get("question")
    haut = f'<p class="eb-q">{html.escape(q)}</p>' if q else ""
    return (f'<aside class="en-bref" aria-label="En bref"><p class="eb-label">En bref</p>{haut}'
            f'<p class="eb-r">{html.escape(r)}</p></aside>')


def illustration(meta):
    """Illustration SVG en ligne (champ `image:` = nom du fichier dans content/illustrations/)."""
    nom = meta.get("image")
    if not nom:
        return ""
    svg = (RACINE / "content" / "illustrations" / f"{nom}.svg").read_text(encoding="utf-8").strip()
    return f'<figure class="illu">{svg}</figure>'


def vignette(meta):
    """Illustration de l'article en petit, pour la page Blog (décorative : le titre dit déjà le sujet)."""
    nom = meta.get("image")
    if not nom:
        return ""
    svg = (RACINE / "content" / "illustrations" / f"{nom}.svg").read_text(encoding="utf-8").strip()
    svg = re.sub(r"<(title|desc)\b[^>]*>.*?</\1>", "", svg, flags=re.S)
    svg = re.sub(r'\s(role|aria-labelledby)="[^"]*"', "", svg)
    return '<div class="vign">' + svg.replace("<svg ", '<svg aria-hidden="true" ', 1) + "</div>"


MOIS = ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre")


def dates_article(meta):
    """Ligne « Publié le … · Mis à jour le … » d'après les champs `date:` et `maj:` (AAAA-MM-JJ)."""
    def balise(jour):
        a, m, j = jour.split("-")
        return f'<time datetime="{jour}">{"1er" if int(j) == 1 else int(j)} {MOIS[int(m) - 1]} {a}</time>'
    publie, maj = meta["date"][:10], meta.get("maj", "")[:10]
    if maj and maj < publie:
        raise SystemExit(f"Date de mise à jour antérieure à la publication : {meta['titre']}")
    return ('<p class="dates"><span>Publié le ' + balise(publie) + "</span>"
            + (" <span>Mis à jour le " + balise(maj) + "</span>" if maj and maj != publie else "") + "</p>")


def donnees_article(chemin, meta):
    """Données structurées BlogPosting : mêmes dates que celles affichées."""
    donnees = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": meta["titre"],
               "url": f"{URL}/{chemin}/", "datePublished": meta["date"][:10],
               "dateModified": (meta.get("maj") or meta["date"])[:10],
               "author": {"@type": "Person", "name": BIO_NOM},
               "publisher": {"@type": "Organization", "name": NOM, "url": f"{URL}/"}}
    return f'<script type="application/ld+json">{json.dumps(donnees, ensure_ascii=False)}</script>\n'


def fil_ariane(titre):
    """Fil d'Ariane des articles : Accueil › Blog › titre."""
    return (f'<nav class="crumbs" aria-label="Fil d\'Ariane"><a href="{BASE}/">Accueil</a> <span aria-hidden="true">›</span> '
            f'<a href="{BASE}/blog/">Blog</a> <span aria-hidden="true">›</span> <span aria-current="page">{e(titre)}</span></nav>')


def a_lire_aussi(slug, meta, articles):
    """Bloc « À lire aussi » : articles choisis à la main dans le champ `voir:` (adresses séparées par des virgules)."""
    slugs = [s.strip() for s in meta.get("voir", "").split(",") if s.strip()]
    if not slugs:
        return ""
    metas = {s: m for s, m, _ in articles}
    for s in slugs:
        if s not in metas or s == slug:
            raise SystemExit(f"{slug} : article inconnu ou identique dans « voir: » : {s}")
    cartes = "".join(f'<article class="carte-art">{vignette(metas[s])}<h3><a href="{BASE}/blog/{s}/">{e(metas[s]["titre"]).replace(" ?", "&nbsp;?").replace(" :", "&nbsp;:")}</a></h3></article>'
                     for s in slugs)
    return f'<section class="lire-aussi" aria-labelledby="lire-aussi"><h2 id="lire-aussi">À lire aussi</h2><div class="blog-liste">{cartes}</div></section>'


def lire(chemin):
    entete, corps = chemin.read_text(encoding="utf-8").split("\n---\n", 1)
    meta = dict(l.split(": ", 1) for l in entete.splitlines() if ": " in l)
    return meta, corps.strip()


def schema(nom):
    """Schéma SVG en ligne dans le corps d'un article : {{svg:nom}} = content/illustrations/nom.svg."""
    svg = (RACINE / "content" / "illustrations" / f"{nom}.svg").read_text(encoding="utf-8").strip()
    return f'<figure class="illu">{svg}</figure>'


def demo(nom):
    """Démonstration animée (téléphone, navigateur…) : {{demo:nom}} = content/demos/nom.html, qui peut en contenir une autre."""
    return remplacer((RACINE / "content" / "demos" / f"{nom}.html").read_text(encoding="utf-8").strip())


def tete(contenu):
    """Haut de page sombre des pages intérieures (titre et introduction sur fond prune)."""
    return ('<section class="tete"><div class="ondes" aria-hidden="true"><i></i><i></i><i></i></div>'
            f'<div class="txt">{contenu}</div></section>')


def remplacer(texte):
    texte = re.sub(r"\{\{demo:([\w-]+)\}\}", lambda m: demo(m.group(1)), texte)
    texte = re.sub(r"\{\{icone:(\w+)\}\}", lambda m: icone(m.group(1)), texte)
    texte = re.sub(r"\{\{svg:([\w-]+)\}\}", lambda m: schema(m.group(1)), texte)
    return (texte.replace("{{base}}", BASE).replace("{{email}}", CFG["email"])
            .replace("{{formulaire}}", formulaire()).replace("{{telephone}}", telephone()))


ICO_TEL = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
           '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.8 2z"/></svg>')


def telephone(classe="tel"):
    """Numéro fixe affiché en clair et cliquable (tel:)."""
    num = CFG.get("telephone", "")
    if not num:
        return ""
    court = num.removeprefix("+352").strip()
    return (f'<a class="{classe}" href="tel:{num.replace(" ", "")}" aria-label="Appeler l\'agence au {court}">'
            f'{ICO_TEL}<span>{court}</span></a>')


def formulaire():
    if not CFG.get("formspree"):
        return ('<p class="card">Le formulaire sera disponible prochainement. En attendant, écrivez-nous à '
                f'<a href="mailto:{CFG["email"]}">{CFG["email"]}</a>.</p>')
    return f'''<form action="https://formspree.io/f/{CFG["formspree"]}" method="POST" class="form">
<label>Nom<input type="text" name="nom" required autocomplete="name"></label>
<label>E-mail<input type="email" name="email" required autocomplete="email"></label>
<label>Entreprise (facultatif)<input type="text" name="entreprise" autocomplete="organization"></label>
<label>Adresse de votre site (facultatif)<input type="text" name="site" inputmode="url" autocomplete="url" placeholder="monsite.lu"></label>
<label>Téléphone (facultatif)<input type="tel" name="telephone" autocomplete="tel"></label>
<label>Message<textarea name="message" required></textarea></label>
<input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
<input type="hidden" name="_subject" value="Nouveau message via le site Agence R-P Visibility">
<button type="submit">Envoyer</button>
</form>'''


FACEBOOK_URL = "https://www.facebook.com/AgenceRPVisibility/"
# Icône officielle Facebook (paquet simple-icons), affichée dans le pied de page
ICO_FACEBOOK = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"/></svg>')

EBOOK_URL = "https://payhip.com/b/M3Vr2"  # e-book gratuit (Payhip à 0 €, qui recueille l'e-mail)


EBOOK_PAGE = "/ebook-seo-geo-luxembourg/"  # page de présentation de l'e-book


def encart_ebook():
    """Encart « E-book gratuit » de la colonne de droite des articles : mène à la page de présentation, jamais directement à Payhip."""
    return (f'<aside class="encart-ebook" aria-label="E-book gratuit"><a class="ee-carte" href="{BASE}{EBOOK_PAGE}">'
            f'<img src="{BASE}/images/ebook-seo-geo.webp" alt="Couverture de l\'e-book SEO &amp; GEO, l\'essentiel pour ceux qui n\'ont pas le temps" width="400" height="600" loading="lazy">'
            '<strong>SEO &amp; GEO, l\'essentiel pour ceux qui n\'ont pas le temps</strong>'
            '<span class="ee-txt">Le mémo gratuit de 10 pages pour être trouvé sur Google.</span>'
            '<span class="btn ee-btn">Découvrir l\'e-book</span></a></aside>')


def encart_audit():
    """Encart « Audit SEO gratuit » en relief, à la fin de chaque article (retiré de l'accueil le 17 déc. 2026)."""
    return (f'<aside class="encart-audit" aria-label="Audit SEO gratuit"><div class="ea-carte">'
            '<span class="ea-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4M8 11h6M11 8v6"/></svg></span>'
            '<div class="ea-texte"><p class="ea-titre">Un audit SEO. Gratuit. Vraiment.</p>'
            '<p>Positions, technique, concurrents, IA. Pas de jargon, pas de piège, pas d’engagement.</p></div>'
            f'<a class="btn ea-btn" href="{BASE}/contact/?audit=gratuit">Je veux mon audit gratuit</a></div></aside>')


CLASSE_PAGE = ' class="wrap"'
POPUP_EXCLUS = ("ebook-seo-geo-luxembourg", "contact", "mentions-legales", "confidentialite", "404")


def balises_partage(image, alt):
    """Image de partage sur les réseaux (content/images/partage/<image>.png, voir tools/partage.py)."""
    if not image or not (RACINE / "content" / "images" / "partage" / f"{image}.png").is_file():
        image, alt = "defaut", f"{NOM}, référencement SEO au Luxembourg"
    adresse = f"{URL}/images/partage/{image}.png"
    return (f'<meta property="og:image" content="{adresse}">\n'
            '<meta property="og:image:width" content="1200">\n'
            '<meta property="og:image:height" content="630">\n'
            f'<meta property="og:image:alt" content="{e(alt)}">\n'
            '<meta name="twitter:card" content="summary_large_image">\n'
            f'<meta name="twitter:image" content="{adresse}">')


def page(chemin_url, titre, description, corps, robots=None, accueil=False, image=None, jsonld=""):
    """chemin_url : '' pour l'accueil, sinon 'services' ou 'blog/mon-article'."""
    canon = f"{URL}/{chemin_url}/" if chemin_url else f"{URL}/"
    titre_complet = f"{NOM} – {titre}" if accueil else f"{titre} – {NOM}"
    if not INDEXABLE and not robots:
        robots = "noindex,nofollow"
    balise_robots = f'<meta name="robots" content="{robots}">\n' if robots else ""
    nav = "".join(f'<a href="{BASE}/{s}/">{n}</a>\n      ' for s, n in NAV if s != "blog" or BLOG_ACTIF)
    pied = "\n    ".join(f'<a href="{BASE}/{s}/">{n}</a>' for s, n in PIED if s != "blog" or BLOG_ACTIF)
    pied_services = "\n    ".join(f'<a href="{BASE}/{s}/">{n}</a>' for s, n in PIED_SERVICES
                                    if s != "test-visibilite-ia-luxembourg" or CFG.get("test_ia"))
    if accueil:
        donnees = {"@context": "https://schema.org", "@type": "Organization", "name": NOM, "url": f"{URL}/",
                   "description": description, "areaServed": "Luxembourg", "telephone": CFG.get("telephone", ""),
                   "logo": f"{URL}/images/logo-agence-rp-visibility.png",
                   "sameAs": [FACEBOOK_URL]}
        jsonld = f'<script type="application/ld+json">{json.dumps(donnees, ensure_ascii=False)}</script>\n'
    # Pop-up « E-book gratuit » : partout sauf la page de l'e-book, Contact, mentions légales et confidentialité.
    popup = "" if chemin_url in POPUP_EXCLUS else f'<script src="{BASE}/popup-ebook.js?v={VERSION_JS}" data-lien="{EBOOK_URL}" data-image="{BASE}/images/ebook-seo-geo.webp" defer></script>\n'
    if chemin_url == "contact":
        popup = f'<script src="{BASE}/contact-audit.js?v={VERSION_JS}" defer></script>\n'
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
{balises_partage(image, titre_complet)}
<link rel="icon" type="image/svg+xml" href="{BASE}/favicon.svg">
<link rel="preload" href="{BASE}/onest.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{BASE}/style.css?v={VERSION_CSS}">
{jsonld}</head>
<body>
<header class="top">
  <div class="w">
    <a class="brand" href="{BASE}/"><img src="{BASE}/images/logo-agence-rp-visibility-clair.png" alt="Agence R-P Visibility, référencement SEO au Luxembourg" width="239" height="60"></a>
    <nav id="menu-principal">
      {nav.rstrip()}
      <a class="nav-cta" href="{BASE}/contact/">Parlons de votre site</a>
    </nav>
    {telephone("nav-tel")}
    <button class="burger" type="button" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="menu-principal"><span></span><span></span><span></span></button>
  </div>
</header>
<main{"" if accueil else CLASSE_PAGE}>
{corps}
</main>
<footer class="foot">
  <div class="w">
    <a class="pied-logo" href="{BASE}/"><img src="{BASE}/images/logo-agence-rp-visibility-clair.png" alt="{e(NOM)}, retour à l'accueil" width="191" height="48" loading="lazy"></a>
    <p class="pied-l">{pied_services}</p>
    <p class="pied-l">{pied}</p>
    <p class="pied-c">{telephone("pied-tel")} <a class="pied-fb" href="{FACEBOOK_URL}" rel="me noopener">{ICO_FACEBOOK}Suivez-nous sur Facebook</a></p>
    <p class="pied-n">Édité par {e(NOM)}, Luxembourg. © {CFG["annee"]}</p>
  </div>
</footer>
<script src="{BASE}/site.js?v={VERSION_JS}" defer></script>
{popup}</body>
</html>
'''


_HOTE = urlparse(CFG["url"]).netloc.lower()


def liens_externes(contenu):
    """Tout lien <a> vers un autre domaine s'ouvre dans un nouvel onglet (target="_blank" + rel noopener) ; les liens internes restent dans l'onglet."""
    def un_lien(m):
        balise = m.group(0)
        h = re.search(r'\shref="(https?://[^"/?#]+)', balise)
        if not h or urlparse(h.group(1)).netloc.lower().removeprefix("www.") == _HOTE.removeprefix("www."):
            return balise
        if "target=" not in balise:
            balise = balise[:-1] + ' target="_blank">'
        r = re.search(r'\srel="([^"]*)"', balise)
        if r is None:
            balise = balise[:-1] + ' rel="noopener">'
        elif "noopener" not in r.group(1).split():
            balise = balise.replace(r.group(0), f' rel="{r.group(1)} noopener"', 1)
        return balise
    return re.sub(r"<a\s[^>]*>", un_lien, contenu)


def espaces(contenu):
    """Espace insécable avant ? ! : ; » et après « dans le texte affiché : le signe ne passe jamais seul à la ligne."""
    tete_html, corps = contenu.split("<body>", 1)
    morceaux = re.split(r"(<(script|style|pre|code|textarea)\b.*?</\2>|<[^>]+>)", corps, flags=re.S)
    for i in range(0, len(morceaux), 3):
        morceaux[i] = re.sub(r"« ", "«\u00a0", re.sub(r" (?=[?!:;»])", "\u00a0", morceaux[i]))
    return tete_html + "<body>" + "".join(m for i, m in enumerate(morceaux) if i % 3 != 2)


def ecrire(chemin_url, contenu):
    contenu = espaces(liens_externes(contenu))
    dossier = SORTIE / chemin_url if chemin_url else SORTIE
    dossier.mkdir(parents=True, exist_ok=True)
    (dossier / "index.html").write_text(contenu, encoding="utf-8")


def main():
    if SORTIE.exists():
        shutil.rmtree(SORTIE)
    SORTIE.mkdir()
    for f in ("style.css", "favicon.svg", "onest.woff2", "onest-LICENSE.txt", "site.js", "popup-ebook.js", "contact-audit.js", "test-ia.js"):
        shutil.copy(RACINE / "assets" / f, SORTIE / f)
    if (RACINE / "content" / "images").is_dir():  # captures d'écran et images des articles -> /images/
        shutil.copytree(RACINE / "content" / "images", SORTIE / "images")
    if (RACINE / "content" / "telechargements").is_dir():  # fichiers proposés dans les articles -> /telechargements/
        shutil.copytree(RACINE / "content" / "telechargements", SORTIE / "telechargements")
    (SORTIE / ".nojekyll").write_text("", encoding="utf-8")

    indexables = []
    for fichier in sorted((RACINE / "content").glob("*.html")):
        meta, corps = lire(fichier)
        slug = "" if fichier.stem == "index" else fichier.stem
        robots = meta.get("robots")
        # La page de test et son encart n'existent que si l'adresse du Worker est renseignée (site.json, "test_ia").
        service = CFG.get("test_ia", "")
        if slug == "test-visibilite-ia-luxembourg" and not service:
            continue
        encart = (f'<div class="a-carte a-carte-ia"><img class="a-ia" src="{BASE}/images/tete-ia.webp" alt="" width="260" height="285" loading="lazy"><h3>Votre site est-il lisible par les IA ?</h3><p>Un test technique gratuit, sans e-mail ni installation.</p><a class="btn" href="{BASE}/test-visibilite-ia-luxembourg/">Faire le test gratuit</a></div>'
                  if service else "")
        corps = corps.replace("{{encart_test_ia}}", encart).replace("{{test_ia}}", service).replace("{{version_js}}", VERSION_JS).replace("{{ebook}}", EBOOK_URL)
        ecrire(slug, page(slug, meta["titre"], meta["description"], remplacer(corps), robots, accueil=(slug == ""), image=meta.get("partage")))
        if not robots:
            indexables.append(slug)

    # Blog : une page de liste + un fichier par article (content/articles/*.html, hors fichiers _*)
    articles = []
    for fichier in sorted((RACINE / "content" / "articles").glob("*.html")):
        if fichier.name.startswith("_"):
            continue
        meta, corps = lire(fichier)
        articles.append((fichier.stem, meta, corps))
    articles.sort(key=lambda a: a[1]["date"], reverse=True)  # les plus récents en haut
    if articles:
        liste = '<div class="blog-liste une">' + "\n".join(
            f'<article class="carte-art">{vignette(m)}<h2><a href="{BASE}/blog/{s}/">{e(m["titre"])}</a></h2>{dates_article(m)}<p>{e(m["description"])}</p></article>'
            for s, m, _ in articles) + "</div>"
    else:
        liste = '<p class="card">Aucun article pour le moment.</p>'
    ecrire("blog", page("blog", "Blog", "Articles de l'Agence R-P Visibility sur le référencement et la visibilité en ligne.",
                        tete("<h1>Blog</h1><p>Des articles sur le référencement et la visibilité en ligne : essais, guides et consignes des moteurs expliquées simplement. Les sources sont indiquées en fin d'article.</p>") + "\n" + liste, None if articles else "noindex,follow"))
    if articles:
        indexables.append("blog")
    for slug, meta, corps in articles:
        chemin = f"blog/{slug}"
        ecrire(chemin, page(chemin, meta["titre"], meta["description"],
                            tete(f'{fil_ariane(meta["titre"])}\n<h1>{e(meta["titre"])}</h1>\n{dates_article(meta)}') + f'\n<div class="mise-article"><div class="col-texte">\n{illustration(meta)}\n{en_bref(meta)}\n{remplacer(corps)}\n{bio_auteur(meta.get("bio"))}\n</div>\n{encart_ebook()}</div>\n{a_lire_aussi(slug, meta, articles)}\n{encart_audit()}',
                            image=meta.get("image"), jsonld=donnees_article(chemin, meta)))
        indexables.append(chemin)

    # 404 (à la racine du site ; GitHub Pages ne la sert que sur un domaine à la racine)
    svg404 = (
        '<svg viewBox="0 0 520 220" role="img" aria-labelledby="e4-t e4-d"><title id="e4-t">Erreur 404</title>'
        '<desc id="e4-d">Les chiffres 4, 0 et 4. Le 0 est une loupe qui cherche en vain, avec un point d\'interrogation à l\'intérieur.</desc>'
        '<g font-family="Inter, system-ui, sans-serif" font-weight="800" font-size="170" fill="#ffb86b">'
        '<text x="30" y="170">4</text><text x="370" y="170">4</text></g>'
        '<circle cx="260" cy="104" r="62" fill="#2e1a3d" stroke="#fff" stroke-width="14"/>'
        '<path d="M306 150 L350 196" stroke="#fff" stroke-width="18" stroke-linecap="round"/>'
        '<text x="260" y="128" text-anchor="middle" font-family="Inter, system-ui, sans-serif" font-weight="800" font-size="76" fill="#fff">?</text>'
        '<circle cx="222" cy="86" r="5" fill="#12372a" fill-opacity="0"/></svg>')
    liens404 = [("", "Retour à l'accueil", True), ("/services/", "Voir les services", False),
                ("/site-vitrine/", "Site vitrine sans abonnement", False), ("/contact/", "Nous écrire", False)]
    boutons404 = " ".join(f'<a class="btn{"" if p else " btn-sec"}" href="{BASE}{u or "/"}">{t}</a>' for u, t, p in liens404)
    corps404 = (
        '<section class="tete e404"><div class="ondes" aria-hidden="true"><i></i><i></i><i></i></div><div class="e404-svg">' + svg404 + '</div>'
        '<h1>Oups, cette page a fait l\'école buissonnière</h1>'
        '<p class="lead">Elle n\'existe pas, ou plus. Nous l\'avons cherchée partout, y compris sous le canapé. '
        'Même un bon référencement ne retrouve pas une page qui n\'existe pas.</p>'
        '<p class="e404-btns">' + boutons404 + '</p>'
        '<p class="e404-auto" id="e404-auto" hidden>Retour automatique à l\'accueil dans <strong id="e404-n">15</strong> s. '
        '<button type="button" class="lien-btn" id="e404-stop">Rester ici</button></p>'
        '<p class="small">Une adresse mal recopiée ? Un ancien lien ? <a href="' + BASE + '/contact/">Dites-le-nous</a>, nous corrigerons.</p></section>'
        '<script>(function(){var a=document.getElementById("e404-auto"),n=document.getElementById("e404-n"),s=document.getElementById("e404-stop");'
        'if(!a||!n||!s)return;var t=15;a.hidden=false;var h=setInterval(function(){t--;n.textContent=t;if(t<=0){clearInterval(h);location.replace("' + (BASE or "") + '/");}},1000);'
        's.addEventListener("click",function(){clearInterval(h);a.hidden=true;});})();</script>')
    (SORTIE / "404.html").write_text(espaces(page("404", "Page introuvable", "Cette page n'existe pas.", corps404,
        "noindex,follow")), encoding="utf-8")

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
