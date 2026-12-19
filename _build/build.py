"""Builds the main site pages from tools.json.

Run from anywhere:   python _build/build.py
It writes: index.html, about/index.html, tools/index.html, tools/<slug>/index.html,
404.html, sitemap.xml, robots.txt, and the menu inside support/index.html
(The _build folder itself is not published by GitHub Pages.)
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "_build", "tools.json"), encoding="utf-8"))
TOOLS = DATA["tools"]
CATS = DATA["categories"]
YEAR = 2026
SUPPORT = "/support/"
BLOG = "/blogs/"
SITE = "https://hamsajaisal.com"


def e(s):
    return html.escape(s, quote=True)


def t(en, ml, tag="span", cls="", raw=False):
    """Both languages side by side; CSS shows one. Malayalam is tagged lang="ml"."""
    if not raw:
        en, ml = e(en), e(ml)
    c = (" " + cls) if cls else ""
    return f'<{tag} class="t-en{c}">{en}</{tag}><{tag} class="t-ml{c}" lang="ml">{ml}</{tag}>'


def name_ml(tool):
    return tool.get("name_ml") or tool["name"]


# ---------- shared pieces ----------

ICON_MARK = """<svg class="brand-mark" viewBox="0 0 40 40" aria-hidden="true" focusable="false">
<rect width="40" height="40" rx="11" fill="#0d5a4a"/><circle cx="31" cy="9" r="4" fill="#e3a93c"/>
<text x="20" y="27" text-anchor="middle" font-family="Georgia, serif" font-size="17" font-weight="700" fill="#fff">HJ</text></svg>"""

NAV = [
    ("home", "/", "Home", "ഹോം"),
    ("about", "/about/", "About Me", "എന്നെക്കുറിച്ച്"),
    ("tools", "/tools/", "Tools & Applications", "ടൂളുകളും ആപ്പുകളും"),
    ("blog", BLOG, "Blogs", "ബ്ലോഗുകൾ"),
    ("contact", SUPPORT, "Contact", "ബന്ധപ്പെടാൻ"),
]

HEAD_SCRIPT = """<script>(function(){var l=null;try{l=new URLSearchParams(location.search).get('lang')||localStorage.getItem('lang');}catch(e){}if(!l)l=(navigator.language||'').indexOf('ml')===0?'ml':'en';if(l!=='ml')l='en';var d=document.documentElement;d.setAttribute('data-lang',l);d.lang=l;var t=d.getAttribute('data-title-'+l);if(t)document.title=t;})();</script>"""


def page(current, title_en, title_ml, desc, body, skip_en="Skip to main content", skip_ml="പ്രധാന ഭാഗത്തേക്ക് പോകാം", extra_head="", path="/"):
    """path is the page address for search engines; None means "do not list this page"."""
    where = (f'<link rel="canonical" href="{SITE}{path}">\n<meta property="og:url" content="{SITE}{path}">'
             if path else '<meta name="robots" content="noindex">')
    nav = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if key == current else ""}>{t(en, ml)}</a></li>'
        for key, href, en, ml in NAV
    )
    foot_nav = "".join(f'<li><a href="{href}">{t(en, ml)}</a></li>' for key, href, en, ml in NAV)
    return f"""<!DOCTYPE html>
<html lang="en" data-title-en="{e(title_en)}" data-title-ml="{e(title_ml)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title_en)}</title>
{HEAD_SCRIPT}
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title_en)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}/assets/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Hamsa Jaisal – free, accessible tools for Kerala classrooms">
<meta name="twitter:card" content="summary_large_image">
{where}
<meta name="theme-color" content="#0d5a4a">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/site.js" defer></script>
{extra_head}</head>
<body>
<a class="skip" href="#main">{t(skip_en, skip_ml)}</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/">{ICON_MARK}<span>{t("Hamsa Jaisal", "ഹംസ ജൈസൽ")}</span></a>
    <nav class="site-nav" data-aria-en="Main" data-aria-ml="പ്രധാന മെനു" aria-label="Main"><ul>{nav}</ul></nav>
    <button type="button" class="lang-btn" id="lang-btn"><span class="t-en" lang="ml">മലയാളം</span><span class="t-ml" lang="en">English</span></button>
  </div>
