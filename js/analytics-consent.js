/* Google Analytics 4 nur mit Einwilligung (24.10.2026, Muster wie polished.media).
   Banner wird von diesem Skript erzeugt; Auswahl in localStorage. "Cookie-Einstellungen" (Links mit
   class="cookie-settings-link") öffnet den Banner erneut, damit der Widerruf so einfach ist wie die Einwilligung. */
(function () {
  var GA_ID = 'G-TQPP6RXX77';
  var KEY = 'codechaos_analytics_consent';
  var en = (document.documentElement.lang || '').toLowerCase().indexOf('en') === 0;
  var T = en ? {
    text: 'We use Google Analytics to understand how this site is used, but only with your consent. You can change your choice at any time via “Cookie settings”. Details in the ',
    policy: 'privacy policy (German)', no: 'Necessary only', yes: 'Accept'
  } : {
    text: 'Wir nutzen Google Analytics, um zu verstehen, wie diese Seite genutzt wird, aber nur mit deiner Einwilligung. Du kannst deine Wahl jederzeit über „Cookie-Einstellungen“ ändern. Details in der ',
    policy: 'Datenschutzerklärung', no: 'Nur notwendige', yes: 'Akzeptieren'
  };

  function loadGA() {
    if (window.gtag) return;
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GA_ID, { cookie_flags: 'SameSite=None;Secure', cookie_expires: 60 * 60 * 24 * 180 });
  }

  function disableGA() {
    window['ga-disable-' + GA_ID] = true;
    document.cookie.split(';').map(function (c) { return c.trim().split('=')[0]; })
      .filter(function (n) { return n.indexOf('_ga') === 0; })
      .forEach(function (n) {
        document.cookie = n + '=; Max-Age=0; path=/';
        document.cookie = n + '=; Max-Age=0; path=/; domain=.' + location.hostname.replace(/^www\./, '');
      });
  }

  var css = '#cc-consent{position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:720px;margin:0 auto;' +
    'background:#0b0806;color:#ece2ce;border:1px solid rgba(201,168,106,.35);border-radius:6px;padding:16px 18px;' +
    'font:13px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif;box-shadow:0 8px 30px rgba(0,0,0,.6);display:none}' +
    '#cc-consent.show{display:block}#cc-consent p{margin:0 0 8px}#cc-consent p+p{margin-bottom:12px}#cc-consent a{color:#c9a86a;text-decoration:underline}' +
    '#cc-consent .cc-row{display:flex;gap:10px;flex-wrap:wrap;justify-content:flex-end}' +
    '#cc-consent button{font:600 13px/1 system-ui,sans-serif;letter-spacing:.5px;padding:11px 18px;border-radius:4px;cursor:pointer;' +
    'border:1px solid #c9a86a;background:transparent;color:#ece2ce;min-width:150px}' +
    '#cc-consent button:focus-visible{outline:2px solid #c9a86a;outline-offset:2px}';

  function banner() {
    var b = document.getElementById('cc-consent');
    if (b) return b;
    var st = document.createElement('style');
    st.textContent = css;
    document.head.appendChild(st);
    b = document.createElement('div');
    b.id = 'cc-consent';
    b.setAttribute('role', 'dialog');
    b.setAttribute('aria-label', en ? 'Cookie settings' : 'Cookie-Einstellungen');
    /* Text in zwei Absätze (gleicher Wortlaut): kleinere Textblöcke, damit der Banner nicht das LCP-Element der Seite stellt (Grok #67) */
    var i = T.text.indexOf('. ') + 1;
    b.innerHTML = '<p>' + T.text.slice(0, i) + '</p><p>' + T.text.slice(i + 1) + '<a href="/datenschutz/">' + T.policy + '</a>.</p>' +
      '<div class="cc-row"><button type="button" id="cc-no">' + T.no + '</button>' +
      '<button type="button" id="cc-yes">' + T.yes + '</button></div>';
    document.body.appendChild(b);
    b.querySelector('#cc-yes').addEventListener('click', function () {
      try { localStorage.setItem(KEY, 'granted'); } catch (e) {}
      loadGA();
      b.classList.remove('show');
    });
    b.querySelector('#cc-no').addEventListener('click', function () {
      try { localStorage.setItem(KEY, 'denied'); } catch (e) {}
      disableGA();
      b.classList.remove('show');
    });
    return b;
  }

  window.ccCookieSettings = function (e) {
    if (e && e.preventDefault) e.preventDefault();
    banner().classList.add('show');
  };

  function start() {
    document.querySelectorAll('.cookie-settings-link').forEach(function (a) {
      a.addEventListener('click', window.ccCookieSettings);
    });
    var stored = null;
    try { stored = localStorage.getItem(KEY); } catch (e) {}
    if (stored === 'granted') loadGA();
    else if (stored !== 'denied') setTimeout(function () { banner().classList.add('show'); }, 1200);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();

  /* Conversion-Events (Grok #88, 18.11.2026, Muster polished.media site.js): nur wenn GA nach Einwilligung geladen ist.
     cta_click = Klick auf Gumroad-/Mail-Link oder [data-track]; form_submit = Absenden des Mastering-Formulars;
     generate_lead = Erfolgsmeldung (.form-ok) nach dem Formspree-Versand. */
  function track(name, params) {
    if (window.gtag && window['ga-disable-' + GA_ID] !== true) window.gtag('event', name, params || {});
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href],[data-track]');
    if (!a) return;
    var h = a.getAttribute('href') || '';
    var id = a.getAttribute('data-track') ||
      (h.indexOf('gumroad.com') > -1 ? 'gumroad:' + (h.split('/l/')[1] || '').split('?')[0] : h.indexOf('mailto:') === 0 ? 'mail' : '');
    if (id) track('cta_click', { cta_id: id, page: location.pathname });
  }, true);
  document.addEventListener('submit', function (e) {
    var f = e.target;
    if (f && f.action && f.action.indexOf('formspree.io') > -1 && f.checkValidity()) {
      var s = f.querySelector('select[name=service]');
      track('form_submit', { service: s ? s.value : '', page: location.pathname });
      if (window.MutationObserver) {
        var mo = new MutationObserver(function () {
          if (document.querySelector('.form-ok')) { track('generate_lead', { service: s ? s.value : '', page: location.pathname }); mo.disconnect(); }
        });
        mo.observe(document.body, { childList: true, subtree: true });
      }
    }
  }, true);
})();

