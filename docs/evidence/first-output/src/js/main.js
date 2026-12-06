/* Portfolio behaviour: remembered language, mobile menu, reveal-on-scroll, contact form.
   No libraries. Every string shown to the visitor comes from the translated HTML, not from this file. */
(function () {
  'use strict';

  var root = document.documentElement;
  root.classList.add('js');

  // 1. Remember the visitor's language (in their own browser only).
  try {
    var lang = root.getAttribute('lang');
    if (/^(en|kk|ru|ps)$/.test(lang)) { localStorage.setItem('lang', lang); }
  } catch (e) { /* storage blocked: the site still works */ }

  // 2. Mobile menu.
  var menuBtn = document.querySelector('.menu-btn');
  var nav = document.getElementById('site-nav');
  if (menuBtn && nav) {
    menuBtn.hidden = false;
    var setMenu = function (open) {
      menuBtn.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('open', open);
    };
    menuBtn.addEventListener('click', function () {
      setMenu(menuBtn.getAttribute('aria-expanded') !== 'true');
    });
    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && menuBtn.getAttribute('aria-expanded') === 'true') {
        setMenu(false);
        menuBtn.focus();
      }
    });
  }

  // 3. Reveal-on-scroll (content stays visible if this is unsupported).
  var items = document.querySelectorAll('.card, .checklist li, .timeline li, .plan');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.08 });
    items.forEach(function (el) { el.classList.add('reveal'); io.observe(el); });
  }

  // 4. Contact page: assemble the email address in the browser (keeps it out of simple scrapers).
  var slot = document.getElementById('email-slot');
  var address = '';
  if (slot) {
    address = slot.getAttribute('data-user') + '@' + slot.getAttribute('data-domain');
    var link = document.createElement('a');
    link.href = 'mailto:' + address;
    link.textContent = address;
    slot.textContent = '';
    slot.appendChild(link);
  }

  // 5. Contact form: validate, then open the visitor's own email app (nothing is sent to or stored on this site).
  var form = document.getElementById('contact-form');
  if (form) {
    form.hidden = false;
    var fields = {
      name: { el: document.getElementById('f-name'), err: document.getElementById('e-name'),
              ok: function (v) { return v.length >= 2 && v.length <= 80; } },
      email: { el: document.getElementById('f-email'), err: document.getElementById('e-email'),
               ok: function (v) { return v.length <= 120 && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); } },
      message: { el: document.getElementById('f-msg'), err: document.getElementById('e-msg'),
                 ok: function (v) { return v.length >= 10 && v.length <= 1000; } }
    };
    var okBox = document.getElementById('form-ok');

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      okBox.hidden = true;
      var firstBad = null;
      Object.keys(fields).forEach(function (k) {
        var f = fields[k];
        var good = f.ok(f.el.value.trim());
        f.err.hidden = good;
        f.el.setAttribute('aria-invalid', good ? 'false' : 'true');
        if (!good && !firstBad) { firstBad = f.el; }
      });
      if (firstBad) { firstBad.focus(); return; }

      var subject = form.getAttribute('data-subject') || '';
      var name = fields.name.el.value.trim();
      var from = fields.email.el.value.trim();
      var body = fields.message.el.value.trim() + '\n\n— ' + name + ' (' + from + ')';
      var url = 'mailto:' + address + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
      okBox.hidden = false;
      // Tests listen for this event; browsers then open the default email app.
      document.dispatchEvent(new CustomEvent('mailto-prepared', { detail: url }));
      window.location.href = url;
    });
  }
})();