</header>
<p id="lang-status" class="vh" role="status" aria-live="polite"></p>
<main id="main" tabindex="-1">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <nav data-aria-en="Footer" data-aria-ml="അടിക്കുറിപ്പ് മെനു" aria-label="Footer"><ul>{foot_nav}</ul></nav>
    {t("Tip: to make the text bigger, press Ctrl and + together. Ctrl and − makes it smaller, and Ctrl and 0 sets it back. On a Mac use Cmd instead of Ctrl. On a phone, spread two fingers on the screen.",
       "സൂചന: അക്ഷരം വലുതാക്കാൻ Ctrl-ഉം +-ഉം ഒരുമിച്ച് അമർത്തുക. ചെറുതാക്കാൻ Ctrl-ഉം −-ഉം, പഴയ വലിപ്പത്തിലേക്ക് മടങ്ങാൻ Ctrl-ഉം 0-ഉം. Mac-ൽ Ctrl-നു പകരം Cmd. ഫോണിൽ രണ്ട് വിരൽ കൊണ്ട് സ്ക്രീനിൽ അകത്തി വലുതാക്കാം.", "p", "zoom-tip")}
    {t(f"© {YEAR} Hamsa Jaisal KP. Each project has its own open source licence, shown in its source code. This site collects no data and uses no cookies.",
       f"© {YEAR} Hamsa Jaisal KP. ഓരോ പ്രോജക്ടിനും അതിന്റേതായ ഓപ്പൺ സോഴ്സ് ലൈസൻസ് ഉണ്ട്, അത് source code-ൽ കാണാം. ഈ സൈറ്റ് ഒരു വിവരവും ശേഖരിക്കുന്നില്ല, cookies ഉപയോഗിക്കുന്നില്ല.", "p")}
  </div>
</footer>
</body>
</html>
"""


def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print("wrote", rel)


# ---------- action links ----------

def primary_label(tool):
    n, m = tool["name"], name_ml(tool)
    a = tool["primary"]["action"]
    return {
        "try": (f"Try {n}", f"{m} തുറക്കാം"),
        "download": (f"Download {n}", f"{m} download ചെയ്യാം"),
        "play": (f"Get {n} on Google Play", f"{m} Google Play-ൽ നിന്ന് എടുക്കാം"),
        "telegram": (f"Open {n} in Telegram", f"{m} Telegram-ൽ തുറക്കാം"),
    }[a]


def primary_link(tool, cls="btn"):
    en, ml = primary_label(tool)
    return f'<a class="{cls}" href="{e(tool["primary"]["href"])}">{t(en, ml)}</a>'


def guide_link(tool):
    n, m = tool["name"], name_ml(tool)
    return f'<a href="/tools/{tool["slug"]}/">{t(f"How to use {n}", f"{m} എങ്ങനെ ഉപയോഗിക്കാം")}</a>'


def source_link(tool):
    n, m = tool["name"], name_ml(tool)
    return (f'<a href="{e(tool["source"])}"><span class="t-en">Source code<span class="vh"> of {e(n)}</span></span>'
            f'<span class="t-ml" lang="ml"><span class="vh">{e(m)} </span>Source code</span></a>')


def heading_html(tool, level="h3", link=False):
    en, ml = e(tool["name"]), e(name_ml(tool))
    sub = ""
    if tool.get("subtitle_en"):
        sub = t(tool["subtitle_en"], tool["subtitle_ml"], "span", "sub")
    inner = t(en, ml, raw=True)
    return f"<{level}>{inner}{sub}</{level}>"


# ---------- decorative art (hidden from screen readers) ----------

HERO_ART = """<svg class="hero-art" viewBox="0 0 380 340" aria-hidden="true" focusable="false">
  <circle cx="300" cy="70" r="46" fill="#e3a93c" opacity=".9"/>
  <rect x="30" y="70" width="300" height="200" rx="22" fill="#0d5a4a"/>
  <rect x="48" y="88" width="264" height="164" rx="12" fill="#134f42"/>
  <g stroke="#f7f3ea" stroke-width="7" stroke-linecap="round" opacity=".92">
    <line x1="74" y1="122" x2="214" y2="122"/><line x1="74" y1="152" x2="268" y2="152"/><line x1="74" y1="182" x2="182" y2="182"/>
  </g>
  <g stroke="#e3a93c" stroke-width="6" stroke-linecap="round">
    <line x1="210" y1="226" x2="210" y2="206"/><line x1="226" y1="236" x2="226" y2="196"/><line x1="242" y1="230" x2="242" y2="202"/>
    <line x1="258" y1="240" x2="258" y2="192"/><line x1="274" y1="228" x2="274" y2="204"/>
  </g>
  <rect x="120" y="270" width="120" height="14" rx="7" fill="#a8431f"/>
  <path d="M40 300c40-30 90-34 130-6" fill="none" stroke="#0d5a4a" stroke-width="5" stroke-linecap="round" opacity=".5"/>
  <path d="M330 250c18 8 26 28 18 48-20-6-32-26-18-48z" fill="#3f8f63"/>
  <path d="M330 250c-4 22 2 40 18 48" fill="none" stroke="#2a6b48" stroke-width="3"/>
</svg>"""

HOUSE_ART = """<svg class="feature-art" viewBox="0 0 300 240" aria-hidden="true" focusable="false">
  <circle cx="240" cy="50" r="28" fill="#e3a93c"/>
  <path d="M30 120 150 40l120 80" fill="#a8431f"/>
  <rect x="56" y="112" width="188" height="110" rx="6" fill="#fffdf8"/>
  <rect x="128" y="150" width="44" height="72" rx="22" fill="#0d5a4a" stroke="#e3a93c" stroke-width="4"/>
  <rect x="78" y="138" width="34" height="30" rx="4" fill="#dcece6"/><rect x="188" y="138" width="34" height="30" rx="4" fill="#dcece6"/>
  <circle cx="162" cy="188" r="3.5" fill="#e3a93c"/>
  <path d="M8 224h284" stroke="#dcece6" stroke-width="4" stroke-linecap="round"/>
