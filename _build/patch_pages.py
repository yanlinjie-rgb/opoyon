# -*- coding: utf-8 -*-
"""One-off patch: add the Insights nav item + footer link to the six existing
pages, and insert the 'Insights' section on the homepage. Idempotent."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_build"))
import build  # noqa: E402

PAGES = ["index.html", "products.html", "bom-service.html", "about.html",
         "contact.html", "thank-you.html"]

NAV_OLD = "BOM Sourcing</a>\n"
NAV_NEW = 'BOM Sourcing</a>\n      <a class="nav-link" href="blog.html">Insights</a>\n'

FOOT_OLD = "<h4>Support</h4>\n        <ul>\n"
FOOT_NEW = ("<h4>Resources</h4>\n        <ul>\n"
            '          <li><a href="blog.html">Insights &amp; guides</a></li>\n')

CTA_ANCHOR = "<!-- ============================ CTA ============================ -->"

INSIGHTS = """<!-- ============================ INSIGHTS ============================ -->
<section class="section">
  <div class="container">
    <div class="section-head section-head--split">
      <div>
        <p class="eyebrow">Insights</p>
        <h2>What we learn quoting parts all day.</h2>
      </div>
      <p class="lead">Practical guides for buyers and hardware engineers — on replacing obsolete parts, preparing a BOM, choosing a dielectric, and telling a distributor from a broker.</p>
    </div>
    <div class="post-grid">
%s
    </div>
    <div style="margin-top:34px">
      <a class="text-link" href="blog.html">Browse all %d guides
        <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2.5 8h11M9.5 4l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </a>
    </div>
  </div>
</section>

""" % (build.post_cards(3), len(build.ARTICLES))

changed = []
for name in PAGES:
    path = os.path.join(ROOT, name)
    with open(path, encoding="utf-8") as f:
        s = f.read()
    orig = s
    if 'href="blog.html">Insights</a>' not in s and NAV_OLD in s:
        s = s.replace(NAV_OLD, NAV_NEW, 1)
    if "<h4>Support</h4>" in s:
        s = s.replace(FOOT_OLD, FOOT_NEW, 1)
    if name == "index.html" and CTA_ANCHOR in s:
        block = re.search(r"<!-- =+ INSIGHTS =+ -->.*?(?=<!-- =+ CTA)", s, re.S)
        if block:
            s = s[:block.start()] + INSIGHTS + s[block.end():]
        else:
            s = s.replace(CTA_ANCHOR, INSIGHTS + CTA_ANCHOR, 1)
    if s != orig:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(s)
        changed.append(name)

print("patched:", ", ".join(changed) if changed else "nothing")

# verify every page now links to the blog
missing = []
for name in PAGES:
    with open(os.path.join(ROOT, name), encoding="utf-8") as f:
        if 'href="blog.html"' not in f.read():
            missing.append(name)
print("pages still missing a blog link:", missing or "none")
