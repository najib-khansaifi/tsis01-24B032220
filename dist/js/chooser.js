/* Root page: if the visitor already chose a language, go straight to it. Otherwise show the language cards. */
(function () {
  'use strict';
  try {
    if (location.search.indexOf('choose') !== -1) { return; }
    var saved = localStorage.getItem('lang');
    if (/^(en|kk|ru|ps)$/.test(saved)) { location.replace(saved + '/index.html'); }
  } catch (e) { /* storage blocked: show the chooser */ }
})();