</svg>"""

ICONS = {
    "about": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>',
    "tools": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/></svg>',
    "blog": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M4 20h4L19 9a2.8 2.8 0 0 0-4-4L4 16v4z"/><path d="M13.5 6.5l4 4"/></svg>',
}


# ---------- home ----------

def build_home():
    n_tools = len(TOOLS)
    mht = next(x for x in TOOLS if x["slug"] == "magic-home-tour")
    cards = [
        ("about", "/about/", "About Me", "എന്നെക്കുറിച്ച്",
         "Who I am, why I build these tools, and how accessibility shapes everything I make.",
         "ഞാൻ ആരാണ്, ഈ ടൂളുകൾ എന്തിന് ഉണ്ടാക്കുന്നു, accessibility എന്റെ എല്ലാ പണിയെയും എങ്ങനെ രൂപപ്പെടുത്തുന്നു എന്ന്.",
         "Read about me", "എന്നെക്കുറിച്ച് വായിക്കാം"),
        ("tools", "/tools/", "Tools & Applications", "ടൂളുകളും ആപ്പുകളും",
         f"All {n_tools} free tools and apps, each with a short guide on how to use it.",
         f"സൗജന്യമായ {n_tools} ടൂളുകളും ആപ്പുകളും, ഓരോന്നും എങ്ങനെ ഉപയോഗിക്കാം എന്ന ചെറിയ വിവരണത്തോടൊപ്പം.",
         "See all tools", "എല്ലാ ടൂളുകളും കാണാം"),
        ("blog", BLOG, "Blogs", "ബ്ലോഗുകൾ",
         "Notes and stories about teaching, accessibility and building these tools.",
         "അധ്യാപനം, accessibility, ഈ ടൂളുകൾ ഉണ്ടാക്കുന്നത് എന്നിവയെക്കുറിച്ചുള്ള കുറിപ്പുകളും അനുഭവങ്ങളും.",
         "Read the blog", "ബ്ലോഗ് വായിക്കാം"),
    ]
    card_html = "".join(f"""
      <li class="card">
        <div class="icon">{ICONS[k]}</div>
        <h3><a href="{href}">{t(en, ml)}</a></h3>
        {t(den, dml, "p")}
        <span class="more" aria-hidden="true">{t(men, mml)} →</span>
      </li>""" for k, href, en, ml, den, dml, men, mml in cards)

    body = f"""
<section class="hero" aria-labelledby="hero-title">
  <div class="wrap hero-grid">
    <div>
      {t("Hamsa Jaisal KP · Parappanangadi, Kerala", "ഹംസ ജൈസൽ കെ.പി. · പരപ്പനങ്ങാടി, കേരളം", "p", "eyebrow")}
      <h1 id="hero-title">{t("Free, accessible tools for Kerala classrooms", "കേരളത്തിലെ ക്ലാസ് മുറികൾക്കായി സൗജന്യ ടൂളുകൾ")}</h1>
      {t("I make free software for schools, for blind and low-vision teachers and students, and for children preparing for exams. I have a visual impairment myself, so everything I build works with a screen reader and a keyboard.",
         "സ്കൂളുകൾക്കും, കാഴ്ചപരിമിതിയുള്ള അധ്യാപകർക്കും കുട്ടികൾക്കും, പരീക്ഷയ്ക്ക് ഒരുങ്ങുന്ന കുട്ടികൾക്കും വേണ്ടി ഞാൻ സൗജന്യ സോഫ്റ്റ്‌വെയറുകൾ ഉണ്ടാക്കുന്നു. എനിക്കും കാഴ്ചപരിമിതിയുണ്ട്, അതുകൊണ്ട് ഞാൻ ഉണ്ടാക്കുന്നതെല്ലാം screen reader-ഉം keyboard-ഉം കൊണ്ട് ഉപയോഗിക്കാം.", "p", "lead")}
      <ul class="btn-row">
        <li><a class="btn" href="/tools/">{t("Explore the tools", "ടൂളുകൾ കാണാം")}</a></li>
        <li><a class="btn btn-ghost" href="/about/">{t("About me", "എന്നെക്കുറിച്ച്")}</a></li>
      </ul>
    </div>
    {HERO_ART}
  </div>
  <div class="wrap">
    <ul class="facts">
      <li><strong>{n_tools}</strong>{t("free tools and apps", "സൗജന്യ ടൂളുകളും ആപ്പുകളും")}</li>
      <li><strong>0</strong>{t("ads, logins or tracking", "പരസ്യം, ലോഗിൻ, ട്രാക്കിംഗ്")}</li>
      <li><strong>NVDA · TalkBack</strong>{t("made for screen readers", "screen reader-കൾക്കായി തയ്യാറാക്കിയത്")}</li>
      <li><strong lang="ml">മലയാളം · English</strong>{t("in both languages", "രണ്ട് ഭാഷകളിലും")}</li>
    </ul>
  </div>
