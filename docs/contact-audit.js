/* Page Contact : si l'adresse contient ?audit=gratuit, le formulaire est prérempli pour une demande d'audit SEO gratuit. */
(function () {
  if (!/[?&]audit=gratuit/.test(location.search)) return;
  var f = document.querySelector('form.form');
  if (!f) return;
  var m = f.querySelector('textarea[name="message"]');
  if (m && !m.value) m.value = 'Je souhaite un audit SEO gratuit.\nAdresse de mon site : ';
  var s = f.querySelector('input[name="_subject"]');
  if (s) s.value = 'Demande d’audit SEO gratuit via le site Agence R-P Visibility';
  var b = document.getElementById('audit-gratuit');
  if (b) b.classList.add('mis-en-avant');
  if (m) { m.focus(); m.setSelectionRange(m.value.length, m.value.length); }
})();
