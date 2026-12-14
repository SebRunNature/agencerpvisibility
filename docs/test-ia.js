/* Page de test : interroge le Worker et affiche le résultat (texte uniquement, jamais de HTML reçu). */
(function () {
  var f = document.getElementById('test-ia'), z = document.getElementById('test-resultat');
  if (!f || !z) return;
  var SIGNE = { ok: '✓', moyen: '!', non: '✕' }, ETAT = { ok: 'Correct', moyen: 'À vérifier', non: 'Problème' };
  function el(nom, classe, texte) { var e = document.createElement(nom); if (classe) e.className = classe; if (texte) e.textContent = texte; return e; }
  function audit(site) {
    var b = el('div', 'test-audit');
    b.appendChild(el('p', '', 'Vous voulez savoir quoi corriger, et dans quel ordre ?'));
    var a = el('a', 'btn', 'Recevoir mon audit gratuit');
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
        z.textContent = '';
        if (d.erreur) { z.appendChild(el('p', 'test-erreur', d.erreur)); z.appendChild(audit(site)); return; }
        var n = d.points.filter(function (p) { return p.etat !== 'ok'; }).length;
        z.appendChild(el('h2', '', n ? n + (n > 1 ? ' points à regarder' : ' point à regarder') : 'Rien ne bloque sur les points testés'));
        z.appendChild(el('p', 'test-adresse', d.adresse));
        var ul = el('ul', 'test-points');
        d.points.forEach(function (p) {
          var li = el('li', 't-' + p.etat), s = el('span', 'test-signe', SIGNE[p.etat]);
          s.setAttribute('aria-label', ETAT[p.etat]);
          var t = el('div'); t.appendChild(el('strong', '', p.titre)); t.appendChild(el('span', '', p.texte));
          li.appendChild(s); li.appendChild(t); ul.appendChild(li);
        });
        z.appendChild(ul);
        z.appendChild(audit(d.adresse));
      })
      .catch(function () { z.textContent = ''; z.appendChild(el('p', 'test-erreur', 'Le test est indisponible pour le moment.')); z.appendChild(audit(site)); })
      .then(function () { bouton.disabled = false; });
  });
})();