</section>

<section class="section section-alt" aria-labelledby="explore-title">
  <div class="wrap">
    <div class="section-head">
      <h2 id="explore-title">{t("Explore the site", "സൈറ്റിൽ എന്തൊക്കെ")}</h2>
      {t("Three places to start.", "തുടങ്ങാൻ മൂന്ന് വഴികൾ.", "p")}
    </div>
    <ul class="cards">{card_html}
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="feature-title">
  <div class="wrap">
    <div class="feature">
      <div>
        {t("Flagship project", "പ്രധാന പ്രോജക്ട്", "p", "eyebrow")}
        <h2 id="feature-title">{t("Magic Home Tour: USS practice game", "മാജിക് ഹോം ടൂർ: USS പരിശീലന കളി")}</h2>
        {t(mht["desc"]["en"], mht["desc"]["ml"], "p")}
        <ul class="btn-row">
          <li>{primary_link(mht)}</li>
          <li><a class="btn btn-ghost" href="/tools/magic-home-tour/">{t("How to use Magic Home Tour", "മാജിക് ഹോം ടൂർ എങ്ങനെ ഉപയോഗിക്കാം")}</a></li>
        </ul>
      </div>
      {HOUSE_ART}
    </div>
  </div>
</section>

<section class="section section-alt" aria-labelledby="support-title">
  <div class="wrap">
    <h2 id="support-title">{t("Support my work", "എന്റെ പ്രവർത്തനങ്ങളെ പിന്തുണയ്ക്കാം")}</h2>
    <div class="support">
      <div>
        {t("All these projects are free and will stay free. If you would like to support the development of my projects, you can give whatever you like, once or whenever you wish. Any amount is welcome.",
           "ഈ പ്രോജക്ടുകളെല്ലാം സൗജന്യമാണ്, എപ്പോഴും സൗജന്യമായിരിക്കും. എന്റെ പ്രോജക്ടുകളുടെ വികസനത്തെ പിന്തുണയ്ക്കാൻ ആഗ്രഹിക്കുന്നുവെങ്കിൽ, നിങ്ങൾക്ക് ഇഷ്ടമുള്ള തുക, ഒരിക്കലോ ഇഷ്ടമുള്ളപ്പോഴോ നൽകാം. എത്ര ചെറിയ തുകയും സ്വാഗതം.", "p")}
        <p class="upi">{t("UPI ID:", "UPI ID:")} <strong id="upi-id" lang="en">hamsajaisal@ybl</strong><br>{t("Name: Hamsa Jaisal", "പേര്: Hamsa Jaisal")}</p>
        <button class="btn" id="copy-upi" type="button">{t("Copy UPI ID", "UPI ID കോപ്പി ചെയ്യാം")}</button>
        <a class="btn btn-ghost" id="pay-upi" href="upi://pay?pa=hamsajaisal@ybl&amp;pn=Hamsa%20Jaisal&amp;cu=INR">{t("Open in a UPI app (phone)", "UPI ആപ്പിൽ തുറക്കാം (ഫോൺ)")}</a>
        <p id="copy-status" role="status" aria-live="polite"></p>
        {t("You can also help without money: try a tool in your school and tell me what to improve.",
           "പണമില്ലാതെയും സഹായിക്കാം: ഒരു ടൂൾ നിങ്ങളുടെ സ്കൂളിൽ ഉപയോഗിച്ചുനോക്കി എന്ത് മെച്ചപ്പെടുത്തണമെന്ന് എന്നോട് പറയൂ.", "p")}
      </div>
      <img class="qr" src="/upi-qr.png" width="240" height="271" loading="lazy"
        alt="QR code to pay Hamsa Jaisal K P by UPI. Scan it with any UPI app."
        data-alt-en="QR code to pay Hamsa Jaisal K P by UPI. Scan it with any UPI app."
        data-alt-ml="Hamsa Jaisal K P-ക്ക് UPI വഴി പണം അയക്കാനുള്ള QR code. ഏത് UPI ആപ്പ് കൊണ്ടും scan ചെയ്യാം.">
    </div>
  </div>
</section>

<section class="section" aria-labelledby="contact-title">
  <div class="wrap">
    <h2 id="contact-title">{t("Contact", "ബന്ധപ്പെടാൻ")}</h2>
    {t("Questions, ideas, a problem in an app, or a tool your school needs? Write to me on the contact page and I will reply there. You can also message me on Telegram.",
       "ചോദ്യങ്ങളോ ആശയങ്ങളോ, ഒരു ആപ്പിലെ പ്രശ്നമോ, നിങ്ങളുടെ സ്കൂളിന് വേണ്ട ഒരു ടൂളോ ഉണ്ടോ? ബന്ധപ്പെടാനുള്ള പേജിൽ എഴുതൂ, അവിടെ തന്നെ മറുപടി തരാം. Telegram-ലും മെസ്സേജ് അയക്കാം.", "p")}
    <p><a class="btn" href="{SUPPORT}">{t("Contact me", "എന്നെ ബന്ധപ്പെടാം")}</a></p>
    <ul class="link-list">
      <li><a href="https://t.me/Hamsajaisal">{t("Message me on Telegram", "Telegram-ൽ മെസ്സേജ് അയക്കാം")}</a></li>
      <li><a href="https://github.com/hamsajaisal">{t("My GitHub profile", "എന്റെ GitHub profile")}</a></li>
    </ul>
  </div>
