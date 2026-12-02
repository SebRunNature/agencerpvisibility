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
- Référencement local (décidé le 2 déc. 2026) : « Luxembourg » dans le H1, et dans le titre quand le sujet est local, seulement si c'est naturel, sans règle systématique ni bourrage. Pour les nouveaux articles de blog et nouvelles pages à sujet local : « luxembourg » dans l'URL aussi (ex. /claude-assistant-seo-luxembourg/). Les pages déjà publiées et traitées gardent leur URL (GitHub Pages ne fait pas de vraie redirection 301). Le côté local se joue surtout dans le contenu, pas dans l'URL.
- Rédaction : mêmes règles que l'annuaire (voir REDACTION.md de SebRunNature/annuaireprolux) : vouvoiement, ton sobre, aucune donnée, statistique ou témoignage inventés, pas de promesse de classement, ne pas vendre des « backlinks ».
- Ton propre à l'agence (décidé le 1er déc. 2026) : sérieux sur le fond, avec une touche fun et humoristique (pince-sans-rire, en petite dose, jamais forcée) dans les articles de blog, les pages explicatives et les intros. Pas d'humour sur les tarifs, les mentions légales, la confidentialité, ni sur une entreprise précise ; si rien de drôle ne vient naturellement, ne rien ajouter. Cette règle prime sur « pas d'humour dans les pages fixes » de REDACTION.md, pour ce site seulement.
- Honnêteté sur GitHub Pages : ne jamais présenter la solution comme « à la portée de tous en trois clics » ni comme « 100 % gratuite » (le nom de domaine est payant ; un formulaire demande un service externe) ; rappeler que les conditions de GitHub Pages interdisent l'hébergement gratuit d'une activité commerciale en ligne (boutique, paiement) ; le site vitrine reste le cas d'usage. Limites à vérifier dans la doc GitHub avant publication (1 Go de site, 100 Go de bande passante par mois, soft).

## Git
- Commit : `git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit`, push : `git -c push.negotiate=true push origin HEAD`.
- Terminer les messages de commit par les lignes Co-Authored-By et Claude-Session.

## À faire
- Recréer l'adresse Proton (le formulaire Formspree xeagwoyb est propre à ce site).
- Acheter le domaine, puis ajouter la ligne « nom de domaine enregistré chez … » dans les mentions légales.
- Activer GitHub Pages : Settings → Pages → branche main, dossier /docs.
- Contenu GitHub (décidé le 1er déc. 2026) : 1) page explicative simple « site vitrine sans abonnement » (page pilier) ; 2) article de blog détaillé (tutoriel étape par étape, captures d'écran réelles) ; 3) maillage interne dans les deux sens (page ↔ article ↔ services ↔ contact) ; 4) dans le pied de page de l'annuaire, relier « Création de site vitrine » à la page de l'agence ; 5) quand tout est en place, vérifier l'indexation (Search Console).
- Articles de blog à écrire (liste décidée) : Search Console avec/sans accès ; erreurs 404 ; titres et descriptions ; GitHub (c'est quoi, comment ça marche : tutoriel avec captures) ; « Page 404 : à quoi ça sert, et pourquoi la soigner ? » (ton fun, montrer la 404 du site en exemple ; une vraie 404 n'est jamais indexée, d'où l'article indexable à part).
- Article futur (idée du 2 déc. 2026) : « Acquisition de backlinks » traitée en profondeur : comment un site jeune gagne des liens légitimes (contenus utiles, mentions naturelles, partenariats, annuaires sérieux). L'acquisition de liens n'est pas interdite par Google ; ce qui l'est, ce sont les schémas de liens destinés à manipuler le classement (achat sans rel="sponsored", échanges massifs…). Ne jamais promettre de classement ni vendre des « backlinks » comme argument marketing.

## Bio d'auteur (articles du blog)
- Chaque article du blog se termine par l'encart « À propos de l'auteur » (`bio_auteur()` dans build.py) : phrase fixe + une phrase adaptée au sujet, dans le champ d'en-tête `bio:` + liens courts à pictogrammes SVG (Agence RP, Annuaire Pro LU, Run Nature, LinkedIn, X). Même règle que l'annuaire : sobre, aucun fait inventé.

## Liens externes
- Tout lien vers un autre domaine s'ouvre dans un nouvel onglet (`target="_blank"` + `rel="noopener"`, ajoutés automatiquement par `liens_externes()` dans build.py à l'écriture de chaque page) ; les liens internes (même domaine) restent dans l'onglet. Ne pas écrire `target` à la main.