// <pause-dez> Winterpause Dezember 2026 (C:/kunden-kreislauf/hw_ende.py), blendet sich ab 01.01.2027 selbst aus
(function () {
  if (new Date() >= new Date('2027-01-01T00:00:00+01:00')) return;
  var de = document.documentElement.lang !== 'en';
  function zeig() {
    // erst nach dem Laden messen: im <head> ist die Breite noch falsch (Test 11.11.: 348 px Abstand statt 47)
    var schmal = window.innerWidth < 700;
    var t = de ? (schmal ? 'Dezember Urlaub, Mastering ab Januar 2027. Unverbindliche Warteliste mit Frühbucherpreis, 10 Plätze:' : 'Im Dezember 2026 bin ich im Urlaub, nehme keine Aufträge an und erbringe keine Leistungen (auch keine Audits), bearbeitet wird ab Januar 2027. Bis 31.12. kannst du dich unverbindlich auf die Mastering-Warteliste setzen (10 Plätze) und bekommst im Januar den Frühbucherpreis: Single 63 €, EP 279 €, Album 499 € (regulär ab 01.01.2027: 79 €, 349 €, 629 €; Endpreise, als Kleinunternehmer nach § 19 UStG ohne Umsatzsteuer). Die Vormerkung ist kein Auftrag und kostet nichts, das verbindliche Angebot kommt ab 01.01.2027 per E-Mail. Vormerken:') : (schmal ? 'On holiday in December, mastering from January 2027. Waitlist with early-bird price, no obligation, 10 slots:' : "I'm on holiday in December 2026, not taking on projects and not providing any services (no audits either); work resumes in January 2027. Until 31 December you can join the mastering waitlist with no obligation (10 slots) and get the early-bird price in January: single €63, EP €279, album €499 (regular from 1 January 2027: €79, €349, €629; final prices, no VAT under the German small-business rule, § 19 UStG). Joining is not an order and costs nothing; the binding offer follows by email from 1 January 2027. Join:");
    var b = document.createElement('div');
    b.className = 'pause-dez';
    b.setAttribute('role', 'status');
    b.style.cssText = 'background:#b0161e;color:#ece4d6;font:600 13px/1.45 system-ui,sans-serif;padding:10px 16px;text-align:center;position:fixed;left:0;right:0;bottom:0;z-index:900;box-shadow:0 -4px 16px rgba(0,0,0,.35)';
    b.appendChild(document.createTextNode(t + ' '));
    var a = document.createElement('a');
    a.href = '/warteliste/';
    a.textContent = de ? 'Warteliste „Rabatt Januar“ →' : 'January discount waitlist →';
    a.style.cssText = 'color:#ece4d6;text-decoration:underline;font-weight:800';
    b.appendChild(a);
    document.body.appendChild(b);
    var abstand = function () { document.body.style.paddingBottom = (b.offsetHeight + 8) + 'px'; };
    abstand();
    window.addEventListener('resize', abstand);
    // Mastering-Seite: Satz über Preisen und Anfrageformular, Ankündigung statt Angebot (Tim 24.11.: „löse restrisiko auch“)
    document.querySelectorAll('#prices h2, #request form').forEach(function (el) {
      var h = document.createElement('p');
      h.className = 'pause-dez-hinweis';
      h.setAttribute('role', 'note');
      h.textContent = el.tagName === 'FORM' ? (de ? 'Im Dezember 2026 nur Vormerkung: Deine Nachricht setzt dich kostenlos und unverbindlich auf die Interessentenliste. Audits, Mastering, Annahme von Dateien und Angebote gibt es erst ab 01.01.2027, dann melde ich mich per E-Mail. Ein Vertrag kommt erst zustande, wenn du mein Angebot annimmst.' : "December 2026 is waitlist only: your message puts you on the interest list, free and without obligation. Audits, mastering, file transfers and offers start on 1 January 2027, when I'll get back to you by email. A contract only comes about once you accept my offer.") : (de ? 'Preise ab 01.01.2027. Im Dezember 2026 nehme ich keine Aufträge an und erbringe keine Leistungen, auch keine Audits. Die Preise gelten für Aufträge ab 01.01.2027.' : "Prices from 1 January 2027. In December 2026 I'm not taking on projects or providing any services, audits included. These prices apply to orders from 1 January 2027.");
      h.style.cssText = 'border-left:3px solid #b0161e;background:rgba(176,22,30,.14);padding:10px 14px;margin:0 0 18px;font:500 14px/1.5 system-ui,sans-serif;color:inherit;max-width:100%';
      el.parentNode.insertBefore(h, el.tagName === 'H2' ? el.nextSibling : el);
    });
    document.querySelectorAll('input[name="files"], input[name="track_link"]').forEach(function (f) {
      f.disabled = true; f.required = false;
      var w = f.closest('.field, .form-group, .form-row, .row, label') || f.parentElement;
      if (w && !w.querySelector('textarea, select, input[type="email"]')) w.style.display = 'none'; else f.style.display = 'none';  // [hidden] verliert gegen .form-group{display}
    });
    // kein Kaufknopf im Dezember (Kriterium 5, § 14 GewO): Gumroad ist laut Roadmap vom 30.11. bis 01.01. unveröffentlicht,
    // die Links würden sonst ins Leere führen. Partner-Anmeldung (/affiliates) bleibt.
    document.querySelectorAll('a[data-dez-href], a[href*="shop.codechaos-official.de/l/"], a[href*="gumroad.com/l/"]').forEach(function (k) {
      if (k.hasAttribute('href')) { k.setAttribute('data-dez-href', k.getAttribute('href')); k.removeAttribute('href'); }
      k.setAttribute('aria-disabled', 'true');
      k.title = de ? 'Im Dezember 2026 kein Verkauf. Wieder erhältlich ab 01.01.2027.' : 'No sales in December 2026. Available again from 1 January 2027.';
      k.appendChild(document.createTextNode(de ? ' · ab 01.01.2027' : ' · from 1 Jan 2027'));
      k.style.opacity = '.6'; k.style.cursor = 'not-allowed'; k.style.pointerEvents = 'none';
    });
  }
  if (document.readyState === 'complete') zeig(); else window.addEventListener('load', zeig);
})();
// </pause-dez>
