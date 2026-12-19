#!/usr/bin/env python3
"""Refresh the agent-facing files. Run after adding or editing any page: python3 tools/agentize.py"""
import glob, hashlib, html, json, os, re, sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Change this (or set SITE_URL) when the site moves to another domain
BASE = os.environ.get("SITE_URL", "https://use-case.solusindotama.com/")
DATA = json.load(open(os.path.join(ROOT, "agent-data.json"), encoding="utf-8"))
DESC = DATA["about"]
SERVICES = [(s["name"], s["description"]) for s in DATA["services"]]
MAIL, TEL = DATA["contact"]["email"], DATA["contact"]["telephone"]
SAME_AS = ["https://www.linkedin.com/company/solusindo-total-teknikatama", "https://www.instagram.com/solusindotama",
           "https://www.facebook.com/solusindotama", "https://twitter.com/Solusindotama"]
ENTITY = "https://solusindotama.com/"
# A new style.css gets a new address, so browsers can't pair new pages with a cached old stylesheet
CSS_VERSION = hashlib.md5(open(os.path.join(ROOT, "style.css"), "rb").read()).hexdigest()[:8]
MARK = re.compile(r"<!--agent-->.*?<!--/agent-->\n", re.S)

def url_of(rel):
    return BASE + re.sub(r"(^|/)index\.html$", r"\1", rel)

def md_of(rel):
    return rel[:-5] + ".md"

class Markdown(HTMLParser):
    """Small HTML-to-Markdown converter that keeps one language."""
    SKIP = {"head", "script", "style", "svg", "nav", "button", "header"}
    VOID = {"meta", "link", "img", "br", "input", "hr", "source"}

    def __init__(self, lang):
        super().__init__()
        self.lang, self.out, self.stack, self.href = lang, [], [], None

    def hidden(self):
        return any(h for _, h in self.stack)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.VOID:
            if tag == "br" and not self.hidden():
                self.out.append("\n")
            return
        other = tag != "html" and a.get("lang") not in (None, self.lang)
        # blog pages mark languages with lang-id / lang-en classes instead
        other = other or f"lang-{'en' if self.lang == 'id' else 'id'}" in (a.get("class") or "").split()
        self.stack.append((tag, tag in self.SKIP or other))
        if self.hidden():
            return
        if re.fullmatch("h[1-6]", tag):
            self.out.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag == "li":
            self.out.append("\n- ")
        elif tag in ("p", "div", "section", "ul", "ol", "table", "footer"):
            self.out.append("\n\n")
        elif tag == "tr":
            self.out.append("\n")
        elif tag in ("td", "th"):
            self.out.append(" | ")
        elif tag == "a":
            self.href = a.get("href")
            self.out.append(" [")

    def handle_endtag(self, tag):
        if tag == "a" and not self.hidden() and self.stack:
            self.out.append(f"]({self.href}) ")
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, d):
        if not self.hidden():
            self.out.append(re.sub(r"\s+", " ", d))

def to_md(src, lang):
    p = Markdown(lang)
    p.feed(src)
    text = "".join(p.out)
    text = "\n".join(l.strip() for l in text.split("\n"))
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"

ORG = {"@type": ["Organization", "ProfessionalService"], "@id": ENTITY + "#organization",
       "name": "PT Solusindo Total Teknikatama", "alternateName": "STT Solusindo", "url": ENTITY,
       "logo": BASE + "img/logo.png", "image": BASE + "img/logo.png", "description": DESC, "foundingDate": "2000",
       "email": MAIL, "telephone": TEL, "areaServed": {"@type": "Country", "name": "Indonesia"},
       "address": {"@type": "PostalAddress", "streetAddress": "The City Tower Level 12, Jl. MH Thamrin No. 81",
                   "addressLocality": "Jakarta", "postalCode": "10310", "addressCountry": "ID"},
       "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": MAIL, "telephone": TEL,
                        "availableLanguage": ["id", "en"]},
       "sameAs": SAME_AS}