</section>
"""
    write("index.html", page("home",
        "Hamsa Jaisal – free and accessible tools for Kerala classrooms",
        "ഹംസ ജൈസൽ – കേരളത്തിലെ ക്ലാസ് മുറികൾക്കായി സൗജന്യ ടൂളുകൾ",
        "Free and open source tools by Hamsa Jaisal KP for Kerala schools, for blind and low-vision teachers and students, and for children preparing for exams.",
        body))


# ---------- about ----------

def build_about():
    values = [
        ("Free, always", "എപ്പോഴും സൗജന്യം",
         "No ads, no login, no paid version. Anyone can read the code on GitHub.",
         "പരസ്യമില്ല, ലോഗിൻ ഇല്ല, പണം കൊടുക്കേണ്ട പതിപ്പില്ല. ആർക്കും GitHub-ൽ code വായിക്കാം."),
        ("Accessible first", "ആദ്യം accessibility",
         "Every tool is tested with a screen reader and a keyboard, because that is how I use computers myself.",
         "ഓരോ ടൂളും screen reader-ഉം keyboard-ഉം കൊണ്ട് പരിശോധിക്കുന്നു, കാരണം ഞാൻ കമ്പ്യൂട്ടർ ഉപയോഗിക്കുന്നത് അങ്ങനെയാണ്."),
        ("Made for Kerala", "കേരളത്തിനായി",
         "Malayalam and English, Kerala's syllabus, and the real paperwork of our schools.",
         "മലയാളവും ഇംഗ്ലീഷും, കേരള സിലബസ്, നമ്മുടെ സ്കൂളുകളിലെ യഥാർത്ഥ കടലാസുപണികൾ."),
        ("Private by design", "സ്വകാര്യത ഉറപ്പ്",
         "Nothing is tracked. Children's progress stays on their own device.",
         "ഒന്നും ട്രാക്ക് ചെയ്യുന്നില്ല. കുട്ടികളുടെ പുരോഗതി അവരുടെ ഉപകരണത്തിൽ തന്നെ."),
    ]
    vals = "".join(f"<li><h3>{t(a, b)}</h3>{t(c, d, 'p')}</li>" for a, b, c, d in values)
    body = f"""
<section class="section" aria-labelledby="about-title">
  <div class="wrap">
    <div class="prose">
      {t("About me", "എന്നെക്കുറിച്ച്", "p", "eyebrow")}
      <h1 id="about-title">{t("Hello, I'm Hamsa Jaisal KP", "നമസ്കാരം, ഞാൻ ഹംസ ജൈസൽ കെ.പി.")}</h1>
      {t("I'm from Parappanangadi in Kerala. I studied sociology and social work, and trained as a teacher.",
         "ഞാൻ പരപ്പനങ്ങാടി സ്വദേശിയാണ്. സോഷ്യോളജിയും സോഷ്യൽ വർക്കും പഠിച്ചു, പിന്നെ അധ്യാപക പരിശീലനവും (B.Ed) നേടി.", "p", "lead")}
      {t("I have a visual impairment, and I use a screen reader every day. Many apps that schools depend on are hard or impossible to use without sight. So I started building my own: tools that a blind teacher can use as easily as anyone else, and that sighted teachers and children enjoy too.",
         "എനിക്ക് കാഴ്ചപരിമിതിയുണ്ട്, ദിവസവും screen reader ഉപയോഗിക്കുന്നു. സ്കൂളുകൾ ആശ്രയിക്കുന്ന പല ആപ്പുകളും കാഴ്ചയില്ലാതെ ഉപയോഗിക്കാൻ പ്രയാസമാണ്, ചിലത് ഒട്ടും പറ്റില്ല. അതുകൊണ്ട് ഞാൻ സ്വന്തമായി ഉണ്ടാക്കാൻ തുടങ്ങി: കാഴ്ചയില്ലാത്ത ഒരു അധ്യാപകന് മറ്റാരെയും പോലെ എളുപ്പത്തിൽ ഉപയോഗിക്കാവുന്ന, കാഴ്ചയുള്ള അധ്യാപകർക്കും കുട്ടികൾക്കും ഇഷ്ടപ്പെടുന്ന ടൂളുകൾ.", "p")}
      {t("Today there are timetable and accounts apps for schools, a blackboard for blind teachers, games and models for the classroom, a USS practice game, and a few tools for everyday life.",
         "ഇന്ന് സ്കൂളുകൾക്കുള്ള ടൈംടേബിൾ, കണക്ക് ആപ്പുകൾ, കാഴ്ചയില്ലാത്ത അധ്യാപകർക്കുള്ള ബോർഡ്, ക്ലാസ് മുറിക്കുള്ള കളികളും മാതൃകകളും, ഒരു USS പരിശീലന കളി, ദൈനംദിന ജീവിതത്തിനുള്ള ചില ടൂളുകൾ എന്നിവ ഉണ്ട്.", "p")}
      <ul class="btn-row">
        <li><a class="btn" href="/tools/">{t("See my tools and apps", "എന്റെ ടൂളുകളും ആപ്പുകളും കാണാം")}</a></li>
        <li><a class="btn btn-ghost" href="{BLOG}">{t("Read my blog", "എന്റെ ബ്ലോഗ് വായിക്കാം")}</a></li>
      </ul>
    </div>
  </div>
