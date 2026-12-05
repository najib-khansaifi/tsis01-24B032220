/* Portfolio behaviour: remembered language, mobile menu, contact form.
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

  // 3. Contact page: assemble the email address in the browser (keeps it out of simple scrapers).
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

  // 4. Contact form: validate, then open the visitor's own email app (nothing is sent to or stored on this site).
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
    var longBox = document.getElementById('e-long');
    var status = document.getElementById('form-status');
    var MAX_URL = 2000; // many email apps cut or refuse longer mailto: links
    var timer = null;

    // Always-present live region: text written here is announced by screen readers.
    var announce = function (text) {
      window.clearTimeout(timer);
      status.textContent = '';
      if (text) { timer = window.setTimeout(function () { status.textContent = text; }, 60); }
    };

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      okBox.hidden = true;
      longBox.hidden = true;
      announce('');
      var firstBad = null;
      var messages = [];
      Object.keys(fields).forEach(function (k) {
        var f = fields[k];
        var good = f.ok(f.el.value.trim());
        f.err.hidden = good;
        f.el.setAttribute('aria-invalid', good ? 'false' : 'true');
        if (!good) {
          messages.push(f.err.textContent.trim());
          if (!firstBad) { firstBad = f.el; }
        }
      });
      if (firstBad) { announce(messages.join(' ')); firstBad.focus(); return; }

      var subject = form.getAttribute('data-subject') || '';
      var name = fields.name.el.value.trim();
      var from = fields.email.el.value.trim();
      var body = fields.message.el.value.trim() + '\n\n— ' + name + ' (' + from + ')';
      var url = 'mailto:' + address + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);

      // Cyrillic and Arabic-script letters become 6 characters each when encoded, so check the real length.
      if (url.length > MAX_URL) {
        longBox.hidden = false;
        fields.message.el.setAttribute('aria-invalid', 'true');
        announce(longBox.textContent.trim());
        fields.message.el.focus();
        return;
      }

      okBox.hidden = false;
      announce(okBox.textContent.trim());
      // Tests listen for this event; browsers then open the default email app.
      document.dispatchEvent(new CustomEvent('mailto-prepared', { detail: url }));
      window.location.href = url;
    });
  }
})();
