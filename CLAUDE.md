# Règles du projet : site Agence R-P Visibility

Site vitrine statique (GitHub Pages, branche main, dossier /docs). Générateur : `python3 -I build.py` (lit content/, assets/, site.json ; écrit docs/). Ne jamais éditer docs/ à la main.

## Réglages (site.json)
- Tant que le domaine n'est pas acheté : `base` = "/agencerpvisibility", `indexable` = false (noindex + robots.txt Disallow).
- Une fois le domaine acheté : `url` = https://nouveau-domaine, `base` = "", `indexable` = true, `domaine` = "nouveau-domaine" (crée docs/CNAME), puis rebuild.
- `formspree` : identifiant du formulaire (https://formspree.io/f/<id>). Vide = le site affiche un lien e-mail à la place du formulaire.
- `email` : rpvisibility@proton.me (provisoire, l'adresse Proton doit être recréée).

## Contenu
- Pages : content/*.html (en-tête `clé: valeur`, puis `---`, puis HTML). Blog : content/articles/<slug>.html (modèle `_modele.html`) ; /blog/ reste noindex tant qu'il n'y a aucun article ; pas de dates affichées. Le lien « Blog » (en-tête et pied de page) n'apparaît que s'il existe au moins un article.
- Style proche d'Annuaire Pro Luxembourg (même structure) mais accent violet #5e00f8 ; pictogrammes SVG maison dans build.py (ICONES, appelés par {{icone:nom}}).
- Rédaction : mêmes règles que l'annuaire (voir REDACTION.md de SebRunNature/annuaireprolux) : vouvoiement, ton sobre, aucune donnée, statistique ou témoignage inventés, pas de promesse de classement, ne pas vendre des « backlinks ».

## Git
- Commit : `git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit`, push : `git -c push.negotiate=true push origin HEAD`.
- Terminer les messages de commit par les lignes Co-Authored-By et Claude-Session.

## À faire
- Recréer l'adresse Proton (le formulaire Formspree xeagwoyb est propre à ce site).
- Acheter le domaine, puis ajouter la ligne « nom de domaine enregistré chez … » dans les mentions légales.
- Activer GitHub Pages : Settings → Pages → branche main, dossier /docs.