def jsonld(rel, title, desc):
    url = url_of(rel)
    kind = {"about.html": "AboutPage", "contact.html": "ContactPage"}.get(rel, "WebPage")
    graph = [ORG,
             {"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": "STT Solusindo",
              "inLanguage": ["id", "en"], "publisher": {"@id": ENTITY + "#organization"}},
             {"@type": kind, "@id": url + "#webpage", "url": url, "name": title, "description": desc,
              "isPartOf": {"@id": BASE + "#website"}, "about": {"@id": ENTITY + "#organization"}}]
    if rel == "index.html":
        graph += [{"@type": "Service", "name": n, "description": d, "provider": {"@id": ENTITY + "#organization"}}
                  for n, d in SERVICES]
    else:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": title, "item": url}]})
    if rel.startswith(("stories/", "posts/")):
        graph.append({"@type": "Article", "headline": title[:110], "description": desc, "mainEntityOfPage": url,
                      "author": {"@id": ENTITY + "#organization"}, "publisher": {"@id": ENTITY + "#organization"}})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c")

patterns = ["*.html", "stories/*.html", "use-cases/*.html", "posts/*/*.html", "blog/index.html", "blog/20260527.html", "blog/*/index.html"]
pages = sorted(os.path.relpath(p, ROOT).replace(os.sep, "/") for g in patterns for p in glob.glob(os.path.join(ROOT, g)))
titles = {}
for rel in pages:
    path = os.path.join(ROOT, rel)
    src = MARK.sub("", open(path, encoding="utf-8").read())
    src = re.sub(r'(href="(?:\.\./)*style\.css)(?:\?v=\w+)?"', rf'\1?v={CSS_VERSION}"', src)
    t = re.search(r"<title>(.*?)</title>", src, re.S)
    d = re.search(r'<meta name="description" content="([^"]*)"', src)
    if not t or not d:
        sys.exit(f"{rel}: add a <title> and a meta description first")
    title = html.unescape(t.group(1)).split(" | ")[0].strip()
    desc = html.unescape(d.group(1))
    titles[rel] = (title, desc)
    lang = "en" if rel.endswith("en.html") else "id"
    open(os.path.join(ROOT, md_of(rel)), "w", encoding="utf-8").write(to_md(src, lang))
    if not rel.startswith("posts/"):
        open(os.path.join(ROOT, rel[:-5] + ".en.md"), "w", encoding="utf-8").write(to_md(src, "en"))
    up = "../" * rel.count("/")
    canonical = "" if 'rel="canonical"' in src else f'<link rel="canonical" href="{url_of(rel)}">\n'
    # blog articles ship their own structured data
    own_ld = "application/ld+json" in src
    head = ("<!--agent-->\n" + canonical
            + f'<link rel="alternate" type="text/markdown" href="{up}{md_of(rel)}">\n'
            + ("" if own_ld else f'<script type="application/ld+json">{jsonld(rel, title, desc)}</script>\n')
            + f'<script src="{up}webmcp.js" defer></script>\n<!--/agent-->\n')
    open(path, "w", encoding="utf-8").write(src.replace("</head>", head + "</head>", 1))

with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"  <url><loc>{url_of(r)}</loc></url>\n" for r in pages) + "</urlset>\n")
with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(f"User-agent: *\nContent-Signal: search=yes, ai-input=yes, ai-train=no\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
is_article = lambda r: r.startswith("posts/") or (r.startswith("blog/") and r != "blog/index.html")
link = lambda r: f"- [{titles[r][0]}]({BASE}{md_of(r)}): {titles[r][1]}"
with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(["# PT Solusindo Total Teknikatama (STT Solusindo)", "", "> " + DESC, "",
        f"Contact: {MAIL}, {TEL}. Pages are in Indonesian; English versions are the .en.md files (articles: en.md).", "",
        "## Pages", *[link(r) for r in pages if not is_article(r)], "",
        "## Articles", *[link(r) for r in pages if is_article(r)], "",
        "## More", f"- [Company website]({ENTITY})", f"- [Blog]({BASE}blog/)", f"- [Sitemap]({BASE}sitemap.xml)", ""]))
os.makedirs(os.path.join(ROOT, ".well-known/mcp"), exist_ok=True)
card = {"name": "stt-solusindo", "version": "1.0.0", "protocolVersion": "2025-06-18",
        "description": "Read-only information about STT Solusindo services, success stories and contacts.",
        "serverInfo": {"name": "stt-solusindo", "version": "1.0.0"}, "endpoint": BASE + "mcp",
        "transport": {"type": "streamable-http", "endpoint": "/mcp"}, "capabilities": {"tools": {}}}
with open(os.path.join(ROOT, ".well-known/mcp/server-card.json"), "w", encoding="utf-8") as f:
    json.dump(card, f, indent=2)
print(len(pages), "pages refreshed")
