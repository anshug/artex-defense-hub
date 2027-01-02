#!/usr/bin/env python3
"""Build the GitHub Pages site from the Markdown guides.

Run after editing any guide:  pip install markdown && python3 tools/build_site.py
It rewrites the HTML pages, sitemap.xml and llms.txt. index.html is edited by hand.
"""
import datetime, html, json, os, re, subprocess
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://anshug.github.io/artex-defense-hub/"
REPO = "https://github.com/anshug/artex-defense-hub"
BLOB = REPO + "/blob/main/"
VIDEO = "https://youtu.be/-pWjzODkgqA"
AUTHOR = {"@type": "Person", "name": "Anshu Gupta", "url": "https://www.linkedin.com/in/fromanshu/",
          "jobTitle": "Founder and CISO", "worksFor": {"@type": "Organization", "name": "Fixin Security", "url": "https://www.fixinsecurity.com"},
          "sameAs": ["https://www.anshugupta.com", "https://github.com/anshug", "https://www.youtube.com/@tohimanshu"]}

# source, page, short name, search title, description
PAGES = [
 ("01-what-is-artex/README.md", "01-what-is-artex/index.html", "What is ARTEX",
  "What is ARTEX? How the AI attack framework works",
  "ARTEX explained: how its AI agents plan and run an attack, how it spread after the GitHub takedown, a 2026 timeline, and what happened in the reported incidents."),
 ("02-detection/README.md", "02-detection/index.html", "Detection",
  "How to detect ARTEX: behavior, indicators and decoys",
  "Detect ARTEX and similar AI-driven attacks: log patterns with starting thresholds, how to use the indicators safely, Docker checks and decoy ideas."),
 ("02-detection/rules/README.md", "02-detection/rules/index.html", "Detection rules",
  "ARTEX detection rules: KQL, Sigma, Suricata and YARA",
  "Free starter detection rules for ARTEX and AI-driven attacks: KQL for Microsoft Sentinel, Sigma, Suricata and YARA, with what each one needs."),
 ("03-hardening/README.md", "03-hardening/index.html", "Hardening checklist",
  "ARTEX hardening checklist: first week, 30 and 90 days",
  "A prioritized checklist to defend against ARTEX: reduce internet exposure, protect app identities, rotate secrets and prepare automatic containment."),
 ("04-incident-response/README.md", "04-incident-response/index.html", "Incident response",
  "ARTEX incident response playbook",
  "What to do if you suspect an ARTEX intrusion: contain and preserve evidence at the same time, look back far enough, and report to the FBI."),
 ("04-incident-response/tabletop-exercise.md", "04-incident-response/tabletop-exercise.html", "Tabletop exercise",
  "AI-driven attack tabletop exercise (60 minutes)",
  "A free 60-minute tabletop exercise for an AI-driven intrusion through a trusted third-party app, with six timed events, questions and a score sheet."),
 ("05-executive-briefing/README.md", "05-executive-briefing/index.html", "Executive briefing",
  "ARTEX board and executive briefing (one page)",
  "A one-page ARTEX briefing for boards and executives: what changed, why it matters, the decisions needed and the questions to expect."),
 ("06-references/README.md", "06-references/index.html", "Advisories and references",
  "ARTEX advisories and research from the FBI, CISA and vendors",
  "ARTEX advisories and research in one list, sorted by name: FBI, CISA, CERT-EU, Microsoft, CrowdStrike, Google, Unit 42, Check Point and more."),
]
BY_SRC = {p[0]: p[1] for p in PAGES}
BY_SRC["README.md"] = "index.html"

CSS = open(os.path.join(ROOT, "index.html")).read().split("<style>")[1].split("</style>")[0].replace("url(assets/", "url(@UP@assets/") + """
.bar{border-bottom:0}.bar nav{padding:18px 0}.bar nav a:first-child{font-weight:700}
.doc{max-width:860px;margin:0 auto;padding:52px 28px 0}
.doc h1{font-size:clamp(32px,4.6vw,48px);line-height:1.12}
.doc h2{font-size:clamp(24px,3vw,30px);margin-top:52px}
.doc h3{margin-top:32px}
.doc p,.doc ul,.doc ol,.doc pre,.doc blockquote,.doc .tw{margin-top:16px}
.doc ul{list-style:disc;padding-left:24px}.doc ol{list-style:decimal;padding-left:26px}.doc li{margin-top:8px}
.doc ul.task{list-style:none;padding-left:0}.doc ul.task li{display:grid;grid-template-columns:22px 1fr;gap:8px}
.doc ul.task input{width:18px;height:18px;margin:5px 0 0;accent-color:#c81a11}
.tw{overflow-x:auto}.doc table{border-collapse:collapse;width:100%;font-size:16px;line-height:1.5}
.doc th,.doc td{text-align:left;vertical-align:top;padding:12px 16px 12px 0;border-top:1px solid var(--line);min-width:110px}
.doc th{border-top:0;font-weight:700}
.doc code{font-size:.9em;background:#fbf3f2;padding:2px 6px;border-radius:5px;overflow-wrap:anywhere}
.doc pre{background:#fbf3f2;padding:18px 20px;border-radius:12px;overflow-x:auto}.doc pre code{padding:0;background:none;overflow-wrap:normal}
.doc blockquote{margin-left:0;margin-right:0;padding:18px 24px;background:#fbf3f2;border-radius:16px}.doc blockquote p{margin:0}
.doc hr{border:0;border-top:1px solid var(--line);margin:40px 0}
.doc .crumb+h1{margin-top:12px}.crumb{font-size:15px;color:var(--mute)}
.more{margin-top:56px;padding:26px 30px;background:#fbf3f2;border-radius:16px}.more h2{margin:0;font-size:22px}
@media(max-width:900px){.doc{padding:36px 20px 0}}
"""