</section>
<section class="section section-alt" aria-labelledby="edu-title">
  <div class="wrap">
    <h2 id="edu-title">{t("Education", "പഠനം")}</h2>
    <ul class="values">
      <li><h3>B.Ed</h3>{t("Government College of Teacher Education, Kozhikode", "ഗവൺമെന്റ് കോളേജ് ഓഫ് ടീച്ചർ എജ്യുക്കേഷൻ, കോഴിക്കോട്", "p")}</li>
      <li><h3>{t("Master of Social Work (MSW), 2015", "മാസ്റ്റർ ഓഫ് സോഷ്യൽ വർക്ക് (MSW), 2015")}</h3>{t("Sree Sankaracharya University of Sanskrit, Kalady", "ശ്രീ ശങ്കരാചാര്യ സംസ്കൃത സർവകലാശാല, കാലടി", "p")}</li>
      <li><h3>{t("BA Sociology, 2013", "BA സോഷ്യോളജി, 2013")}</h3>{t("Farook College, Kozhikode", "ഫാറൂഖ് കോളേജ്, കോഴിക്കോട്", "p")}</li>
    </ul>
  </div>
</section>
<section class="section" aria-labelledby="values-title">
  <div class="wrap">
    <h2 id="values-title">{t("What I care about", "ഞാൻ പ്രാധാന്യം കൊടുക്കുന്നത്")}</h2>
    <ul class="values">{vals}</ul>
  </div>
</section>
<section class="section section-alt" aria-labelledby="reach-title">
  <div class="wrap">
    <h2 id="reach-title">{t("Get in touch", "ബന്ധപ്പെടാം")}</h2>
    {t("I'm always happy to hear from teachers, parents and students.", "അധ്യാപകരിൽ നിന്നും രക്ഷിതാക്കളിൽ നിന്നും കുട്ടികളിൽ നിന്നും കേൾക്കാൻ എനിക്ക് എപ്പോഴും സന്തോഷമാണ്.", "p")}
    <ul class="link-list">
      <li><a href="https://t.me/Hamsajaisal">{t("Message me on Telegram", "Telegram-ൽ മെസ്സേജ് അയക്കാം")}</a></li>
      <li><a href="{SUPPORT}">{t("Ask a question or report a problem in any app", "ഏത് ആപ്പിനെക്കുറിച്ചും സംശയം ചോദിക്കാം / പ്രശ്നം അറിയിക്കാം")}</a></li>
      <li><a href="https://github.com/hamsajaisal">{t("My GitHub profile", "എന്റെ GitHub profile")}</a></li>
    </ul>
  </div>
</section>
"""
    write("about/index.html", page("about", "About Me – Hamsa Jaisal", "എന്നെക്കുറിച്ച് – ഹംസ ജൈസൽ",
        "About Hamsa Jaisal KP from Parappanangadi, Kerala, who has a visual impairment and builds free, accessible tools for schools.", body, path="/about/"))


# ---------- tools list ----------

def build_tools():
    jump = "".join(f'<li><a href="#{c["id"]}">{t(c["en"], c["ml"])}</a></li>' for c in CATS)
    sections = []
    for c in CATS:
        items = [x for x in TOOLS if x["cat"] == c["id"]]
        if not items:
            continue
        note = t(c["note_en"], c["note_ml"], "p") if c.get("note_en") else ""
        lis = []
        for x in items:
            more = "".join(f'<li><a href="{e(m["href"])}">{t(m["en"], m["ml"])}</a></li>' for m in x.get("more", []))
            lis.append(f"""
      <li class="tool">
        {heading_html(x)}
        {t(x["kind"]["en"], x["kind"]["ml"], "span", "kind")}
        {t(x["desc"]["en"], x["desc"]["ml"], "p")}
        <ul class="actions">
          <li>{primary_link(x)}</li>
          <li>{guide_link(x)}</li>{more}
          <li>{source_link(x)}</li>
        </ul>
      </li>""")
        sections.append(f"""
<section class="cat" id="{c["id"]}" aria-labelledby="{c["id"]}-h">
  <h2 id="{c["id"]}-h">{t(c["en"], c["ml"])}</h2>
  {note}
  <ul class="tool-list">{"".join(lis)}
  </ul>
