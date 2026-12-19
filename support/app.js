(function () {
  "use strict";

  var CFG = window.SUPPORT_CONFIG || {};
  var API = (CFG.apiBase || "").replace(/\/+$/, "");
  var PROJECTS = CFG.projects || [{ key: "general", ml: "പൊതുവായത്", en: "General" }];
  var STORE_KEY = "support.tickets.v1";
  var LANG_KEY = "support.lang";
  var SITE_LANG_KEY = "lang"; // the language chosen on the main site
  var POLL_MS = 20000;

  var T = {
    ml: {
      skip: "പ്രധാന ഭാഗത്തേക്ക് പോകുക",
      menu: "പ്രധാന മെനു",
      formTitle: "സംശയം ചോദിക്കൂ, പ്രശ്നം അറിയിക്കൂ",
      formIntro: "ആപ്പുകളെക്കുറിച്ചുള്ള സംശയങ്ങൾ, കണ്ടെത്തിയ പ്രശ്നങ്ങൾ, പുതിയ ആശയങ്ങൾ എന്നിവ ഇവിടെ എഴുതാം. മറുപടി ഈ പേജിൽ തന്നെ ലഭിക്കും.",
      project: "ഏത് ആപ്പിനെക്കുറിച്ചാണ്?",
      kind: "എന്താണ് അറിയിക്കേണ്ടത്?",
      kindDoubt: "സംശയം / ചോദ്യം",
      kindBug: "എന്തോ ശരിയായി പ്രവർത്തിക്കുന്നില്ല",
      kindIdea: "പുതിയ ആശയം / നിർദ്ദേശം",
      kindOther: "മറ്റുള്ളവ",
      name: "നിങ്ങളുടെ പേര്",
      phone: "ഫോൺ നമ്പർ",
      required: "(നിർബന്ധം)",
      optional: "(നിർബന്ധമില്ല)",
      phoneHint: "നേരിട്ട് വിളിച്ച് സഹായിക്കേണ്ടി വന്നാൽ മാത്രം ഉപയോഗിക്കും.",
      message: "നിങ്ങളുടെ സംശയം / പ്രശ്നം",
      messageHint: "പ്രശ്നമാണെങ്കിൽ, എന്ത് ചെയ്തപ്പോഴാണ് സംഭവിച്ചതെന്നും ഏത് ഫോൺ / കമ്പ്യൂട്ടർ ആണെന്നും എഴുതിയാൽ വേഗം പരിഹരിക്കാം.",
      send: "അയക്കുക",
      sending: "അയക്കുന്നു…",
      myTickets: "നിങ്ങൾ മുമ്പ് ചോദിച്ചവ",
      savedNotice: "ലഭിച്ചു! മറുപടി ഈ പേജിൽ വരും. ഈ ബ്രൗസറിൽ ഈ പേജ് ഓർത്തുവെക്കും. മറ്റൊരു ഫോണിൽ നിന്ന് നോക്കാൻ താഴെയുള്ള ലിങ്ക് സൂക്ഷിക്കുക.",
      copyLink: "ലിങ്ക് കോപ്പി ചെയ്യുക",
      copied: "ലിങ്ക് കോപ്പി ചെയ്തു.",
      conversation: "സംഭാഷണം",
      waiting: "മറുപടി വന്നിട്ടില്ല. വന്നാൽ ഇവിടെ കാണിക്കും, പേജ് തുറന്നിരിക്കുമ്പോൾ തനിയെ പുതുക്കും.",
      refresh: "ഇപ്പോൾ പുതുക്കുക",
      replyLabel: "കൂടുതൽ എഴുതാൻ / മറുപടി നൽകാൻ",
      newQuestion: "പുതിയ ചോദ്യം ചോദിക്കുക",
      errName: "പേര് എഴുതുക.",
      errMessage: "സംശയം / പ്രശ്നം കുറച്ചുകൂടി വിശദമായി എഴുതുക.",
      errSummary: "ഫോമിൽ തിരുത്തേണ്ടവയുണ്ട്.",
      errNetwork: "അയക്കാൻ കഴിഞ്ഞില്ല. ഇന്റർനെറ്റ് കണക്ഷൻ നോക്കി വീണ്ടും ശ്രമിക്കുക.",
      errTooMany: "കുറച്ച് സമയത്തിനുള്ളിൽ ഒരുപാട് മെസ്സേജുകൾ അയച്ചു. അൽപ്പം കഴിഞ്ഞ് ശ്രമിക്കുക.",
      errNotFound: "ഈ ലിങ്ക് തെറ്റാണ് അല്ലെങ്കിൽ ഈ ചോദ്യം കണ്ടെത്താനായില്ല.",
      ticket: "ചോദ്യം നമ്പർ",
      you: "നിങ്ങൾ",
      team: "മറുപടി",
      statusOpen: "തുറന്നിരിക്കുന്നു",
      statusClosed: "പൂർത്തിയായി",
      status: "നില",
      newReply: "പുതിയ മറുപടി ലഭിച്ചു.",
      newReplies: "പുതിയ മറുപടികൾ ലഭിച്ചു: ",
      sent: "അയച്ചു.",
      kinds: { doubt: "സംശയം", bug: "പ്രശ്നം", idea: "ആശയം", other: "മറ്റുള്ളവ" },
      otherLang: "English",
      otherLangCode: "en"
    },
    en: {
      skip: "Skip to main content",
      menu: "Main",
      formTitle: "Ask a question or report a problem",
      formIntro: "Write your doubts, problems you found, or new ideas about the apps here. The reply will appear on this page.",
      project: "Which app is this about?",
      kind: "What would you like to tell us?",
      kindDoubt: "A doubt / question",
      kindBug: "Something is not working",
      kindIdea: "A new idea / suggestion",
      kindOther: "Something else",
      name: "Your name",
      phone: "Phone number",
      required: "(required)",
      optional: "(optional)",
      phoneHint: "Used only if we need to call you to help.",
      message: "Your question / problem",
      messageHint: "For a problem, tell us what you were doing when it happened and which phone or computer you use. That helps us fix it faster.",
      send: "Send",
      sending: "Sending…",
      myTickets: "Your earlier questions",
      savedNotice: "Received! The reply will appear on this page. This browser will remember it. To check from another device, keep the link below.",
      copyLink: "Copy link",
      copied: "Link copied.",
      conversation: "Conversation",
      waiting: "No reply yet. It will appear here. While this page is open it refreshes by itself.",
      refresh: "Refresh now",
      replyLabel: "Add more details / reply",
      newQuestion: "Ask a new question",
      errName: "Please write your name.",
      errMessage: "Please describe your question or problem in a little more detail.",
      errSummary: "Some fields need fixing.",
      errNetwork: "Could not send. Check your internet connection and try again.",
      errTooMany: "Too many messages in a short time. Please try again a little later.",
      errNotFound: "This link is wrong or the question could not be found.",
      ticket: "Question no.",
      you: "You",
      team: "Reply",
      statusOpen: "Open",
      statusClosed: "Resolved",
      status: "Status",
      newReply: "New reply received.",
      newReplies: "New replies received: ",
      sent: "Sent.",
      kinds: { doubt: "Doubt", bug: "Problem", idea: "Idea", other: "Other" },
      otherLang: "മലയാളം",
      otherLangCode: "ml"
    }
  };

  var lang = localStorage.getItem(SITE_LANG_KEY) || localStorage.getItem(LANG_KEY) || "ml";
  if (!T[lang]) lang = "ml";
  function t(k) { return T[lang][k]; }

  function $(id) { return document.getElementById(id); }
  function norm(s) { return String(s || "").toLowerCase().replace(/[^a-z0-9]/g, ""); }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function announce(msg) {
    var live = $("live");
    live.textContent = "";
    setTimeout(function () { live.textContent = msg; }, 50);
  }
  function fmtTime(sec) {
    try {
      return new Date(sec * 1000).toLocaleString(lang === "ml" ? "ml-IN" : "en-IN", { dateStyle: "medium", timeStyle: "short" });
    } catch (e) { return new Date(sec * 1000).toLocaleString(); }
  }
  function projectName(key) {
    for (var i = 0; i < PROJECTS.length; i++) {
      if (PROJECTS[i].key === key) return PROJECTS[i][lang] || PROJECTS[i].en || key;
    }
    return key;
  }

  // ---------- Language ----------
  function applyLang() {
    document.documentElement.lang = lang;
    document.querySelectorAll("[data-i18n]").forEach(function (n) {
      var v = T[lang][n.getAttribute("data-i18n")];
      if (typeof v === "string") n.textContent = v;
    });
    $("site-nav").setAttribute("aria-label", t("menu"));
    var btn = $("lang-toggle");
    btn.textContent = t("otherLang");
    btn.setAttribute("lang", t("otherLangCode"));
    document.title = lang === "ml" ? "സംശയങ്ങളും പരാതികളും" : "Help & Feedback";
    fillProjects();
    renderMyTickets();
    if (current) renderTicket(current.data, false);
  }

  // ---------- Project dropdown & auto-select ----------
  var chosenProject = null;

  function detectProject() {
    var params = new URLSearchParams(location.search);
    var wanted = params.get("project") || params.get("p");
    if (!wanted && document.referrer) {
      try {
        var ref = new URL(document.referrer);
        if (ref.hostname === location.hostname || ref.hostname.endsWith(".github.io")) {
          wanted = ref.pathname.split("/").filter(Boolean)[0] || "";
        }
      } catch (e) { /* ignore */ }
    }
    if (!wanted) return "general";
    var w = norm(wanted);
    for (var i = 0; i < PROJECTS.length; i++) {
      var p = PROJECTS[i];
      var names = [p.key].concat(p.aliases || []);
      for (var j = 0; j < names.length; j++) if (norm(names[j]) === w) return p.key;
    }
    return "general";
  }

  function fillProjects() {
    var sel = $("project");
    var keep = sel.value || chosenProject;
    sel.textContent = "";
    PROJECTS.forEach(function (p) {
      var o = el("option", null, p[lang] || p.en || p.key);
      o.value = p.key;
      sel.appendChild(o);
    });
    sel.value = keep || "general";
  }

  function sourcePage() {
    var params = new URLSearchParams(location.search);
    return (params.get("from") || document.referrer || "").slice(0, 300);
  }

  // ---------- Saved tickets (this browser) ----------
  function loadSaved() {
    try { return JSON.parse(localStorage.getItem(STORE_KEY)) || []; } catch (e) { return []; }
  }
  function saveTicket(entry) {
    var list = loadSaved().filter(function (x) { return x.id !== entry.id; });
    list.unshift(entry);
    localStorage.setItem(STORE_KEY, JSON.stringify(list.slice(0, 30)));
  }
  function renderMyTickets() {
    var list = loadSaved();
    var box = $("my-tickets"), ul = $("my-list");
    ul.textContent = "";
    box.hidden = list.length === 0;
    list.forEach(function (x) {
      var li = el("li");
      var a = el("a", null, t("ticket") + " " + x.id + " — " + projectName(x.project) + " (" + fmtTime(x.created) + ")");
      a.href = "#t=" + x.id + "-" + x.token;
      li.appendChild(a);
      ul.appendChild(li);
    });
  }

  // ---------- API ----------
  function api(path, opts) {
    opts = opts || {};
    var headers = { "Content-Type": "application/json" };
    if (opts.token) headers["X-Ticket-Token"] = opts.token;
    return fetch(API + path, {
      method: opts.method || "GET",
      headers: headers,
      body: opts.body ? JSON.stringify(opts.body) : undefined
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (!r.ok) { var e = new Error(j.error || ("HTTP " + r.status)); e.status = r.status; throw e; }
        return j;
      });
    });
  }
  function errText(e) {
    if (e && e.status === 429) return t("errTooMany");
    if (e && (e.status === 404 || e.status === 403)) return t("errNotFound");
    return t("errNetwork");
  }

  // ---------- New ticket form ----------
  function setFieldError(input, errEl, msg) {
    if (msg) {
      input.setAttribute("aria-invalid", "true");
      errEl.textContent = msg;
      errEl.hidden = false;
    } else {
      input.removeAttribute("aria-invalid");
      errEl.textContent = "";
      errEl.hidden = true;
    }
  }

  function onSubmit(ev) {
    ev.preventDefault();
    var name = $("name"), msg = $("message"), box = $("form-error");
    var bad = [];
    setFieldError(name, $("name-err"), name.value.trim() ? null : t("errName"));
    if (!name.value.trim()) bad.push(name);
    setFieldError(msg, $("message-err"), msg.value.trim().length >= 5 ? null : t("errMessage"));
    if (msg.value.trim().length < 5) bad.push(msg);
    if (bad.length) {
      box.textContent = t("errSummary");
      box.hidden = false;
      bad[0].focus();
      return;
    }
    box.hidden = true;

    var btn = $("submit-btn");
    btn.disabled = true;
    btn.textContent = t("sending");
    var projectKey = $("project").value;
    var kind = (document.querySelector("input[name=kind]:checked") || {}).value || "doubt";
    var proj = PROJECTS.filter(function (p) { return p.key === projectKey; })[0] || {};

    api("/api/tickets", {
      method: "POST",
      body: {
        project: projectKey,
        project_label: proj.en || projectKey,
        kind: kind,
        name: name.value.trim(),
        phone: $("phone").value.trim(),
        message: msg.value.trim(),
        page: sourcePage(),
        lang: lang,
        website: $("website").value
      }
    }).then(function (res) {
      saveTicket({ id: res.id, token: res.token, project: projectKey, created: Math.floor(Date.now() / 1000) });
      $("ticket-form").reset();
      fillProjects();
      justCreated = true;
      location.hash = "t=" + res.id + "-" + res.token;
    }).catch(function (e) {
      box.textContent = errText(e);
      box.hidden = false;
      box.focus();
    }).then(function () {
      btn.disabled = false;
      btn.textContent = t("send");
    });
  }

  // ---------- Ticket view ----------
  var current = null; // {id, token, data}
  var pollTimer = null;
  var justCreated = false;
  var baseTitle = "";

  function parseHash() {
    var m = /^#t=(\d+)-([A-Za-z0-9_-]+)$/.exec(location.hash);
    return m ? { id: m[1], token: m[2] } : null;
  }

  function route() {
    var h = parseHash();
    stopPolling();
    if (!h) {
      current = null;
      $("view-ticket").hidden = true;
      $("view-form").hidden = false;
      renderMyTickets();
      return;
    }
    $("view-form").hidden = true;
    $("view-ticket").hidden = false;
    $("ticket-error").hidden = true;
    $("ticket-notice").hidden = !justCreated;
    current = { id: h.id, token: h.token, data: null };
    $("ticket-title").textContent = t("ticket") + " " + h.id;
    $("thread").textContent = "";
    load(true);
  }

  function load(first) {
    if (!current) return;
    var id = current.id, token = current.token;
    return api("/api/tickets/" + id, { token: token }).then(function (data) {
      if (!current || current.id !== id) return;
      var before = current.data ? current.data.messages.length : 0;
      var prevData = current.data;
      current.data = data;
      saveTicket({ id: data.id, token: token, project: data.project, created: data.created_at });
      renderTicket(data, false);
      if (first) {
        $("ticket-title").focus();
        if (justCreated) { announce(t("savedNotice")); justCreated = false; }
      } else if (prevData && data.messages.length > before) {
        var fresh = data.messages.slice(before).filter(function (m) { return m.from === "staff"; });
        if (fresh.length) {
          announce(t("newReplies") + fresh.map(function (m) { return m.text; }).join(" … "));
          if (document.hidden) document.title = "(" + fresh.length + ") " + baseTitle;
        }
      }
      schedulePoll();
    }).catch(function (e) {
      if (first) {
        var box = $("ticket-error");
        box.textContent = errText(e);
        box.hidden = false;
      }
      if (!e.status || e.status >= 500 || e.status === 429) schedulePoll();
    });
  }

  function renderTicket(d, _unused) {
    if (!d) return;
    $("ticket-title").textContent = t("ticket") + " " + d.id + " — " + projectName(d.project);
    $("ticket-meta").textContent =
      t("kinds")[d.kind] + " · " + t("status") + ": " + (d.status === "closed" ? t("statusClosed") : t("statusOpen")) +
      " · " + fmtTime(d.created_at);
    var ol = $("thread");
    ol.textContent = "";
    d.messages.forEach(function (m) {
      var li = el("li", m.from === "staff" ? "staff" : "user");
      var who = el("p", "who", m.from === "staff" ? (m.author || t("team")) : t("you"));
      who.appendChild(document.createTextNode(" "));
      who.appendChild(el("span", "when", fmtTime(m.at)));
      li.appendChild(who);
      li.appendChild(el("p", "body", m.text));
      ol.appendChild(li);
    });
    var hasStaff = d.messages.some(function (m) { return m.from === "staff"; });
    $("waiting").hidden = hasStaff;
    baseTitle = document.title.replace(/^\(\d+\) /, "");
  }

  function schedulePoll() {
    stopPolling();
    if (!current) return;
    pollTimer = setTimeout(function () {
      if (document.hidden) { schedulePoll(); return; }
      load(false);
    }, POLL_MS);
  }
  function stopPolling() { if (pollTimer) clearTimeout(pollTimer); pollTimer = null; }

  function onReply(ev) {
    ev.preventDefault();
    if (!current) return;
    var box = $("reply"), text = box.value.trim();
    if (!text) { box.focus(); return; }
    var btn = $("reply-btn");
    btn.disabled = true;
    btn.textContent = t("sending");
    api("/api/tickets/" + current.id + "/messages", { method: "POST", token: current.token, body: { text: text } })
      .then(function () {
        box.value = "";
        announce(t("sent"));
        return load(false);
      })
      .catch(function (e) {
        var err = $("ticket-error");
        err.textContent = errText(e);
        err.hidden = false;
      })
      .then(function () { btn.disabled = false; btn.textContent = t("send"); });
  }

  // ---------- Start ----------
  chosenProject = detectProject();
  applyLang();
  $("project").value = chosenProject;

  $("lang-toggle").addEventListener("click", function () {
    lang = lang === "ml" ? "en" : "ml";
    localStorage.setItem(LANG_KEY, lang);
    localStorage.setItem(SITE_LANG_KEY, lang);
    applyLang();
  });
  $("ticket-form").addEventListener("submit", onSubmit);
  $("reply-form").addEventListener("submit", onReply);
  $("refresh-btn").addEventListener("click", function () { load(false); });
  $("new-btn").addEventListener("click", function () {
    history.pushState(null, "", location.pathname + location.search);
    route();
    $("form-title").setAttribute("tabindex", "-1");
    $("form-title").focus();
  });
  $("copy-link").addEventListener("click", function () {
    var url = location.href;
    (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject())
      .then(function () { announce(t("copied")); })
      .catch(function () { window.prompt(t("copyLink"), url); });
  });
  document.addEventListener("visibilitychange", function () {
    if (!document.hidden) {
      document.title = baseTitle || document.title;
      if (current) load(false);
    }
  });
  window.addEventListener("hashchange", route);
  route();
})();
