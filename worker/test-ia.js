// Worker Cloudflare « test technique » : lit la page d'un site, son robots.txt et son plan de site.
// Aucun appel à une IA, aucune clé, aucune adresse enregistrée.
const ORIGINES = ['https://agence-r-p-visibility.eu', 'https://www.agence-r-p-visibility.eu'];
const UA = 'Mozilla/5.0 (compatible; AgenceRPVisibility-Test/1.0; +https://agence-r-p-visibility.eu/test-visibilite-ia-luxembourg/)';
const ROBOTS = [['OAI-SearchBot', 'ChatGPT (recherche)'], ['Googlebot', 'Google, y compris ses réponses IA'],
  ['Bingbot', 'Bing'], ['PerplexityBot', 'Perplexity'], ['Claude-SearchBot', 'Claude (recherche)']];
const MAX = 1500000;
const visites = new Map(); // limite indicative : 10 tests par minute et par adresse IP

function adresse(texte) {
  let t = String(texte || '').trim();
  if (!t || t.length > 300) return null;
  if (!/^https?:\/\//i.test(t)) t = 'https://' + t;
  let u;
  try { u = new URL(t); } catch { return null; }
  if (!/^https?:$/.test(u.protocol) || u.port || u.username || u.password) return null;
  if (!/^([a-z0-9-]+\.)+([a-z]{2,}|xn--[a-z0-9-]+)$/i.test(u.hostname)) return null;
  if (/\.(local|localhost|internal|lan|home|test|arpa)$/i.test(u.hostname)) return null;
  u.hash = '';
  return u;
}

async function lire(u) {
  for (let i = 0; i < 5; i++) {
    const r = await fetch(u.href, { redirect: 'manual', headers: { 'user-agent': UA, accept: 'text/html,text/plain,application/xml;q=0.9,*/*;q=0.8' }, signal: AbortSignal.timeout(8000) });
    if (r.status >= 300 && r.status < 400 && r.headers.get('location')) {
      u = adresse(new URL(r.headers.get('location'), u).href);
      if (!u) throw new Error('redirection refusée');
      continue;
    }
    let texte = '';
    if (r.body) {
      const lecteur = r.body.getReader(), dec = new TextDecoder();
      let n = 0;
      while (n < MAX) {
        const { done, value } = await lecteur.read();
        if (done) break;
        n += value.length;
        texte += dec.decode(value, { stream: true });
      }
      lecteur.cancel().catch(() => {});
    }
    return { url: u, statut: r.status, entetes: r.headers, texte };
  }
  throw new Error('trop de redirections');
}

function groupes(robots) {
  const liste = [];
  let g = null, regles = false;
  for (const ligne of robots.split(/\r?\n/)) {
    const m = ligne.replace(/#.*/, '').match(/^\s*([A-Za-z-]+)\s*:\s*(.*?)\s*$/);
    if (!m) continue;
    const cle = m[1].toLowerCase(), v = m[2];
    if (cle === 'user-agent') {
      if (!g || regles) { g = { agents: [], regles: [] }; liste.push(g); regles = false; }
      g.agents.push(v.toLowerCase());
    } else if (g && (cle === 'allow' || cle === 'disallow')) {
      regles = true;
      if (v) g.regles.push({ permis: cle === 'allow', motif: v });
    }
  }
  return liste;
}

function autorise(liste, robot, chemin) {
  let choisis = liste.filter(g => g.agents.includes(robot.toLowerCase()));
  if (!choisis.length) choisis = liste.filter(g => g.agents.includes('*'));
  let meilleur = null;
  for (const r of choisis.flatMap(g => g.regles)) {
    const fin = r.motif.endsWith('$');
    const corps = (fin ? r.motif.slice(0, -1) : r.motif).replace(/[.+?^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*');
    if (!new RegExp('^' + corps + (fin ? '$' : '')).test(chemin)) continue;
    if (!meilleur || r.motif.length > meilleur.motif.length || (r.motif.length === meilleur.motif.length && r.permis)) meilleur = r;
  }
  return !meilleur || meilleur.permis;
}

const balise = (html, nom) => html.match(new RegExp(`<meta\\b[^>]*name\\s*=\\s*["']${nom}["'][^>]*>`, 'i'))?.[0] || '';
const contenu = b => (b.match(/content\s*=\s*"([^"]*)"/i) || b.match(/content\s*=\s*'([^']*)'/i))?.[1].trim() || '';

async function analyser(u) {
  const page = await lire(u);
  if (page.statut >= 400 || !/html/i.test(page.entetes.get('content-type') || '')) {
    return { erreur: `Nous n'avons pas pu lire cette page (réponse ${page.statut}). Le site refuse peut-être les visites automatiques : un audit permettra de le vérifier.` };
  }
  const points = [];
  const point = (etat, titre, texte) => points.push({ etat, titre, texte });
  const origine = page.url.origin, chemin = page.url.pathname + page.url.search;

  point(page.url.protocol === 'https:' ? 'ok' : 'non', 'Connexion sécurisée (HTTPS)',
    page.url.protocol === 'https:' ? 'Le site répond en HTTPS.' : 'Le site répond sans chiffrement.');

  let robots = null, texteRobots = '';
  try {
    const r = await lire(new URL('/robots.txt', origine));
    if (r.statut < 400 && !/<html/i.test(r.texte.slice(0, 500))) { texteRobots = r.texte; robots = groupes(r.texte); }
    else if (r.statut < 500 && r.statut !== 429) robots = [];
  } catch {}
  if (robots === null) point('moyen', 'Fichier robots.txt', "Le fichier n'a pas pu être lu : à vérifier.");
  else for (const [robot, nom] of ROBOTS) {
    const ok = autorise(robots, robot, chemin);
    point(ok ? 'ok' : 'non', nom, ok ? `Le robot ${robot} n'est pas bloqué par robots.txt.` : `Le robot ${robot} est bloqué par robots.txt.`);
  }

  const html = page.texte.replace(/<!--[\s\S]*?-->/g, ' ');
  const noindex = /noindex|\bnone\b/i.test(contenu(balise(html, 'robots')) + ' ' + (page.entetes.get('x-robots-tag') || ''));
  point(noindex ? 'non' : 'ok', 'Page autorisée dans les résultats', noindex ? 'La page demande à ne pas être indexée (noindex).' : "Aucune consigne « noindex » trouvée.");

  const titre = (html.match(/<title[^>]*>([\s\S]*?)<\/title>/i)?.[1] || '').trim();
  point(titre ? 'ok' : 'non', 'Titre de la page', titre ? 'La page a un titre.' : "La page n'a pas de titre.");
  const desc = contenu(balise(html, 'description'));
  point(desc ? 'ok' : 'moyen', 'Description', desc ? 'La page a une description.' : "La page n'a pas de description.");
  const h1 = /<h1[\s>]/i.test(html);
  point(h1 ? 'ok' : 'moyen', 'Titre principal (H1)', h1 ? 'Un titre principal est présent.' : 'Aucun titre principal trouvé.');

  const corps = (html.match(/<body[\s\S]*/i)?.[0] || html).replace(/<(script|style|noscript|svg|template)\b[\s\S]*?<\/\1>/gi, ' ').replace(/<[^>]+>/g, ' ');
  const mots = (corps.match(/[\p{L}\p{N}]{2,}/gu) || []).length;
  point(mots >= 150 ? 'ok' : mots >= 50 ? 'moyen' : 'non', 'Texte lisible sans JavaScript',
    mots >= 150 ? `Environ ${mots} mots lisibles directement dans la page.` : `Environ ${mots} mots lisibles sans exécuter de script : certains robots risquent de voir peu de contenu.`);

  const donnees = /<script[^>]+application\/ld\+json/i.test(html);
  point(donnees ? 'ok' : 'moyen', 'Données structurées', donnees ? 'Des données structurées sont présentes.' : "Aucune donnée structurée trouvée. Ce n'est pas obligatoire.");

  const declare = texteRobots.match(/^\s*sitemap\s*:\s*(\S+)/im)?.[1];
  let plan = false;
  try {
    const s = adresse(declare || origine + '/sitemap.xml');
    if (s) { const r = await lire(s); plan = r.statut < 400 && (/<(urlset|sitemapindex)/i.test(r.texte) || /\.gz$/i.test(s.pathname)); }
  } catch {}
  point(plan ? 'ok' : 'moyen', 'Plan du site (sitemap)', plan ? 'Un plan du site a été trouvé.' : "Aucun plan du site trouvé à l'adresse habituelle.");

  return { adresse: page.url.href, points };
}

export default {
  async fetch(requete) {
    const origine = requete.headers.get('origin') || '';
    const entetes = { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', vary: 'origin' };
    if (ORIGINES.includes(origine)) entetes['access-control-allow-origin'] = origine;
    const repondre = (donnees, statut = 200) => new Response(JSON.stringify(donnees), { status: statut, headers: entetes });
    if (requete.method !== 'GET' || !ORIGINES.includes(origine)) return repondre({ erreur: 'Accès réservé au site agence-r-p-visibility.eu.' }, 403);
    const ip = requete.headers.get('cf-connecting-ip') || '?', t = Date.now();
    const recents = (visites.get(ip) || []).filter(x => t - x < 60000);
    if (recents.length >= 10) return repondre({ erreur: 'Trop de tests à la suite. Réessayez dans une minute.' }, 429);
    if (visites.size > 5000) visites.clear();
    visites.set(ip, [...recents, t]);
    const u = adresse(new URL(requete.url).searchParams.get('url'));
    if (!u) return repondre({ erreur: 'Adresse non reconnue. Exemple : www.votre-site.lu' }, 400);
    try { return repondre(await analyser(u)); }
    catch { return repondre({ erreur: "Le site n'a pas répondu à temps, ou l'adresse n'existe pas." }, 502); }
  }
};