</section>""")
    body = f"""
<div class="section">
  <div class="wrap">
    <div class="section-head">
      <h1>{t("Tools & Applications", "ടൂളുകളും ആപ്പുകളും")}</h1>
      {t("Every project here is free and open source: no ads, no login, and anyone can read the code on GitHub. Each one has a short guide on how to use it.",
         "ഇവിടെയുള്ള എല്ലാ പ്രോജക്ടുകളും സൗജന്യവും ഓപ്പൺ സോഴ്സുമാണ്: പരസ്യങ്ങളില്ല, ലോഗിൻ ഇല്ല, ആർക്കും GitHub-ൽ code വായിക്കാം. ഓരോന്നും എങ്ങനെ ഉപയോഗിക്കാം എന്ന ചെറിയ വിവരണവും ഉണ്ട്.", "p", "lead")}
    </div>
    <nav data-aria-en="Tool groups" data-aria-ml="ടൂൾ വിഭാഗങ്ങൾ" aria-label="Tool groups"><ul class="jump">{jump}</ul></nav>
    {"".join(sections)}
    <div class="section-head" style="margin-top:56px">
      <h2>{t("Need help with a tool?", "ഒരു ടൂളിൽ സഹായം വേണോ?")}</h2>
      <p><a href="{SUPPORT}">{t("Ask a question or report a problem in any app", "ഏത് ആപ്പിനെക്കുറിച്ചും സംശയം ചോദിക്കാം / പ്രശ്നം അറിയിക്കാം")}</a></p>
    </div>
  </div>
</div>
"""
    write("tools/index.html", page("tools", "Tools & Applications – Hamsa Jaisal", "ടൂളുകളും ആപ്പുകളും – ഹംസ ജൈസൽ",
        "Free, accessible tools and apps for Kerala schools, blind and low-vision teachers, and students, with a guide for each one.", body, path="/tools/"))


# ---------- guide pages ----------

def video_html(tool):
    v = tool.get("video")
    if not v:
        return ""  # no video yet: show nothing
    if v.get("youtube"):
        src = f"https://www.youtube-nocookie.com/embed/{e(v['youtube'])}"
    elif v.get("archive"):
        src = f"https://archive.org/embed/{e(v['archive'])}"
    else:
        return ""
    n, m = tool["name"], name_ml(tool)
    ten, tml = f"Video: how to use {n}", f"വീഡിയോ: {m} എങ്ങനെ ഉപയോഗിക്കാം"
    return f"""
    <h2 id="video">{t("Video guide", "വീഡിയോ")}</h2>
    <div class="video"><iframe src="{src}" title="{e(ten)}" data-title-en="{e(ten)}" data-title-ml="{e(tml)}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe></div>"""


def build_guides():
    for x in TOOLS:
        n, m = x["name"], name_ml(x)
        steps = "".join(f"<li>{t(a, b)}</li>" for a, b in zip(x["steps"]["en"], x["steps"]["ml"]))
        tips = ""
        if x["tips"]["en"]:
            items = "".join(f"<li>{t(a, b)}</li>" for a, b in zip(x["tips"]["en"], x["tips"]["ml"]))
            tips = f"""
    <h2>{t("Keyboard and screen reader tips", "Keyboard, screen reader സൂചനകൾ")}</h2>
    <ul class="tips">{items}</ul>"""
        more = "".join(f'<li><a class="btn btn-ghost" href="{e(mm["href"])}">{t(mm["en"], mm["ml"])}</a></li>' for mm in x.get("more", []))
        body = f"""
<div class="section" style="padding-top:8px">
  <div class="wrap guide">
    <nav data-aria-en="You are here" data-aria-ml="നിങ്ങൾ ഇവിടെയാണ്" aria-label="You are here">
      <ol class="crumbs"><li><a href="/">{t("Home", "ഹോം")}</a></li><li><a href="/tools/">{t("Tools & Applications", "ടൂളുകളും ആപ്പുകളും")}</a></li><li aria-current="page">{t(n, m)}</li></ol>
    </nav>
    <h1>{t(f"How to use {n}", f"{m} എങ്ങനെ ഉപയോഗിക്കാം")}</h1>
    {t(x["kind"]["en"], x["kind"]["ml"], "span", "kind")}
    {t(x["desc"]["en"], x["desc"]["ml"], "p", "lead")}
    <ul class="btn-row">
      <li>{primary_link(x)}</li>{more}
    </ul>

    <h2>{t("Getting started", "തുടങ്ങാം")}</h2>
    <ol class="steps">{steps}</ol>
    {tips}
    {video_html(x)}

    <h2>{t("Need help?", "സഹായം വേണോ?")}</h2>
    <p class="note">{t("If something does not work, or you have a question or an idea, tell me here and I will reply.",
                       "എന്തെങ്കിലും ശരിയായി പ്രവർത്തിക്കുന്നില്ലെങ്കിൽ, അല്ലെങ്കിൽ ഒരു സംശയമോ ആശയമോ ഉണ്ടെങ്കിൽ, ഇവിടെ അറിയിക്കൂ, ഞാൻ മറുപടി തരാം.")}
      <br><a href="{SUPPORT}?project={e(x["support"])}">{t(f"Ask a question about {n}", f"{m}-നെക്കുറിച്ച് സംശയം ചോദിക്കാം")}</a></p>
    <ul class="link-list" style="margin-top:28px">
      <li><a href="/tools/">{t("Back to all tools", "എല്ലാ ടൂളുകളിലേക്കും തിരികെ")}</a></li>
      <li>{source_link(x)}</li>
    </ul>
  </div>
</div>
"""
        write(f"tools/{x['slug']}/index.html", page("tools",
            f"How to use {n} – Hamsa Jaisal", f"{m} എങ്ങനെ ഉപയോഗിക്കാം – ഹംസ ജൈസൽ",
            f"How to use {n}: {x['desc']['en']}", body, path=f"/tools/{x['slug']}/"))


