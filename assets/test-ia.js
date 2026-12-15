/* Page de test : interroge le Worker et affiche le résultat (texte uniquement, jamais de HTML reçu). */
(function () {
  var f = document.getElementById('test-ia'), z = document.getElementById('test-resultat');
  if (!f || !z) return;
  var SIGNE = { ok: 'M5 12.5l4.5 4.5L19 7.5', moyen: 'M12 7v6M12 17h.01', non: 'M7 7l10 10M17 7L7 17' }, ETAT = { ok: 'Correct', moyen: 'À vérifier', non: 'Problème' };
  function el(nom, classe, texte) { var e = document.createElement(nom); if (classe) e.className = classe; if (texte) e.textContent = texte; return e; }
  function signe(etat) {
    var ns = 'http://www.w3.org/2000/svg', svg = document.createElementNS(ns, 'svg'), trait = document.createElementNS(ns, 'path');
    svg.setAttribute('viewBox', '0 0 24 24'); svg.setAttribute('aria-hidden', 'true'); trait.setAttribute('d', SIGNE[etat] || SIGNE.moyen);
    svg.appendChild(trait); return svg;
  }
  function cadre() { z.textContent = ''; return z.appendChild(el('div', 'test-cadre')); }
  function erreur(texte, site) { var c = cadre(); c.appendChild(el('p', 'test-erreur', texte)); c.appendChild(audit(site)); }
  function audit(site) {
    var b = el('div', 'test-audit');
    b.appendChild(el('p', '', 'Vous voulez savoir quoi corriger, et dans quel ordre ?'));
    var a = el('a', 'test-cta', 'Recevoir l\u2019audit détaillé');
    a.href = f.dataset.contact + '&site=' + encodeURIComponent(site);
    b.appendChild(a);
    return b;
  }
  f.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var site = f.elements.url.value.trim(), bouton = f.querySelector('button');
    if (!site) return;
    bouton.disabled = true;
    z.textContent = 'Test en cours…';
    fetch(f.dataset.service + '?url=' + encodeURIComponent(site))
      .then(function (r) { return r.json(); })
      .then(function (d) {
        if (d.erreur) { erreur(d.erreur, site); return; }
        var n = d.points.filter(function (p) { return p.etat !== 'ok'; }).length, c = cadre(), tete = el('div', 'test-tete');
        tete.appendChild(el('h2', '', n ? n + (n > 1 ? ' points à regarder' : ' point à regarder') : 'Rien ne bloque sur les points testés'));
        tete.appendChild(el('p', 'test-adresse', d.adresse));
        c.appendChild(tete);
        var ul = el('ul', 'test-points');
        d.points.forEach(function (p) {
          var li = el('li', 't-' + p.etat), s = el('span', 'test-signe');
          s.setAttribute('role', 'img'); s.setAttribute('aria-label', ETAT[p.etat]); s.appendChild(signe(p.etat));
          var tx = el('div'); tx.appendChild(el('strong', '', p.titre)); tx.appendChild(el('span', '', p.texte));
          li.appendChild(s); li.appendChild(tx); ul.appendChild(li);
        });
        c.appendChild(ul);
        c.appendChild(audit(d.adresse));
      })
      .catch(function () { erreur('Le test est indisponible pour le moment.', site); })
      .then(function () { bouton.disabled = false; });
  });
})();
