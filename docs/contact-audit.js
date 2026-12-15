/* Page Contact : si l'adresse contient ?audit=gratuit, le formulaire est prérempli pour une demande d'audit SEO gratuit. */
(function () {
  if (!/[?&]audit=gratuit/.test(location.search)) return;
  var f = document.querySelector('form.form');
  if (!f) return;
  var m = f.querySelector('textarea[name="message"]');
  if (m && !m.value) m.value = 'Je souhaite un audit SEO gratuit.';
  /* Demande d'audit : seuls l'e-mail et l'adresse du site restent à remplir. */
  ['nom', 'entreprise', 'telephone', 'message'].forEach(function (n) {
    var c = f.querySelector('[name="' + n + '"]');
    if (!c) return;
    c.required = false;
    var l = c.closest('label');
    if (l) l.hidden = true;
  });
  var s = f.querySelector('input[name="_subject"]');
  if (s) s.value = 'Demande d’audit SEO gratuit via le site Agence R-P Visibility';
  var b = document.getElementById('audit-gratuit');
  if (b) b.classList.add('mis-en-avant');
  var u = f.querySelector('input[name="site"]');
  if (u) {
    var q = new URLSearchParams(location.search).get('site');
    if (q && !u.value) u.value = q.slice(0, 300);
    u.required = true;
    if (u.previousSibling && u.previousSibling.nodeType === 3) u.previousSibling.nodeValue = 'Adresse de votre site';
    u.focus();
  }
})();