def build_404():
    body = f"""
<section class="section" aria-labelledby="nf-title">
  <div class="wrap">
    <h1 id="nf-title">{t("This page was not found", "ഈ പേജ് കണ്ടെത്താനായില്ല")}</h1>
    {t("The address may be wrong, or the page may have moved. Try one of these instead.",
       "വിലാസം തെറ്റിയതാകാം, അല്ലെങ്കിൽ പേജ് മാറ്റിയതാകാം. പകരം ഇവയിലൊന്ന് നോക്കൂ.", "p", "lead")}
    <ul class="btn-row">
      <li><a class="btn" href="/">{t("Go to the home page", "ഹോം പേജിലേക്ക് പോകാം")}</a></li>
      <li><a class="btn btn-ghost" href="/tools/">{t("See all tools", "എല്ലാ ടൂളുകളും കാണാം")}</a></li>
      <li><a class="btn btn-ghost" href="{SUPPORT}">{t("Contact me", "എന്നെ ബന്ധപ്പെടാം")}</a></li>
    </ul>
  </div>
</section>
"""
    write("404.html", page("404", "Page not found – Hamsa Jaisal", "പേജ് കണ്ടെത്താനായില്ല – ഹംസ ജൈസൽ",
        "This page was not found.", body, path=None))


def build_sitemap():
    paths = ["/", "/about/", "/tools/"] + [f"/tools/{x['slug']}/" for x in TOOLS] + [BLOG, SUPPORT]
    paths += [x["primary"]["href"] for x in TOOLS if x["primary"]["href"].startswith("/")]
    urls = "".join(f"  <url><loc>{SITE}{e(p)}</loc></url>\n" for p in paths)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


def build_support_menu():
    """The contact page is written by hand; only its menu comes from here, between the two marks."""
    path = os.path.join(ROOT, "support", "index.html")
    page_html = open(path, encoding="utf-8").read()
    start, end = "<!-- menu:start (made by _build/build.py) -->", "<!-- menu:end -->"
    before, rest = page_html.split(start)
    after = rest.split(end)[1]
    items = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if key == "contact" else ""}>{t(en, ml)}</a></li>'
        for key, href, en, ml in NAV
    )
    write("support/index.html", f"{before}{start}<ul>{items}</ul>{end}{after}")


def build_blog_layout():
    """Writes the shared page frame into the separate "blogs" repo (if it sits next to this repo),
    so the blog has the same header, menu and footer as the main site. Jekyll fills in the rest."""
    blog_root = os.path.join(os.path.dirname(ROOT), "blogs")
    if not os.path.isdir(blog_root):
        return
    title_en = "{% if page.title %}{{ page.title | escape }} – Hamsa Jaisal{% else %}Blog – Hamsa Jaisal{% endif %}"
    title_ml = "{% if page.title %}{{ page.title | escape }} – ഹംസ ജൈസൽ{% else %}ബ്ലോഗ് – ഹംസ ജൈസൽ{% endif %}"
    desc = "{% if page.excerpt %}{{ page.excerpt | strip_html | strip_newlines | truncate: 160 | escape }}{% else %}Blog posts by Hamsa Jaisal KP{% endif %}"
    extra = '<link rel="stylesheet" href="{{ \'/assets/blog.css\' | relative_url }}">\n{% feed_meta %}\n'
    out = page("blog", title_en, title_ml, desc, "{{ content }}", extra_head=extra, path="{{ page.url | relative_url }}")
    out = out.replace(' aria-current="page"', '{% if page.url == \'/\' %} aria-current="page"{% endif %}')
    path = os.path.join(blog_root, "_layouts", "default.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(out.replace("<!DOCTYPE html>\n", "<!DOCTYPE html>\n<!-- This file is made by _build/build.py in the hamsajaisal.github.io repo. Change it there. -->\n", 1))
    print("wrote", path)


if __name__ == "__main__":
    build_home()
    build_about()
    build_tools()
    build_guides()
    build_404()
    build_sitemap()
    build_support_menu()
    build_blog_layout()
