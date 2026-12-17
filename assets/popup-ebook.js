/* Pop-up « E-book gratuit SEO & GEO » : s'ouvre après 8 s, une seule fois par visiteur (localStorage, aucun cookie).
   Ordinateur : fenêtre centrée sur fond flouté. Mobile : panneau en bas d'écran, sans voile, pour ne pas masquer la page. */
(function () {
  var CLE = 'rp_popup_ebook_vu';
  var s = document.currentScript;
  var LIEN = s && s.getAttribute('data-lien') || 'https://payhip.com/b/M3Vr2';
  var IMG = s && s.getAttribute('data-image') || '/images/ebook-seo-geo.webp';
  try { if (localStorage.getItem(CLE)) return; } catch (e) { return; }

  var css = document.createElement('style');
  css.textContent =
    '.eb-voile{position:fixed;inset:0;z-index:1000;background:rgba(46,26,61,.28);-webkit-backdrop-filter:blur(10px) saturate(1.2);backdrop-filter:blur(10px) saturate(1.2);opacity:0;transition:opacity .5s ease}' +
    '.eb-voile.on{opacity:1}' +
    '.eb{position:fixed;z-index:1001;left:50%;top:50%;width:min(640px,calc(100vw - 40px));box-sizing:border-box;display:grid;grid-template-columns:200px 1fr;gap:34px;align-items:center;padding:36px 38px 34px;border-radius:22px;' +
      'background:linear-gradient(150deg,rgba(255,255,255,.94),rgba(248,242,252,.9));border:1px solid rgba(255,255,255,.7);box-shadow:0 30px 80px -20px rgba(46,26,61,.45),0 0 0 1px rgba(107,63,135,.08);color:#2e1a3d;' +
      'opacity:0;transform:translate(-50%,-46%) scale(.97);transition:opacity .55s cubic-bezier(.2,.8,.2,1),transform .55s cubic-bezier(.2,.8,.2,1)}' +
    '.eb.on{opacity:1;transform:translate(-50%,-50%) scale(1)}' +
    '.eb[hidden],.eb-voile[hidden]{display:none}' +
    '.eb-couv{perspective:900px}' +
    '.eb-couv img{display:block;width:100%;height:auto;border-radius:4px 10px 10px 4px;transform:rotateY(-16deg) rotateX(3deg);transform-origin:left center;box-shadow:-2px 0 0 #4b2a61 inset,18px 22px 40px -12px rgba(46,26,61,.55),4px 4px 10px rgba(46,26,61,.18);transition:transform .6s cubic-bezier(.2,.8,.2,1)}' +
    '.eb:hover .eb-couv img{transform:rotateY(-8deg) rotateX(1deg)}' +
    '.eb-label{display:inline-block;font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#6b3f87;background:#f1e8f6;border-radius:999px;padding:4px 10px;margin:0 0 14px}' +
    '.eb-titre{font-size:24px;font-weight:700;line-height:1.22;margin:0 0 10px;letter-spacing:-.01em}' +
    '.eb-texte{font-size:15px;line-height:1.55;color:#4a3a57;margin:0 0 22px}' +
    '.eb-btn{display:inline-flex;align-items:center;gap:8px;background:linear-gradient(180deg,#7a4a94,#5c3376);color:#fff;border-radius:10px;padding:12px 20px;font-weight:600;text-decoration:none;box-shadow:0 10px 22px -8px rgba(46,26,61,.55);transition:transform .2s ease,filter .2s ease}' +
    '.eb-btn:hover{transform:translateY(-2px);filter:brightness(1.07);text-decoration:none;color:#fff}' +
    '.eb-note{font-size:12.5px;color:#6a5c76;margin:12px 0 0}' +
    '.eb-x{position:absolute;top:12px;right:12px;width:34px;height:34px;padding:0;border:0;border-radius:50%;background:rgba(107,63,135,.07);color:#4a3a57;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:background .2s}' +
    '.eb-x:hover{background:rgba(107,63,135,.15)}' +
    '@media (max-width:760px){.eb-voile{display:none}' +
      '.eb{left:10px;right:10px;top:auto;bottom:10px;width:auto;grid-template-columns:78px 1fr;gap:16px;padding:16px 44px 16px 16px;border-radius:16px;transform:translateY(30px)}' +
      '.eb.on{transform:none}.eb-label,.eb-texte,.eb-note{display:none}.eb-titre{font-size:16px;margin:0 0 10px}.eb-btn{padding:9px 12px;font-size:13.5px;white-space:nowrap}.eb{background:rgba(255,255,255,.97);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}.eb-couv img{transform:rotateY(-12deg)}.eb-x{top:8px;right:8px;width:30px;height:30px}}' +
    '@media (prefers-reduced-motion:reduce){.eb,.eb-voile,.eb-couv img,.eb-btn{transition:none}}';
  document.head.appendChild(css);

  var fleche = '<svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  var croix = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';

  var voile = document.createElement('div');
  voile.className = 'eb-voile';
  voile.hidden = true;
  var box = document.createElement('div');
  box.className = 'eb';
  box.hidden = true;
  box.setAttribute('role', 'dialog');
  box.setAttribute('aria-modal', 'false');
  box.setAttribute('aria-labelledby', 'eb-titre');
  box.innerHTML =
    '<button type="button" class="eb-x" aria-label="Fermer">' + croix + '</button>' +
    '<div class="eb-couv"><img src="' + IMG + '" alt="Couverture de l’e-book SEO et GEO" width="400" height="600"></div>' +
    '<div><p class="eb-label">E-book gratuit</p>' +
    '<p class="eb-titre" id="eb-titre">SEO &amp; GEO, l’essentiel pour ceux qui n’ont pas le temps</p>' +
    '<p class="eb-texte">Google, les IA et votre site : ce qui compte vraiment, en quelques pages claires.</p>' +
    '<a class="eb-btn" href="' + LIEN + '">Recevoir l’e-book gratuit' + fleche + '</a>' +
    '<p class="eb-note">Gratuit, envoyé par e-mail via Payhip.</p></div>';

  var ouverte = false;
  function fermer() {
    if (!ouverte) return;
    ouverte = false;
    box.classList.remove('on');
    voile.classList.remove('on');
    setTimeout(function () { box.hidden = true; voile.hidden = true; }, 550);
  }
  function afficher() {
    try { localStorage.setItem(CLE, String(Date.now())); } catch (e) {}
    document.body.appendChild(voile);
    document.body.appendChild(box);
    voile.hidden = false;
    box.hidden = false;
    void box.offsetWidth;
    voile.classList.add('on');
    box.classList.add('on');
    ouverte = true;
  }
  box.querySelector('.eb-x').addEventListener('click', fermer);
  box.querySelector('.eb-btn').addEventListener('click', function () { setTimeout(fermer, 300); });
  voile.addEventListener('click', fermer);
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') fermer(); });
  setTimeout(afficher, 8000);
})();
