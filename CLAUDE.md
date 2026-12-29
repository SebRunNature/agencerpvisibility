# Règles du projet : site Agence R-P Visibility

Site vitrine statique (GitHub Pages, branche main, dossier /docs). Générateur : `python3 -I build.py` (lit content/, assets/, site.json ; écrit docs/). Ne jamais éditer docs/ à la main.

## Réglages (site.json)
- Tant que le domaine n'est pas acheté : `base` = "/agencerpvisibility", `indexable` = false (noindex + robots.txt Disallow).
- Une fois le domaine acheté : `url` = https://nouveau-domaine, `base` = "", `indexable` = true, `domaine` = "nouveau-domaine" (crée docs/CNAME), puis rebuild.
- `formspree` : identifiant du formulaire (https://formspree.io/f/<id>). Vide = le site affiche un lien e-mail à la place du formulaire.
- `email` : rpvisibility@proton.me (provisoire, l'adresse Proton doit être recréée).

## Contenu
- Pages : content/*.html (en-tête `clé: valeur`, puis `---`, puis HTML). Blog : content/articles/<slug>.html (modèle `_modele.html`) ; /blog/ reste noindex tant qu'il n'y a aucun article ; dates affichées depuis le 28 déc. 2026 (voir « Page Blog »). Le lien « Blog » (en-tête et pied de page) n'apparaît que s'il existe au moins un article.
- Style proche d'Annuaire Pro Luxembourg (même structure) mais couleurs du logo (accent #6b3f87, mauve #8e5ba8, prune #2e1a3d ; ancien violet #5e00f8 abandonné le 8 déc. 2026) ; pictogrammes SVG maison dans build.py (ICONES, appelés par {{icone:nom}}).
- Référencement local (décidé le 2 déc. 2026) : « Luxembourg » dans le H1, et dans le titre quand le sujet est local, seulement si c'est naturel, sans règle systématique ni bourrage. Pour les nouveaux articles de blog et nouvelles pages à sujet local : « luxembourg » dans l'URL aussi (ex. /claude-assistant-seo-luxembourg/). Les pages déjà publiées et traitées gardent leur URL (GitHub Pages ne fait pas de vraie redirection 301). Le côté local se joue surtout dans le contenu, pas dans l'URL.
- Rédaction : mêmes règles que l'annuaire (voir REDACTION.md de SebRunNature/annuaireprolux) : vouvoiement, ton sobre, aucune donnée, statistique ou témoignage inventés, pas de promesse de classement, ne pas vendre des « backlinks ».
- Voix (décidée le 22 déc. 2026 par sébastien) : « nous » sur les pages fixes ; « je » dans les articles du blog (signés Sébastien), jamais « nous » ni « notre » ; pour les services et outils, dire « l'agence » (« L'agence crée des sites vitrines »). Quand un site cité est à lui (annuaire, moinscher.lu, Run Nature, Montre de Vie), le dire.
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
- Articles de blog à écrire (liste décidée) : Search Console avec/sans accès ; titres et descriptions. Publiés le 8 déc. 2026 : « Search Console ou Google Analytics » (/blog/search-console-ou-google-analytics-luxembourg/) et « Mise à jour anti-spam de Google » (/blog/mise-a-jour-anti-spam-google-luxembourg/). Déjà publiés (2 déc. 2026) : recherche IA / GEO ; GitHub Pages (tutoriel) ; « Page 404 : la soigner, et pourquoi ne pas la rediriger » (accroche : une vraie 404 n'est jamais indexée, d'où un article indexable à part).
- Article futur (idée du 2 déc. 2026) : « Acquisition de backlinks » traitée en profondeur : comment un site jeune gagne des liens légitimes (contenus utiles, mentions naturelles, partenariats, annuaires sérieux). L'acquisition de liens n'est pas interdite par Google ; ce qui l'est, ce sont les schémas de liens destinés à manipuler le classement (achat sans rel="sponsored", échanges massifs…). Ne jamais promettre de classement ni vendre des « backlinks » comme argument marketing.

## Structure d'un article de blog (décidée le 2 déc. 2026)
- Ordre : titre (H1) → illustration SVG → encart « En bref » → article détaillé → sources → encart « À propos de l'auteur » (bio) → « À lire aussi » → encart audit.
- En-tête du fichier content/articles/<slug>.html : `titre:`, `description:`, `bio:`, `bref:` (réponse courte), `question:` (facultative), `image:` (nom du fichier SVG sans extension). Le modèle `_modele.html` reprend ces champs.
- Encart « En bref » : réponse simple, rapide et complète en 3-4 lignes, sous forme question-réponse (la question en gras) ou, si l'article s'y prête, comme un résumé direct (cas de l'article GitHub, sans question). Il ne reprend que ce que dit l'article, sans fait ni chiffre nouveau. Il est écrit pour le lecteur pressé : ce n'est pas une « méthode IA » (Google ne demande aucune optimisation spécifique), donc texte visible uniquement, pas de JSON-LD FAQ ni de balisage particulier. Rendu par `en_bref()` dans build.py.
- Illustration : un SVG simple et stylisé, un par article, dans content/illustrations/<nom>.svg (viewBox 640×240, mauve #6b3f87, fond #f6f0f9, traits #dcc9e6, formes géométriques, pas de texte sauf éventuellement une pastille comme « 404 »). Il porte `role="img"`, un `<title>` et un `<desc>` utiles, et il est inséré en ligne par `illustration()` dans build.py. Pas d'emoji, pas de personnage, pas de logo de marque.
- Texte détaillé : l'explication complète vient après l'encart, avec les sources réelles en fin d'article (liens `rel="noopener"`).

## Maillage interne (22 déc. 2026, validé)
- Bloc « À lire aussi » (`a_lire_aussi()` dans build.py) entre la bio et l'encart audit : champ d'en-tête `voir:` = trois adresses d'articles séparées par des virgules, choisies à la main. À chaque nouvel article : remplir `voir:` et l'ajouter au `voir:` d'au moins un article proche.
- Tout nouvel article reçoit au moins un lien dans le texte d'une autre page (pas seulement la liste du blog).
- Ancres : dire où mène le lien (pas de « En savoir plus », « un autre article »). « site vitrine sans abonnement » → /site-vitrine/ ; « guide GitHub Pages » → l'article. Ne pas mélanger les deux.
- Repères dans /services/ : #referencement, #referencement-local, #contenus.
- Liens soulignés dans les textes (style.css) ; un lien avec une classe (bouton…) ne l'est pas.
- Pied de page : ligne `PIED_SERVICES` puis ligne `PIED`. Fil d'Ariane des articles : Accueil › Blog › titre.

## Bio d'auteur (articles du blog)
- Chaque article du blog se termine par l'encart « À propos de l'auteur » (`bio_auteur()` dans build.py) : prénom « Sébastien » sous le titre (`BIO_NOM`, demandé le 22 déc. 2026) + phrase fixe + une phrase adaptée au sujet, dans le champ d'en-tête `bio:` + liens courts à pictogrammes SVG (Agence RP, LinkedIn, X ; Annuaire Pro LU et Run Nature retirés le 8 déc. 2026). Même règle que l'annuaire : sobre, aucun fait inventé.

## Pop-up « E-book gratuit » et encart audit (17 déc. 2026, remplace la pop-up audit du 13 déc.)
- `assets/popup-ebook.js` (chargé par `page()` dans build.py) : e-book « SEO & GEO, l'essentiel pour ceux qui n'ont pas le temps », un seul bouton « Recevoir l'e-book gratuit » → https://payhip.com/b/M3Vr2 (`EBOOK_URL`, Payhip à 0 € recueille l'e-mail). S'ouvre après 8 s (choix du user : 20 s et 10 s jugés trop longs), une seule fois par visiteur (`localStorage`, clé `rp_popup_ebook_vu`, posée à l'affichage), aucun cookie. Ordinateur : fenêtre centrée, fond flouté (verre dépoli), couverture penchée en 3D (content/images/ebook-seo-geo.webp) ; mobile : panneau compact en bas, sans voile. Absente de /contact/, /mentions-legales/, /confidentialite/ et 404 (`POPUP_EXCLUS`).
- Encart « Audit SEO gratuit » (`encart_audit()` dans build.py, classes `.encart-audit`/`.ea-*` dans style.css) : bande abricot sur toute la largeur, à la fin de chaque article (après la bio). Retiré de l'accueil le 17 déc. 2026 (il jurait avec l'encart tasse de café) : sur Contact, l'encart « Audit SEO gratuit » du haut joue ce rôle. Accroche « Un audit SEO. Gratuit. Vraiment. » + « Positions, technique, concurrents, IA. Pas de jargon, pas de piège, pas d'engagement. » ; bouton « Je veux mon audit gratuit » → /contact/?audit=gratuit. Aucun délai de rapport annoncé.
- Une seule pop-up sur le site : ne pas en ajouter une seconde.
- Encarts `.encart` : fond clair arrondi, sans filet (29 déc. 2026).
- `assets/contact-audit.js` (page Contact seulement) : avec `?audit=gratuit`, préremplit le message (« Je souhaite un audit SEO gratuit. »), rend le champ « Adresse de votre site » obligatoire et met l'objet Formspree à jour, met l'encart « Audit SEO gratuit » en avant. L'encart est toujours visible en haut de la page Contact.

- Formulaire de contact (13 déc. 2026) : six champs, trois facultatifs : entreprise, adresse du site (`site`), téléphone (`telephone`) ; la politique de confidentialité les mentionne.

## Facebook (14 déc. 2026)
- Page : https://www.facebook.com/AgenceRPVisibility/ (`FACEBOOK_URL` dans build.py) : lien avec l'icône officielle dans le pied de page de toutes les pages, et `sameAs` dans les données structurées de l'accueil.

## Image de partage sur les réseaux (14 déc. 2026)
- Chaque page a og:image et twitter:card (`balises_partage()` dans build.py). Articles : content/images/partage/<image>.png ; autres pages : defaut.png.
- Après l'ajout d'une illustration d'article : `python3 tools/partage.py`, puis build.

## Design du site (29 déc. 2026, croquis validé par sébastien ; remplace celui du 14 déc.)
- Inspiration : la page Letzfuel de pixelfoundry.lu, adaptée à l'agence. Fond prune `--nuit`, accent abricot `--abri`, bandes claires `--pale`, police Onest hébergée sur le site (`assets/onest.woff2`, licence OFL à côté ; ne pas charger de police depuis Google). Textes alignés à gauche.
- Haut des pages : `<section class="tete">` (fond prune, ondes du logo, H1 + introduction), avec un objet à droite si `tete avec` + `.obj`. Accueil : `hero-a`, puis bandes `dit`, `nuit`, `clair`, `blanc`, `fin`. Dans une page de texte, une bande de couleur = `nuit pleine` ou `clair pleine`.
- Démonstrations animées (téléphones, avant / après, plan, horaires) : content/demos/*.html, appelées par `{{demo:nom}}`, toujours `aria-hidden` et avec des exemples neutres (« Votre entreprise »), jamais une vraie entreprise ni une promesse de place.
- `assets/site.js` : menu mobile et avancée des démonstrations au défilement (`data-p` → `--p`, `--q`, `--k`). Sans JavaScript ou avec animations réduites, tout s'affiche dans son état final.
- Boutons : abricot, coins 14 px, léger soulèvement au survol ; `btn-n` (prune) sur fond abricot.
- Tasse de café (content/images/tasse-cafe.webp) : bandeau de fin de l'accueil et haut de Contact. Pas de dessin façon emoji.
- `espaces()` dans build.py met les espaces insécables avant ? ! : ; » : écrire une espace normale dans content/.

## Test technique « visibilité IA » (14 déc. 2026)
- Étapes retenues : test technique + audit gratuit. Le test en direct auprès des IA est mis de côté. Aucune promesse de citation, pas de note chiffrée.
- `worker/test-ia.js` : Worker Cloudflare (à coller dans le tableau de bord Cloudflare ; redéployer après toute modification). `assets/test-ia.js` + content/test-visibilite-ia-luxembourg.html.
- site.json `test_ia` = adresse du Worker. Vide : ni page ni encart sur l'accueil.

## Cache du CSS
- build.py ajoute `?v=<empreinte>` à l'adresse de style.css (`VERSION_CSS`) : toute modification du CSS est visible tout de suite, sans vider le cache du navigateur.

## Liens externes
- Tout lien vers un autre domaine s'ouvre dans un nouvel onglet (`target="_blank"` + `rel="noopener"`, ajoutés automatiquement par `liens_externes()` dans build.py à l'écriture de chaque page) ; les liens internes (même domaine) restent dans l'onglet. Ne pas écrire `target` à la main.

## Images et schémas dans les articles (6 déc. 2026)
- Captures d'écran : fichiers JPG dans content/images/ (copiés vers /images/ par build.py), insérées dans l'article avec `<figure class="capture"><img src="{{base}}/images/nom.jpg" alt="…" width height loading="lazy"><figcaption>…</figcaption></figure>`. Masquer toute information de compte (e-mail, identifiant) avant d'ajouter une capture.
- Schéma en ligne dans le corps d'un article : `{{svg:nom}}` = content/illustrations/nom.svg (mêmes couleurs que l'illustration d'en-tête ; texte court autorisé pour un schéma, pas de logo de marque).
- Articles liés : « Cloudflare, c'est quoi ? » (captures moinscher.lu) et GitHub Pages (captures Annuaire Pro Luxembourg), qui se renvoient l'un à l'autre ; le pied de page de l'annuaire pointe vers l'article Cloudflare.

## Accueil et référencement local (8 déc. 2026)
- Accueil : titre « Être trouvé sur Google. Sans jargon. » avec trois téléphones ; 3 services avec démonstration (SEO, Référencement local, Contenus et présence en ligne) ; une phrase sur le GEO (pas de sigle AEO, pas de « référencement commercial / produit ») ; « Ce que nous avons construit » (Annuaire Pro Luxembourg, moinscher.lu, puis bouton « En voir plus » = `<details>` natif : texte sur les applications hébergées sur GitHub Pages et 3 cartes, Suivi trail, Minuteur d'intervalle, Montre de Vie, ajoutés le 9 déc. 2026 ; aperçus `apercu-*.jpg` 928×461 dans content/images/) ; 3 étapes ; foire aux questions en `<details>` ; bandeau de contact. Rester simple d'entretien : pas de vidéo, carrousel ni bibliothèque.
- Haut de l'accueil (22 déc. 2026, demande de sébastien) : un seul bouton, « Tester mon site gratuitement » → /test-visibilite-ia-luxembourg/. Ne pas y remettre « Parlons de votre site », déjà dans le menu.
- L'agence crée ou améliore les fiches Google (Google Business Profile) ; ne jamais garantir une place sur la carte.
- Le texte fixe de la bio d'auteur (`BIO_FIXE`) ne parle plus de trail ni de course à pied.

## En-tête et téléphone (8 déc. 2026)
- En-tête flottant prune (29 déc. 2026) : logo clair (content/images/logo-agence-rp-visibility-clair.png, cliquable ; la version foncée sert aux données structurées et aux images de partage, alt « Agence R-P Visibility, référencement SEO au Luxembourg »), menu, bouton « Parlons de votre site », numéro fixe avec combiné SVG ; numéro visible aussi sur mobile, icône seule sous 370 px.
- Numéro : fixe 26 33 11 04 (site.json), affiché en clair et cliquable partout. Il remplace le GSM : ne plus publier le GSM ni utiliser de bouton « Voir le numéro ».

## Phrases d'avertissement et hébergement (8 déc. 2026)
- Pas de petite phrase d'avertissement isolée sous une section (« aucun prestataire ne peut garantir… ») : cela fait texte d'IA. Une limite utile s'intègre dans le paragraphe, en une phrase simple, ou on la retire. Toujours aucune promesse de classement.
- Hébergement : l'agence travaille avec GitHub Pages (Annuaire Pro Luxembourg) et Cloudflare (moinscher.lu) ; présenter le choix selon le projet, pas GitHub seul.

## Page Blog (8 déc. 2026)
- Chaque article y apparaît en carte avec son illustration en vignette (`vignette()` dans build.py), titre et description ; le plus récent en grand, puis deux colonnes, une sur mobile. D'où : tout article a un champ `image:`.
- Classement (8 déc. 2026) : les plus récents en haut, d'après le champ d'en-tête `date: AAAA-MM-JJ` (obligatoire ; heure facultative pour départager deux articles du même jour).
- Dates affichées (28 déc. 2026, demande de sébastien) : « Publié le … » et « Mis à jour le … » sous le titre de l'article et sur les cartes du blog (`dates_article()` dans build.py), reprises dans les données structurées BlogPosting. Champ facultatif `maj: AAAA-MM-JJ`, à changer seulement quand le contenu change vraiment (information ajoutée ou corrigée), pas pour un lien, une faute ou une mise en page.

## Fichiers à télécharger (22 déc. 2026)
- `content/telechargements/` est copié vers /telechargements/ par build.py. L'extension `url-helper-brave.zip` y est proposée par l'article « Soumettre son site à Brave Search » : remplacer le zip à chaque nouvelle version et vérifier que les captures de l'article correspondent encore.

## Page de l'e-book (22 déc. 2026)
- `content/ebook-seo-geo-luxembourg.html` → /ebook-seo-geo-luxembourg/ : présente l'e-book « SEO & GEO ». Un seul bouton Payhip (`{{ebook}}` = `EBOOK_URL`), volontairement en bas de page (demande de sébastien : lire avant de cliquer). La pop-up ne s'affiche pas sur cette page ; ailleurs elle mène toujours directement à Payhip.
- Aperçus de pages : content/images/ebook-seo-geo-page-*.webp, à refaire si le PDF change. Image de partage : champ d'en-tête `partage:` (nom du fichier dans content/images/partage/), générée par `ebook()` dans tools/partage.py.
- Liens vers la page : pied de page, Services, test de visibilité IA, articles GEO et Search Console.

## Largeur des articles et colonne de droite (22 déc. 2026, demande de sébastien)
- Comme sur l'annuaire : texte de 621,22 px et colonne de droite de 279 px (`.mise-article`), de l'illustration à la bio (le titre est dans la bande sombre depuis le 29 déc. 2026), sur tous les articles. « À lire aussi » et l'encart audit restent en pleine largeur dessous. Une seule colonne sous 860 px : l'encart vient alors après la bio.
- La colonne porte l'encart de l'e-book (`encart_ebook()` dans build.py), qui mène à /ebook-seo-geo-luxembourg/ (`EBOOK_PAGE`), jamais directement à Payhip.