def slug(value, sep="-"):
    return re.sub(r"\s", sep, re.sub(r"[^\w\s-]", "", value.lower()).strip())


def fix_link(url, src, page):
    if re.match(r"(https?:|mailto:|#)", url):
        return url
    path, _, frag = url.partition("#")
    target = os.path.normpath(os.path.join(os.path.dirname(src), path))
    if target not in BY_SRC:
        return BLOB + target
    out = os.path.relpath(BY_SRC[target], os.path.dirname(page) or ".")
    out = re.sub(r"(^|/)index\.html$", r"\1", out) or "./"
    return out + ("#" + frag if frag else "")


def date_of(path):
    out = subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%cs", "--", path], capture_output=True, text=True).stdout.strip()
    return out or datetime.date.today().isoformat()


def url_of(page):
    return SITE + re.sub(r"index\.html$", "", page)


def build(src, page, name, title, desc):
    text = open(os.path.join(ROOT, src)).read()
    # The page has its own navigation, so drop the "Back to" line and the closing "Next:" line.
    text = re.sub(r"^\[Back to .*\n", "", text, flags=re.M)
    text = re.sub(r"^Next: .*\n?", "", text, flags=re.M)
    text = re.sub(r"^# .*$", lambda m: "# " + title, text, count=1, flags=re.M)
    text = re.sub(r"(?m)^(?!- |\d+\. |\s|$)(.+)\n(?=- |1\. )", r"\1\n\n", text)
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "toc"], extension_configs={"toc": {"slugify": slug}})
    body = re.sub(r'href="([^"]+)"', lambda m: f'href="{html.escape(fix_link(html.unescape(m[1]), src, page))}"', body)
    body = re.sub(r"<ul>(\s*<li>(?:<p>)?\[ \])", r'<ul class="task">\1', body)
    body = re.sub(r"<li>(?:<p>)?\[ \] (.*?)(?:</p>\s*)?</li>", r'<li><input type="checkbox" aria-label="Done"><span>\1</span></li>', body, flags=re.S)
    body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    up = "../" * page.count("/")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "TechArticle", "headline": title, "description": desc, "url": url_of(page), "image": SITE + "assets/banner.jpg",
         "datePublished": "2026-12-25", "dateModified": date_of(src), "inLanguage": "en", "author": AUTHOR,
         "license": "https://creativecommons.org/licenses/by/4.0/", "isAccessibleForFree": True, "isPartOf": {"@type": "WebSite", "name": "ARTEX Defense Hub", "url": SITE}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ARTEX Defense Hub", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": name, "item": url_of(page)}]}]}
    links = "".join(f'<li><a href="{up}{re.sub(r"index.html$", "", p[1])}">{p[2]}</a></li>' for p in PAGES if p[1] != page)
    t, d, u = html.escape(title), html.escape(desc), url_of(page)
    icon = re.search(r'<link rel="icon"[^\n]*', open(os.path.join(ROOT, "index.html")).read()).group(0)
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="author" content="Anshu Gupta">
<link rel="canonical" href="{u}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="ARTEX Defense Hub">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{SITE}assets/banner.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#120405">
{icon}
<script type="application/ld+json">{json.dumps(ld)}</script>
<style>{CSS.replace("@UP@", up)}</style>
</head>
<body>
<header class="dark bar"><div class="w"><nav aria-label="Site"><a href="{up}">ARTEX Defense Hub</a><a href="{VIDEO}">Video</a><a href="{up}02-detection/">Detection</a><a href="{up}03-hardening/">Checklist</a><a href="{up}04-incident-response/">Response</a><a href="{REPO}">GitHub</a></nav></div></header>
<main class="doc">
<p class="crumb"><a href="{up}">ARTEX Defense Hub</a> / {html.escape(name)}</p>
{body}
<div class="more"><h2>More in the hub</h2><ul>{links}</ul></div>
<p class="crumb">By <a href="https://www.linkedin.com/in/fromanshu/">Anshu Gupta</a>, Founder and CISO, <a href="https://www.fixinsecurity.com">Fixin Security</a>. <a href="{BLOB}{src}">View or improve this page on GitHub</a>.</p>
</main>
<footer class="hero"><div class="w foot" style="display:block"><p style="margin:0">Copyright 2026 Anshu Gupta. Licensed under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. General guidance, provided as is, without warranty.</p></div></footer>
</body>
</html>
"""
    open(os.path.join(ROOT, page), "w").write(out)


for p in PAGES:
    build(*p)

rows = [(SITE, date_of("index.html"))] + [(url_of(p[1]), date_of(p[0])) for p in PAGES]
open(os.path.join(ROOT, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in rows) + "</urlset>\n")

open(os.path.join(ROOT, "llms.txt"), "w").write(
    "# ARTEX Defense Hub\n\n> Free, defensive resource by Anshu Gupta on ARTEX, the AI-driven attack framework, and similar tools. "
    "It covers how ARTEX works, detection, hardening, incident response and executive briefing. It holds no attack code. Licensed CC BY 4.0.\n\n## Guides\n\n"
    + "".join(f"- [{p[3]}]({url_of(p[1])}): {p[4]}\n" for p in PAGES)
    + f"\n## Data and source\n\n- [Indicators (CSV)]({BLOB}02-detection/iocs.csv): each entry lists its source\n- [Break the Loop: one-page defense map (PDF)]({SITE}02-detection/break-the-loop-defense-map.pdf): each part of an autonomous offensive framework, with its weakness, a control, where to see it and a response to approve in advance\n- [GitHub repository]({REPO})\n- [Video: What Is ARTEX? The FBI Warning Explained and What to Do Now]({VIDEO})\n")
print("built", len(PAGES), "pages")
