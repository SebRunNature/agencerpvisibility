/* Site : menu mobile, démonstrations qui avancent avec le défilement, haut de l'accueil. Sans JavaScript, tout s'affiche dans son état final. */
(function () {
  var haut = document.querySelector('.top'), burger = haut && haut.querySelector('.burger');
  function menu(o) {
    haut.classList.toggle('ouvert', o);
    burger.setAttribute('aria-expanded', o);
    burger.setAttribute('aria-label', o ? 'Fermer le menu' : 'Ouvrir le menu');
  }
  if (burger) {
    burger.addEventListener('click', function () { menu(!haut.classList.contains('ouvert')); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && haut.classList.contains('ouvert')) { menu(false); burger.focus(); } });
  }
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  function borne(x) { return Math.min(1, Math.max(0, x)); }
  function lisse(x) { return x * x * (3 - 2 * x); }
  var pas = [].slice.call(document.querySelectorAll('[data-p]')), scene = document.getElementById('scene'),
      dit = document.getElementById('dit'), mots = [];
  if (dit) {
    var texte = dit.textContent.split(' ');
    dit.textContent = '';
    texte.forEach(function (m, i) {
      if (i) dit.appendChild(document.createTextNode(' '));
      var s = document.createElement('span'); s.textContent = m; dit.appendChild(s); mots.push(s);
    });
  }
  function defile() {
    var v = innerHeight;
    if (scene) scene.style.setProperty('--y', Math.min(scrollY, 900) * .16);
    if (dit) {
      var a = borne((v * .88 - dit.getBoundingClientRect().top) / (v * .55));
      mots.forEach(function (m, i) { m.style.setProperty('--o', .16 + .84 * borne(a * (mots.length + 3) - i)); });
    }
    pas.forEach(function (el) {
      var b = el.getBoundingClientRect(), p = borne((v - b.top) / (v * .5 + Math.min(b.height, v) * .5));
      el.style.setProperty('--p', lisse(p));
      el.style.setProperty('--q', lisse(borne((p - .62) / .32)));
      el.style.setProperty('--k', lisse(borne((p - .5) / .4)));
    });
  }
  var attente = false;
  function demande() { if (!attente) { attente = true; requestAnimationFrame(function () { attente = false; defile(); }); } }
  if (scene || dit || pas.length) { addEventListener('scroll', demande, { passive: true }); addEventListener('resize', demande); defile(); }

  /* Haut de l'accueil : la recherche s'écrit, les vérifications se cochent, la fiche monte. Une seule fois. */
  var frappe = document.getElementById('frappe');
  if (!frappe) return;
  var phrase = frappe.textContent, curseur = document.getElementById('curseur'), fiche = document.getElementById('fiche-ex'),
      coches = [].slice.call(scene.querySelectorAll('.li')), debut;
  function temps(t) {
    frappe.textContent = phrase.slice(0, Math.max(0, Math.floor((t - 1300) / 75)));
    curseur.style.opacity = Math.floor(t / 450) % 2;
    fiche.style.setProperty('--k', 1 - Math.pow(1 - borne((t - 2900) / 700), 3));
    coches.forEach(function (c, i) {
      var x = borne((t - 1500 - i * 420) / 350);
      c.style.setProperty('--c', x ? 1 + 2.2 * Math.pow(x - 1, 3) + 1.2 * Math.pow(x - 1, 2) : 0);
    });
  }
  function image(t) {
    if (debut === undefined) debut = t;
    temps(t - debut);
    if (t - debut < 6000) requestAnimationFrame(image); else curseur.style.opacity = 0;
  }
  requestAnimationFrame(image);
})();
