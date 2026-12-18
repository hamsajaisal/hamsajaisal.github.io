// Hamsa Jaisal – language button and small helpers, shared by every page.
// The page holds both languages; CSS shows one. The choice is remembered on this device.
(function () {
  var html = document.documentElement;
  var status = document.getElementById('lang-status');

  function apply(lang) {
    html.setAttribute('data-lang', lang);
    html.lang = lang;
    var t = html.getAttribute('data-title-' + lang);
    if (t) document.title = t;
    // attributes that carry words (aria-label, title)
    document.querySelectorAll('[data-aria-en]').forEach(function (el) {
      el.setAttribute('aria-label', el.getAttribute('data-aria-' + lang));
    });
    document.querySelectorAll('[data-title-en]').forEach(function (el) {
      if (el !== html) el.setAttribute('title', el.getAttribute('data-title-' + lang));
    });
    document.querySelectorAll('[data-alt-en]').forEach(function (el) {
      el.setAttribute('alt', el.getAttribute('data-alt-' + lang));
    });
    try { localStorage.setItem('lang', lang); } catch (e) {}
  }

  apply(html.getAttribute('data-lang') === 'ml' ? 'ml' : 'en');

  var btn = document.getElementById('lang-btn');
  if (btn) {
    btn.addEventListener('click', function () {
      var next = html.getAttribute('data-lang') === 'ml' ? 'en' : 'ml';
      apply(next);
      if (status) status.textContent = next === 'ml' ? 'ഇപ്പോൾ മലയാളത്തിൽ.' : 'Now in English.';
    });
  }

  // Copy the UPI ID (home page only); the result is read by screen readers
  var copy = document.getElementById('copy-upi');
  if (copy) {
    copy.addEventListener('click', function () {
      var id = document.getElementById('upi-id').textContent.trim();
      var ml = html.getAttribute('data-lang') === 'ml';
      var out = document.getElementById('copy-status');
      function done(ok) {
        out.textContent = ok ? (ml ? 'UPI ID കോപ്പി ചെയ്തു.' : 'UPI ID copied.')
                             : (ml ? 'കോപ്പി ചെയ്യാനായില്ല. UPI ID: ' : 'Could not copy. The UPI ID is ') + (ok ? '' : id);
      }
      function fallback() {
        var box = document.createElement('textarea');
        box.value = id; box.setAttribute('readonly', ''); box.style.cssText = 'position:fixed;left:-9999px;top:0;';
        document.body.appendChild(box); box.select();
        var ok = false;
        try { ok = document.execCommand('copy'); } catch (e) {}
        box.remove(); copy.focus(); done(ok);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(id).then(function () { done(true); }, fallback);
      } else { fallback(); }
    });
  }
  // The UPI app link only works on phones
  var pay = document.getElementById('pay-upi');
  if (pay && !matchMedia('(pointer: coarse)').matches) pay.hidden = true;
})();
