/* Pop-up « Audit SEO gratuit » : apparaît après 8 s ou 30 % de défilement, se ferme (mémorisé 30 jours dans localStorage, aucun cookie, aucun service externe). */
(function () {
  var CLE = 'rp_popup_audit_ferme';
  var DUREE = 30 * 24 * 3600 * 1000;
  var LIEN = document.currentScript && document.currentScript.getAttribute('data-lien') || '/contact/?audit=gratuit';
  try {
    var t = parseInt(localStorage.getItem(CLE), 10);
    if (t && Date.now() - t < DUREE) return;
  } catch (e) {}

  var css = document.createElement('style');
  css.textContent =
    '.popup-audit{position:fixed;right:16px;bottom:16px;z-index:90;width:300px;box-sizing:border-box;background:#fff;border:1px solid #dcc9e6;border-top:4px solid #6b3f87;border-radius:12px;padding:14px;box-shadow:0 6px 22px rgba(46,26,61,.2);font-size:14px;line-height:1.45;color:#2e1a3d;opacity:0;transform:translateY(24px);transition:opacity .45s ease,transform .45s ease}' +
    '.popup-audit.on{opacity:1;transform:none}' +
    '.popup-audit[hidden]{display:none}' +
    '.popup-audit-x{position:absolute;top:8px;right:6px;width:28px;height:28px;padding:0;border:0;background:transparent;color:#64748b;border-radius:6px;cursor:pointer;display:flex;align-items:center;justify-content:center}' +
    '.popup-audit-x:hover{background:#f6f0f9}' +
    '.popup-audit-tete{display:flex;align-items:center;gap:8px;margin:0 24px 8px 0}' +
    '.popup-audit-ico{flex:none;width:30px;height:30px;border-radius:8px;background:#6b3f87;color:#fff;display:flex;align-items:center;justify-content:center}' +
    '.popup-audit-label{font-size:12px;font-weight:600;color:#6b3f87}' +
    '.popup-audit-titre{font-size:17px;font-weight:700;line-height:1.3;margin:0 0 6px}' +
    '.popup-audit-texte{margin:0 0 12px;font-size:13px;color:#4a3a57}' +
    '.popup-audit-btn{display:flex;align-items:center;justify-content:center;gap:6px;background:linear-gradient(180deg,#7a4a94,#5c3376);box-shadow:0 6px 14px -4px rgba(46,26,61,.45);color:#fff;border-radius:8px;padding:9px 10px;font-weight:600;text-decoration:none}' +
    '.popup-audit-btn:hover{filter:brightness(1.08);text-decoration:none}' +
    '.popup-audit-non{display:block;width:100%;margin-top:8px;padding:2px;border:0;background:transparent;font:inherit;font-size:12px;color:#64748b;cursor:pointer;text-align:center}' +
    '.popup-audit-non:hover{text-decoration:underline;background:transparent}' +
    '@media (max-width:760px){.popup-audit{left:10px;right:10px;width:auto;bottom:10px;padding:10px 12px}' +
    '.popup-audit-label,.popup-audit-texte,.popup-audit-non{display:none}.popup-audit-tete{margin:0}.popup-audit-ico{display:none}' +
    '.popup-audit-titre{font-size:15px;margin:0 28px 8px 0}.popup-audit-btn{padding:8px 10px;font-size:14px}}' +
    '@media (prefers-reduced-motion:reduce){.popup-audit{transition:none;transform:none}}';
  document.head.appendChild(css);

  var loupe = '<svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>';
  var fleche = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  var croix = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';

  var box = document.createElement('aside');
  box.className = 'popup-audit';
  box.hidden = true;
  box.setAttribute('aria-label', 'Audit SEO gratuit');
  box.innerHTML =
    '<button type="button" class="popup-audit-x" aria-label="Fermer">' + croix + '</button>' +
    '<div class="popup-audit-tete"><div class="popup-audit-ico">' + loupe + '</div><div class="popup-audit-label">Agence R-P Visibility</div></div>' +
    '<p class="popup-audit-titre">Un audit SEO. Gratuit. Vraiment.</p>' +
    '<p class="popup-audit-texte">Positions, technique, concurrents, IA. Pas de jargon, pas de piège, pas d’engagement.</p>' +
    '<a class="popup-audit-btn" href="' + LIEN + '">Je veux mon audit gratuit' + fleche + '</a>' +
    '<button type="button" class="popup-audit-non">Non merci</button>';

  function memoriser() { try { localStorage.setItem(CLE, String(Date.now())); } catch (e) {} }
  function fermer() {
    memoriser();
    box.classList.remove('on');
    setTimeout(function () { box.hidden = true; }, 450);
  }
  var affichee = false;
  function afficher() {
    if (affichee) return;
    affichee = true;
    window.removeEventListener('scroll', surScroll);
    document.body.appendChild(box);
    box.hidden = false;
    void box.offsetWidth;
    box.classList.add('on');
  }
  function surScroll() {
    var h = document.documentElement.scrollHeight - window.innerHeight;
    if (h > 0 && window.scrollY / h > 0.3) afficher();
  }
  box.querySelector('.popup-audit-x').addEventListener('click', fermer);
  box.querySelector('.popup-audit-non').addEventListener('click', fermer);
  box.querySelector('.popup-audit-btn').addEventListener('click', memoriser);
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && affichee && !box.hidden) fermer(); });
  setTimeout(afficher, 8000);
  window.addEventListener('scroll', surScroll, { passive: true });
})();
