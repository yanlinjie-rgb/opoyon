# -*- coding: utf-8 -*-
"""
OPOYON site builder — generates the blog index, 10 articles, sitemap.xml and robots.txt
from a single source of truth. Run:  python _build/build.py
"""
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalog_data import PILLARS, CATEGORIES, BRANDS, pillar_of, cats_of
from partner_data import PARTNER_BRANDS, BRAND_WALL, PRODUCT_GROUPS
from old_articles import ARTICLES_OLD

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.opoyon-tech.com"

LOGO = '''<svg class="logo-mark" viewBox="0 0 32 32" fill="none" aria-hidden="true">
        <path d="M 9 2 L 22 2 L 30 10 L 30 23 A 7 7 0 0 1 23 30 L 9 30 A 7 7 0 0 1 2 23 L 2 9 A 7 7 0 0 1 9 2 Z" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>
        <rect x="12" y="12" width="8" height="8" rx="1.5" fill="currentColor"/>
      </svg>'''

ARROW = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2.5 8h11M9.5 4l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
MAIL = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><rect x="1.5" y="3" width="13" height="10" rx="1.8" stroke="currentColor" stroke-width="1.3"/><path d="m2.2 4.2 5.8 4.3 5.8-4.3" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>'
WA = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 1.8a6.1 6.1 0 0 0-5.2 9.3L1.8 14.2l3.2-.9A6.1 6.1 0 1 0 8 1.8Z" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/></svg>'
PHONE = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M5.2 2.4 6.9 5 5.6 6.5c.7 1.4 1.7 2.4 3.1 3.1l1.5-1.3 2.6 1.7c-.2 1.2-1.2 2-2.4 2C6.5 12 3.9 9.4 3.9 5.2c0-1.2.8-2.2 2-2.4" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/></svg>'
PIN = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 14.2s5-4.2 5-7.6a5 5 0 1 0-10 0c0 3.4 5 7.6 5 7.6Z" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/><circle cx="8" cy="6.4" r="1.7" stroke="currentColor" stroke-width="1.3"/></svg>'


def header(p, active):
    def nav(href, label, key):
        cls = "nav-link is-active" if key == active else "nav-link"
        return '      <a class="%s" href="%s%s">%s</a>' % (cls, p, href, label)

    # Products mega-menu
    rows = []
    for pl in sorted(PILLARS, key=lambda x: -sum(1 for c in CATEGORIES if c["l1"] == x["key"])):
        n = sum(1 for c in CATEGORIES if c["l1"] == pl["key"])
        if not n:
            continue
        rows.append('        <a href="%scategories.html#%s">%s<span>%d</span></a>' % (p, pl["key"], pl["name"], n))
    cls_p = "nav-link nav-link--drop is-active" if active == "products" else "nav-link nav-link--drop"
    products_html = ('''      <div class="nav-drop">
        <a class="%s" href="%sproducts.html">Products
          <svg viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </a>
        <div class="nav-drop-panel">
          <div class="nav-drop-grid">
%s
          </div>
          <div class="nav-drop-sub">
            <a href="%sproduct-groups.html">Product groups</a>
            <a href="%spartnered-brands.html">Authorized brands</a>
            <a class="is-primary" href="%scategories.html">All %d categories</a>
          </div>
        </div>
      </div>''' % (cls_p, p, "\n".join(rows), p, p, p, len(CATEGORIES)))

    return '''<header class="site-header">
  <div class="container header-inner">
    <a class="logo" href="{p}index.html" aria-label="OPOYON — home">
      {logo}
      <span class="logo-word"><svg class="logo-type" viewBox="0 0 604 100" fill="none" aria-hidden="true"><g stroke="currentColor" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"><circle cx="50" cy="50" r="42"/><path d="M128 92V8h32a22 22 0 0 1 0 44h-32"/><circle cx="260" cy="50" r="42"/><path d="M338 8l24 36 24-36M362 44v48"/><circle cx="464" cy="50" r="42"/><path d="M542 92V8l54 84V8"/></g></svg><span>ELECTRONICS</span></span>
    </a>
    <nav class="nav" aria-label="Primary">
{home}
{products}
{manufacturers}
{bom}
{insights}
{about}
{contact}
    </nav>
    <div class="header-actions">
      <a class="header-tel" href="mailto:sylvan@opoyon-tech.com">
        {mail}
        sylvan@opoyon-tech.com
      </a>
      <a class="btn btn--primary btn--sm" href="{p}contact.html">Send RFQ
        {arrow}
      </a>
      <button class="nav-toggle" type="button" aria-label="Toggle menu" aria-expanded="false"><span></span></button>
    </div>
  </div>
</header>'''.format(
        p=p, logo=LOGO, mail=MAIL, arrow=ARROW,
        home=nav("index.html", "Home", "home"),
        products=products_html,
        manufacturers=nav("manufacturers.html", "Manufacturers", "brands"),
        bom=nav("bom-service.html", "BOM Sourcing", "bom"),
        insights=nav("blog.html", "Insights", "insights"),
        about=nav("about.html", "About", "about"),
        contact=nav("contact.html", "Contact", "contact"),
    )


def footer(p):
    return '''<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand">
        <a class="logo" href="{p}index.html" aria-label="OPOYON — home">
          {logo}
          <span class="logo-word"><svg class="logo-type" viewBox="0 0 604 100" fill="none" aria-hidden="true"><g stroke="currentColor" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"><circle cx="50" cy="50" r="42"/><path d="M128 92V8h32a22 22 0 0 1 0 44h-32"/><circle cx="260" cy="50" r="42"/><path d="M338 8l24 36 24-36M362 44v48"/><circle cx="464" cy="50" r="42"/><path d="M542 92V8l54 84V8"/></g></svg><span>ELECTRONICS</span></span>
        </a>
        <p>Shenzhen Opoyon Electronics Co., Ltd. — a stocking distributor of active and passive components, supplying OEM, ODM and EMS teams with production and hard-to-find parts.</p>
        <div class="footer-contact">
          <a href="mailto:sylvan@opoyon-tech.com">{mail} sylvan@opoyon-tech.com</a>
          <a href="tel:+8618028788367">{phone} +86 180 2878 8367</a>
          <a href="{p}contact.html">{pin} 21st Floor, Phase II, Excellence Times Square,<br>Yitian Road, Futian District, Shenzhen,<br>Guangdong Province</a>
        </div>
      </div>
      <div class="footer-col">
        <h4>Products</h4>
        <ul>
          <li><a href="{p}products.html#semiconductors">Semiconductors &amp; ICs</a></li>
          <li><a href="{p}products.html#connectors">Connectors</a></li>
          <li><a href="{p}products.html#passives">Passive components</a></li>
          <li><a href="{p}bom-service.html">BOM sourcing &amp; kitting</a></li>
          <li><a href="{p}products.html#obsolete">Obsolete &amp; EOL parts</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Company</h4>
        <ul>
          <li><a href="{p}about.html">About OPOYON</a></li>
          <li><a href="{p}about.html#quality">Quality control</a></li>
          <li><a href="{p}about.html#customers">Customer base</a></li>
          <li><a href="{p}contact.html">Contact us</a></li>
          <li><a href="{p}contact.html">Request a quote</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Resources</h4>
        <ul>
          <li><a href="{p}blog.html">Insights &amp; guides</a></li>
          <li><a href="{p}bom-service.html#faq">Shipping &amp; delivery</a></li>
          <li><a href="{p}bom-service.html#faq">Payment terms</a></li>
          <li><a href="{p}bom-service.html#faq">Returns &amp; warranty</a></li>
          <li><a href="{p}bom-service.html#faq">BOM file formats</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="footer-legal">
        <span>© <span data-year>2026</span> Shenzhen Opoyon Electronics Co., Ltd. All rights reserved. · <a href="{p}policies.html">Privacy &amp; policies</a></span>
        <span class="icp"><a href="https://beian.miit.gov.cn/#/Integrated/index" target="_blank" rel="noopener noreferrer">粤ICP备19118303号</a></span>
      </div>
      <div class="footer-pay">
        <span>T/T</span><span>PayPal</span><span>Western Union</span><span>DHL</span><span>FedEx</span><span>UPS</span>
      </div>
    </div>
  </div>
</footer>
<script src="{p}assets/js/track.js" defer></script>'''.format(p=p, logo=LOGO, mail=MAIL, wa=WA, phone=PHONE, pin=PIN)


ARTICLES = [
    {
        "slug": "obsolete-eol-components",
        "cat": "Sourcing",
        "date": "2026-11-12",
        "title": "EOL Parts: Replace Without a Redesign",
        "desc": "Four routes out of end-of-life, in the order worth trying, plus what to send a supplier so the reply is a part number rather than a shrug.",
        "body": """
<p>Every component has a retirement date. The problem is that the notice usually arrives eighteen months into a three-year build, when the design is frozen and nobody wants to hear the word &ldquo;redesign&rdquo;.</p>

<p>There are four ways out of an obsolete part. They are not equal, and the order matters: each one costs more and takes longer than the one before it.</p>

<h2>First, read the notice properly</h2>

<p>End-of-life rarely arrives as a single email. There are three documents worth knowing:</p>

<ul>
  <li><strong>PCN</strong> (Product Change Notification) — the manufacturer is changing something: a die revision, a fab, a package material, a test site. The part still exists, but it may not behave identically.</li>
  <li><strong>PDN</strong> (Product Discontinuation Notice) — the part is going away. This document carries the two dates that matter: the <em>last order date</em> for a last-time-buy, and the <em>last ship date</em>.</li>
  <li><strong>Last-time-buy (LTB)</strong> — the window in which you can still place a final order. Miss it and your only remaining supply is whatever is already in the channel.</li>
</ul>

<blockquote>A PCN is not an EOL. Plenty of buyers panic at a PCN and buy three years of stock they did not need. Read which one you actually received before you commit capital.</blockquote>

<h2>The four paths, in order</h2>

<h3>1. Remaining authorised stock</h3>

<p>The cheapest answer and always the first one to check. When a part goes EOL, distributors and manufacturers hold residual inventory for months or years afterwards. Ask for quantity available, date codes and the original packaging. This is the only path that gives you the identical part number with no engineering risk.</p>

<h3>2. Equivalent grade from the same manufacturer</h3>

<p>Most families ship in several temperature grades, tolerance bands or package variants. A part specified for −40 to +85&nbsp;&deg;C is often available in a −40 to +105&nbsp;&deg;C version of the same die. Moving to a <em>higher</em> grade is usually safe; moving to a lower one is not.</p>

<p>Check these four lines in the datasheet before you accept a grade change: operating temperature, electrical limits (especially absolute maximum ratings), package and thermal resistance, and qualification status for your end market.</p>

<h3>3. Pin-compatible alternate from a second source</h3>

<p>This is where most sourcing time is spent and where most mistakes are made. &ldquo;Pin-compatible&rdquo; describes the package, not the part. Two devices can share a footprint and differ in quiescent current, output tolerance, start-up behaviour, ESD rating or latch-up immunity.</p>

<p>Ask the supplier for a line-by-line comparison against your original datasheet, not a claim of compatibility. If nobody will produce that document, the alternate is not qualified — it is a guess.</p>

<h3>4. Redesign</h3>

<p>The honest last resort. It costs engineering time, a new layout pass, re-qualification and often a new certification. It is also sometimes the only correct answer, particularly for parts on long-life products where the current substitute has its own EOL coming.</p>

<h2>The trap: same marking, different silicon</h2>

<p>When a part is scarce, the market fills with material that looks right. Re-marked parts carry the original logo and date code but a different die inside, often a lower-grade device from the same family or a copy from another fab. On a bench test it may work. In the field at temperature, it will not.</p>

<p>That is why the second path (same manufacturer, different grade) is safer than the third: you are changing a documented parameter, not gambling on an undocumented one.</p>

<h2>What to send a supplier</h2>

<p>A request that gets a useful answer in one round contains five things:</p>

<ol>
  <li>The exact manufacturer part number, including any suffix</li>
  <li>The quantity you need and the date you need it by</li>
  <li>Whether alternates are acceptable — and if so, which parameters are non-negotiable</li>
  <li>The application and the environment (temperature, vibration, safety class)</li>
  <li>The datasheet revision you designed against</li>
</ol>

<p>With those five, a distributor can tell you in a day whether the part is findable, what it will cost, and whether the alternate is a swap or a project.</p>

<h2>Which path fits which situation</h2>

<table>
  <thead><tr><th>Your situation</th><th>First move</th><th>Typical lead time</th></tr></thead>
  <tbody>
    <tr><td>Small build, part just went EOL</td><td>Hunt remaining authorised stock</td><td>Days</td></tr>
    <tr><td>Production running, 6+ months of build left</td><td>Grade change or qualified second source</td><td>2&ndash;6 weeks</td></tr>
    <tr><td>Product life longer than the substitute&rsquo;s life</td><td>LTB plus planned redesign</td><td>3&ndash;9 months</td></tr>
    <tr><td>Safety or certification critical</td><td>Redesign with the original maker&rsquo;s roadmap</td><td>Full qualification cycle</td></tr>
  </tbody>
</table>

<p>If you are holding an EOL list right now, <a href="../contact.html">send it over</a> — we will tell you which lines are findable, which have a legitimate alternate, and which ones you should start redesigning today rather than next quarter.</p>
""",
    },
    {
        "slug": "how-to-prepare-bom-for-quotation",
        "cat": "Sourcing",
        "date": "2026-11-08",
        "title": "Prepare a BOM That Gets Quoted in a Day",
        "desc": "Most BOM quotes are slow for one reason: three columns are missing. The nine fields that earn a usable answer first time, and errors that cost a week.",
        "body": """
<p>A buyer sends a bill of materials on Monday and gets a price on Thursday. Another sends one on Monday and has a number by Tuesday morning. The difference is almost never the supplier&rsquo;s speed — it is the file.</p>

<p>Quoting is a matching exercise. Every column you leave out becomes a question, and every question becomes a day of round trips.</p>

<h2>The nine fields worth having</h2>

<table>
  <thead><tr><th>Field</th><th>Why the supplier needs it</th><th>Required?</th></tr></thead>
  <tbody>
    <tr><td>Line number</td><td>So both sides discuss the same row</td><td>Yes</td></tr>
    <tr><td>Manufacturer part number</td><td>The only unambiguous identifier</td><td>Yes</td></tr>
    <tr><td>Manufacturer</td><td>Same MPN exists across brands surprisingly often</td><td>Strongly</td></tr>
    <tr><td>Quantity per board</td><td>Needed to scale to the build</td><td>Yes</td></tr>
    <tr><td>Build quantity</td><td>Turns per-board counts into a real order</td><td>Yes</td></tr>
    <tr><td>Reference designators</td><td>Enables kitting and catches duplicate lines</td><td>Helpful</td></tr>
    <tr><td>Acceptable alternates</td><td>Decides whether a shortage is a problem or a footnote</td><td>Helpful</td></tr>
    <tr><td>Target price</td><td>Tells the supplier which direction to search</td><td>Optional</td></tr>
    <tr><td>Required date</td><td>Separates &ldquo;find it&rdquo; from &ldquo;find it fast&rdquo;</td><td>Yes</td></tr>
  </tbody>
</table>

<p>If your ERP export already contains these, you are done. If it does not, a five-minute edit before sending will save more than five minutes.</p>

<h2>The five mistakes that cost the most time</h2>

<h3>1. Description-only lines</h3>

<p>&ldquo;10&micro;F 25V 1206&rdquo; describes several thousand real parts with meaningfully different prices and temperature behaviour. It can be quoted, but the quote will be for whatever the supplier happens to have — which may not be what you designed.</p>

<h3>2. No build quantity</h3>

<p>A quantity per board tells nobody how much to buy. 1,000 pieces per board across 50 boards is an order; across 2 boards it is a sample request. The price break is completely different.</p>

<h3>3. Duplicate lines</h3>

<p>The same capacitor appearing under two reference designators as two separate rows doubles the apparent demand. Good suppliers merge them and tell you; busy ones do not, and you get quoted twice the quantity you need.</p>

<h3>4. Silent substitution permission</h3>

<p>If you do not say whether alternates are acceptable, the supplier has to guess. Some will quote only exact matches and come back with a high price and a long lead time. Others will quote alternates you never approved. State it explicitly: <em>exact MPN only</em>, or <em>alternates acceptable within these parameters</em>.</p>

<h3>5. No required date</h3>

<p>Lead time without a deadline is trivia. A part available in fourteen weeks is fine for a build next quarter and useless for one next month — but only you know which.</p>

<h2>What the supplier does with the file</h2>

<p>A BOM desk does five things before it sends a price back:</p>

<ol>
  <li><strong>Normalise</strong> — clean part numbers, merge duplicates, flag missing quantities</li>
  <li><strong>Check stock</strong> — what is on the shelf today, and in what packaging</li>
  <li><strong>Check channel</strong> — what is available to order, at what lead time</li>
  <li><strong>Cross-reference</strong> — for lines that are short, an alternate worth considering</li>
  <li><strong>Price</strong> — including MOQ, and marking anything that differs from your request</li>
</ol>

<p>Steps two and four are where the time goes, and both depend on knowing what you actually need. That is why the file matters more than the supplier&rsquo;s effort.</p>

<h2>File formats</h2>

<p>Excel, CSV, PDF and ERP exports all work. So does a clear photograph of a printed sheet. Password-protected files are fine if the password arrives separately. What does not work is a screenshot of a spreadsheet scrolled halfway down a page.</p>

<blockquote>One line or two hundred, the turnaround is the same. The parts that take time are the ones where the file forces a conversation.</blockquote>

<h2>A pre-send checklist</h2>

<ul>
  <li>Every line has a manufacturer part number</li>
  <li>Every line has a quantity and the build quantity is stated somewhere</li>
  <li>Duplicate rows are merged</li>
  <li>Alternate policy is written down</li>
  <li>Required date is included</li>
  <li>Destination country is mentioned (it changes freight and incoterms)</li>
</ul>

<p>Send a file that passes those six checks to <a href="../contact.html">our BOM desk</a> and the answer comes back inside a working day — with the lines we cannot fill marked clearly rather than quietly dropped.</p>
""",
    },
    {
        "slug": "mlcc-dielectric-guide",
        "cat": "Technical",
        "date": "2026-11-04",
        "title": "C0G vs X7R vs X5R: Choosing a Dielectric",
        "desc": "Two capacitors marked 100nF can differ by 70% in circuit. Dielectric classes, the DC bias effect that breaks filter maths, and when only C0G will do.",
        "body": """
<p>An MLCC datasheet headline says 100&nbsp;nF. What the capacitor actually delivers in your circuit can be 60&nbsp;nF, or 35&nbsp;nF, depending on the dielectric, the applied voltage and the temperature. This is not a defect — it is how Class 2 ceramics behave, and it is specified.</p>

<p>Buyers who treat MLCCs as a single commodity end up with filters that cut at the wrong frequency and oscillators that will not start on a cold morning.</p>

<h2>Two classes, two jobs</h2>

<p><strong>Class 1 (C0G / NP0)</strong> is a temperature-compensating dielectric. Capacitance is stable across voltage, temperature and time. Losses are low. The trade-off is density: practical values top out around 0.1&nbsp;&micro;F, and above that the parts get large and expensive.</p>

<p><strong>Class 2 (X7R, X5R, Y5V and relatives)</strong> is high-density. You get microfarads in a 0603. The price is capacitance that moves — with temperature, with applied DC voltage, with age.</p>

<table>
  <thead><tr><th>Dielectric</th><th>Class</th><th>Temperature range</th><th>Capacitance change</th><th>Typical use</th></tr></thead>
  <tbody>
    <tr><td>C0G / NP0</td><td>1</td><td>&minus;55 to +125&nbsp;&deg;C</td><td>&plusmn;30&nbsp;ppm/&deg;C</td><td>Timing, filters, snubbers, RF</td></tr>
    <tr><td>X7R</td><td>2</td><td>&minus;55 to +125&nbsp;&deg;C</td><td>&plusmn;15%</td><td>General decoupling, bulk</td></tr>
    <tr><td>X5R</td><td>2</td><td>&minus;55 to +85&nbsp;&deg;C</td><td>&plusmn;15%</td><td>Dense decoupling in consumer gear</td></tr>
    <tr><td>Y5V</td><td>2</td><td>&minus;30 to +85&nbsp;&deg;C</td><td>+22 / &minus;82%</td><td>Cheap bulk where value is not critical</td></tr>
  </tbody>
</table>

<p>Note the temperature ranges. X5R at +85&nbsp;&deg;C is at the edge of its rating; put the same part next to a power supply running at 95&nbsp;&deg;C and you have left the specification entirely.</p>

<h2>The effect nobody budgets for: DC bias</h2>

<p>Class 2 capacitance falls as the DC voltage across it rises. On a 10&nbsp;&micro;F / 6.3&nbsp;V X5R in 0805, applying 5&nbsp;V can remove more than half the capacitance. The 22&nbsp;&micro;F part you chose for a 12&nbsp;V rail might be delivering 8&nbsp;&micro;F in circuit.</p>

<p>Two consequences worth planning for:</p>

<ul>
  <li><strong>Decoupling gets thinner than the schematic suggests.</strong> If your load needs 100&nbsp;&micro;F of bulk, buy for the capacitance at operating voltage, not at zero volts.</li>
  <li><strong>Filter corners move.</strong> An RC or LC filter designed around nominal values will cut at a higher frequency than intended, because the real capacitance is lower than the one on the schematic.</li>
</ul>

<blockquote>Rule of thumb: for Class 2 ceramics, select on the capacitance measured at your operating voltage — usually shown as a curve in the manufacturer&rsquo;s datasheet, not the number in the title.</blockquote>

<h2>Voltage derating</h2>

<p>Class 2 parts are routinely derated to half their rated voltage in reliability-critical designs. A 16&nbsp;V-rated X7R on a 12&nbsp;V rail is at 75% of rating, which is aggressive for a part that also has to survive transients. 25&nbsp;V or 50&nbsp;V is the usual compromise when board space allows.</p>

<p>Class 1 parts tolerate a much higher fraction of rated voltage, but they are rarely the limiting factor in a design.</p>

<h2>When only C0G will do</h2>

<p>Use Class 1 and do not economise when the capacitor is setting a time constant or a frequency:</p>

<ul>
  <li>Crystal load capacitors — capacitance drift pulls the frequency</li>
  <li>Oscillator and PLL loop filters</li>
  <li>Precision RC filters and integrators</li>
  <li>Snubbers across switching devices — losses and stability both depend on it</li>
  <li>Sample-and-hold and reference bypass in measurement paths</li>
</ul>

<p>In these positions a 15% capacitance shift is a performance change, not a rounding error.</p>

<h2>What to write on the BOM</h2>

<p>A complete MLCC line looks like this:</p>

<p><code>100nF &plusmn;10% 50V X7R 0603</code> — dielectric, tolerance, voltage, case size and value, in that order. Add the manufacturer part number if the design is fixed. If the line only says <em>100nF 0603</em>, the supplier will choose a dielectric for you, and it may not be the one that keeps the circuit working at temperature.</p>

<p>If you are replacing an allocated or EOL ceramic, the dielectric class is the parameter to hold first. Changing value by 20% is usually survivable; changing from X7R to Y5V is not.</p>

<p>We quote <a href="../products.html#passives">MLCCs across all dielectric classes</a> with the dielectric held as a non-negotiable parameter unless you tell us otherwise.</p>
""",
    },
    {
        "slug": "counterfeit-components-checks",
        "cat": "Sourcing",
        "date": "2026-10-29",
        "title": "Seven Checks That Catch Counterfeit Parts",
        "desc": "Counterfeit parts peak exactly when supply is tight. The inspection sequence that catches re-marked and recycled material before it costs a production run.",
        "body": """
<p>Counterfeit components follow a predictable pattern: they appear when a part is hard to get. Allocation, end-of-life and price spikes all create the conditions, because the premium on a scarce part is large enough to justify a fake.</p>

<p>Most counterfeits are not sophisticated. They are recycled parts cleaned and re-marked, lower-grade devices sold as higher grade, or copies from an unauthorised fab. All three are catchable with a process — not with a promise.</p>

<h2>Why it is worth a process</h2>

<p>The failure mode is what makes counterfeits expensive. A wrong resistor burns out and you find it. A counterfeit regulator may pass incoming test, ship in a product, and fail in the field six months later at temperature — at which point you are dealing with returns, customer confidence and a recall rather than a credit note.</p>

<h2>The seven checks</h2>

<h3>1. Marking and laser etch</h3>

<p>Compare the font, depth and alignment of the marking against a known-good sample from the same era. Re-marked parts usually show inconsistent laser depth, slightly wrong character shapes, or a marking that sits at an odd angle. Look under magnification, not at arm&rsquo;s length.</p>

<h3>2. Date code logic</h3>

<p>The date code must be internally consistent and plausible. A part made in week 47 of last year cannot be in a reel sealed two years earlier. Mixed date codes within a single reel are a strong signal of repackaging.</p>

<h3>3. Package and reel integrity</h3>

<p>Check the carrier tape pocket dimensions, the cover tape peel strength and the reel label against the manufacturer&rsquo;s format. Recycled parts often show residue, slightly deformed pockets, or tape that has been re-sealed.</p>

<h3>4. Moisture barrier bag and desiccant</h3>

<p>An unopened MSL-rated bag has a humidity indicator card and desiccant in a defined condition. Rebagged material usually gives this away: wrong bag format, no vacuum, or an indicator card that is already pink.</p>

<h3>5. X-ray or die inspection</h3>

<p>For high-value or high-risk lines, imaging shows die size, bond wire count and lead frame geometry. A die that is visibly smaller than the reference is a different device regardless of what the lid says. Decapsulation settles it definitively when the value justifies destructive testing.</p>

<h3>6. Electrical curve trace</h3>

<p>Parametric testing against the datasheet catches lower-grade devices sold as higher grade: a wider tolerance band, a lower voltage rating, a slower switching time. Sample-test the parameters that matter for your application rather than only checking that the part works.</p>

<h3>7. Traceability to an authorised channel</h3>

<p>The strongest check of all is documentary. Can the supplier name the channel the material came through, show the original purchase record, and state the country of origin? Material without a traceable path is not necessarily counterfeit, but it is unverified — and unverified is a risk you are accepting, not one you have eliminated.</p>

<h2>What an inspection record should contain</h2>

<table>
  <thead><tr><th>Record</th><th>What it proves</th></tr></thead>
  <tbody>
    <tr><td>Photographs of reel, label and marking</td><td>What was actually shipped</td></tr>
    <tr><td>Date code and lot number</td><td>Consistency and age</td></tr>
    <tr><td>Parametric test data</td><td>The part behaves like the datasheet says</td></tr>
    <tr><td>Country of origin</td><td>Where it was made, for compliance and duty</td></tr>
    <tr><td>Channel record</td><td>How it reached the supplier</td></tr>
  </tbody>
</table>

<p>Ask for these before the order, not after. A supplier who cannot produce them on request will not produce them under pressure either.</p>

<h2>Questions that reveal a supplier quickly</h2>

<ul>
  <li>What date codes are you offering, and can you photograph the reel labels?</li>
  <li>Is this from authorised stock, excess inventory, or the open market?</li>
  <li>Can you supply a certificate of conformance with the shipment?</li>
  <li>What happens if incoming inspection rejects the lot?</li>
</ul>

<p>Supplier answers to those four questions separate a distributor from a broker faster than any audit.</p>

<h2>What we do on every inbound lot</h2>

<p>Visual and marking inspection on 100% of lots, packing and date-code verification against the manufacturer&rsquo;s records, parametric testing on samples, and photographs archived against the shipment. Non-conforming material is quarantined and returned — it does not go back into stock to become somebody else&rsquo;s problem.</p>

<p>Our <a href="../about.html#quality">inspection process is documented here</a>. If you are qualifying a new supplier, compare their answers against that list.</p>
""",
    },
    {
        "slug": "connector-cross-reference",
        "cat": "Technical",
        "date": "2026-10-24",
        "title": "Cross-Reference a Connector Correctly",
        "desc": "Headers fit, the mating half does not. The eight parameters that define a connector pair, and how to specify them so the second order arrives correct.",
        "body": """
<p>A connector is never one part. It is a pair, sometimes a trio, and the failure mode is always the same: the board side arrives, the cable side does not fit, and the build waits while somebody works out which of the eight parameters was wrong.</p>

<p>Unlike most components, a connector cannot be evaluated on its own. It has to be evaluated with whatever plugs into it.</p>

<h2>The eight parameters that define a pair</h2>

<table>
  <thead><tr><th>Parameter</th><th>Why it breaks builds</th></tr></thead>
  <tbody>
    <tr><td>Pitch</td><td>0.5 vs 1.0 mm looks similar in a photo and is completely incompatible</td></tr>
    <tr><td>Positions</td><td>Off-by-one is the most common ordering error after pitch</td></tr>
    <tr><td>Row count</td><td>Single row and dual row share a family name but not a footprint</td></tr>
    <tr><td>Mounting type</td><td>SMT vs through-hole changes the assembly process, not just the footprint</td></tr>
    <tr><td>Mating height / stack height</td><td>Board-to-board pairs are specified as a mated dimension, not per part</td></tr>
    <tr><td>Plating</td><td>Tin and gold are not interchangeable for mating cycles or contact resistance</td></tr>
    <tr><td>Current rating</td><td>Derates with positions and ambient temperature, not a single number</td></tr>
    <tr><td>Keying / polarisation</td><td>Determines whether the pair can be mated the wrong way round</td></tr>
  </tbody>
</table>

<h2>The board-to-board trap</h2>

<p>Board-to-board connectors are specified as a <em>stack height</em> — the distance between the two boards once mated. The header and the receptacle are each half of that dimension, and mixing a header from one stack height with a receptacle from another gives you a pair that either will not mate or mates at the wrong distance.</p>

<p>Order them as a pair, from the same series, and state the mated height explicitly on the BOM. This single habit prevents most of the connector problems we see.</p>

<h2>Plating is not cosmetic</h2>

<ul>
  <li><strong>Tin</strong> — inexpensive, fine for a low number of mating cycles, prone to fretting corrosion in vibration. Standard for internal, one-time connections.</li>
  <li><strong>Gold over nickel</strong> — lower and more stable contact resistance, many more mating cycles, required for low-level signals and high-reliability joints. Thin gold (&ldquo;gold flash&rdquo;) is not the same as 0.76&nbsp;&micro;m and is often specified ambiguously.</li>
  <li><strong>Selective plating</strong> — gold on the contact area, tin on the solder tail. Common and correct; make sure the drawing says which is which.</li>
</ul>

<p>If a datasheet says only &ldquo;gold plated&rdquo; without a thickness, the thickness is the parameter you are about to be surprised by.</p>

<h2>Current rating is a starting point, not a limit</h2>

<p>A connector rated 3&nbsp;A per contact at 25&nbsp;&deg;C will not carry 3&nbsp;A on every contact simultaneously at 70&nbsp;&deg;C in a sealed enclosure. Ratings derate for:</p>

<ul>
  <li>Number of simultaneously loaded contacts</li>
  <li>Ambient temperature</li>
  <li>Wire gauge and bundle</li>
  <li>Altitude and enclosure</li>
</ul>

<p>For power connectors, ask for the derating curve rather than the headline number.</p>

<h2>How to specify a connector on a BOM</h2>

<p>A line that cannot be misread:</p>

<p><code>Wire-to-board header, 2.00 mm pitch, 1x8, SMT, vertical, tin, 2A/contact — MPN &hellip;</code></p>

<p>And a separate line, or an explicit note, for the mating housing and crimp terminals. They almost never share a part number with the header, and they are the half that gets forgotten.</p>

<blockquote>If your BOM has a connector line but no mating-part line, the build has a hidden dependency. Fix it on paper before it becomes a shortage.</blockquote>

<h2>Cross-referencing to a second source</h2>

<p>When a connector series is allocated or discontinued, a cross-reference has to match the eight parameters above and the footprint. Pitch and positions are the easy part; mounting pegs, retention features and tolerance to the mating half are where a &ldquo;compatible&rdquo; part turns out not to be.</p>

<p>Ask for a dimensional drawing overlay against your original, not a verbal assurance. And check the mating cycles and plating thickness, because a part that fits but wears out in twenty cycles is not an equivalent.</p>

<p>We quote <a href="../products.html#connectors">connectors with the mating half cross-checked</a> — tell us the pair, not just the one side, and the quote will include both.</p>
""",
    },
    {
        "slug": "allocation-long-lead-times",
        "cat": "Sourcing",
        "date": "2026-10-18",
        "title": "Allocation and Long Lead Times, Explained",
        "desc": "When a part goes on allocation, hoping is not a strategy. Five levers that change your position, ranked by cost, and one move that usually makes it worse.",
        "body": """
<p>Allocation is rarely announced. Lead times stretch from eight weeks to twenty-six, distributors stop quoting firm dates, and the part still appears in stock at prices that suggest somebody knows something you do not.</p>

<p>There are five things a buyer can actually do about it. They differ enormously in cost, and they should be used in order.</p>

<h2>Why allocation happens</h2>

<p>Almost always the same three causes:</p>

<ul>
  <li><strong>Capacity moved elsewhere.</strong> A fab reallocates lines to a higher-margin product, and the low-margin part gets the leftover capacity.</li>
  <li><strong>Demand spike.</strong> One large customer doubles an order and the channel empties in a fortnight.</li>
  <li><strong>Yield or material problem.</strong> A substrate, a package or a test capacity constraint reduces output without any announcement.</li>
</ul>

<p>None of these are about your relationship with your supplier. That matters, because it tells you which levers work.</p>

<h2>The five levers, cheapest first</h2>

<h3>1. Extend your visibility</h3>

<p>The cheapest lever costs nothing: know what is coming before it is urgent. Track lead times on your top twenty parts monthly. A part moving from 8 to 12 weeks is information; the same part at 26 weeks is a crisis. The difference is four weeks of warning you spent on a spreadsheet.</p>

<h3>2. Buy the buffer, consciously</h3>

<p>Safety stock is not waste — it is an option you are buying on continued supply. Size it against your real replenishment risk: lead time variability × usage, not a round number. Then put it on the balance sheet honestly instead of discovering it as an emergency premium later.</p>

<h3>3. Qualify a second source before you need it</h3>

<p>Qualification takes weeks and costs engineering time. Doing it during a shortage means doing it at the worst possible moment, under pressure, on a part nobody can supply samples of. Pick the parts where a single source would stop the line, and qualify an alternate while everything is calm.</p>

<h3>4. Design margin</h3>

<p>Designs that tolerate a wider parameter range are resilient by construction. A regulator specified with headroom, a capacitor with a generous voltage rating, a microcontroller with flash to spare — each of these turns a substitution decision from an engineering project into a BOM note.</p>

<h3>5. Last-time-buy</h3>

<p>The expensive lever. Buying years of stock ties up cash, consumes shelf space, and carries the risk that the design changes before the stock is used. It is nevertheless the correct answer when a part is genuinely ending and no qualified alternate exists.</p>

<h2>The move that usually makes it worse</h2>

<p>Buying from an unknown source at a premium because it is the only stock available. Allocation is precisely when counterfeit and re-marked material enters the channel, because the price premium justifies the effort.</p>

<blockquote>A shortage costs you a delay. Counterfeit material costs you a delay, a recall and a customer. They are not the same risk, and the second one is usually avoidable.</blockquote>

<p>If you must buy outside your normal channel, inspect it: marking, date code, packaging, and a parametric check before it goes on the line. That sequence is described in <a href="counterfeit-components-checks.html">our inspection guide</a>.</p>

<h2>Comparing the levers</h2>

<table>
  <thead><tr><th>Lever</th><th>Cost</th><th>Lead time to take effect</th><th>Best used when</th></tr></thead>
  <tbody>
    <tr><td>Extend visibility</td><td>Time only</td><td>Immediate</td><td>Always</td></tr>
    <tr><td>Buffer stock</td><td>Working capital</td><td>Immediate</td><td>Lead time variability is rising</td></tr>
    <tr><td>Second source</td><td>Engineering time</td><td>4&ndash;12 weeks</td><td>Before the shortage</td></tr>
    <tr><td>Design margin</td><td>Design effort</td><td>Next revision</td><td>New designs</td></tr>
    <tr><td>Last-time-buy</td><td>Cash and shelf space</td><td>Days, if within the window</td><td>Confirmed EOL, no alternate</td></tr>
  </tbody>
</table>

<h2>What a supplier can do that you cannot</h2>

<p>A distributor with an established channel can see stock that never appears on a public search: excess inventory inside another manufacturer&rsquo;s supply chain, stock held by a contract manufacturer for a cancelled programme, material in a franchised channel that is not listed online.</p>

<p>That visibility is time-limited — it exists in the window between a shortage appearing and the market clearing. Which is why the useful question is not &ldquo;what is your price&rdquo; but &ldquo;what can you see that I cannot&rdquo;.</p>

<p>If you are managing an allocation problem now, <a href="../contact.html">send us the affected lines</a>. We will tell you what exists, what it costs, and what we would do in your position — including when the answer is to redesign rather than chase stock.</p>
""",
    },
    {
        "slug": "tantalum-vs-polymer",
        "cat": "Technical",
        "date": "2026-10-11",
        "title": "Tantalum, Polymer or Aluminum: Which Cap?",
        "desc": "Three families that look interchangeable on a schematic and behave nothing alike in a power path. ESR, ripple current and derating compared, with limits.",
        "body": """
<p>On a schematic, a 100&nbsp;&micro;F capacitor is a 100&nbsp;&micro;F capacitor. On a board, the three families that carry that value — manganese-dioxide tantalum, polymer tantalum and aluminum electrolytic — differ in ESR by an order of magnitude, in failure mode by more than that, and in derating rules entirely.</p>

<p>Choosing between them is mostly about two questions: how much ripple current must this part carry, and what happens if it fails.</p>

<h2>ESR is the parameter that decides</h2>

<p>Equivalent series resistance turns ripple current into heat inside the capacitor. A part with high ESR in a switching supply runs hot, ages faster, and can enter thermal runaway. This is the mechanism behind most capacitor failures in power designs, and it is why low-ESR parts exist.</p>

<p>Ripple current rating is quoted at a specific frequency and temperature (often 100&nbsp;kHz at 85 or 105&nbsp;&deg;C). At the switching frequency of a modern converter, the rating in the datasheet is the number that matters — not the capacitance.</p>

<h2>The three families compared</h2>

<table>
  <thead><tr><th></th><th>MnO&#8322; tantalum</th><th>Polymer tantalum</th><th>Aluminum electrolytic</th></tr></thead>
  <tbody>
    <tr><td>ESR</td><td>Medium</td><td>Very low</td><td>High to medium</td></tr>
    <tr><td>Ripple capability</td><td>Moderate</td><td>High</td><td>High (large case)</td></tr>
    <tr><td>Voltage derating</td><td>50% typical, 3:1 for surge</td><td>20% is common</td><td>80% typical</td></tr>
    <tr><td>Failure mode</td><td>Can short and ignite</td><td>Benign, high resistance</td><td>Dries out, capacitance falls</td></tr>
    <tr><td>Capacitance density</td><td>Good</td><td>Good</td><td>Excellent per unit cost</td></tr>
    <tr><td>Lifetime limit</td><td>No wear-out mechanism</td><td>No wear-out mechanism</td><td>Electrolyte evaporation</td></tr>
    <tr><td>Relative cost</td><td>Moderate</td><td>High</td><td>Low</td></tr>
  </tbody>
</table>

<h2>Derating rules are not optional</h2>

<p>MnO&#8322; tantalum has a reputation for catching fire, and the reputation is earned when the derating rule is ignored. The convention is to operate at no more than 50% of rated voltage, and to derate further where the circuit can present a surge — a hot-plug connector, a supply that ramps fast, a low-impedance source.</p>

<p>Polymer tantalum tolerates 80% of rating in most designs because its failure mode is a gradual increase in resistance rather than a short. That is the real reason it costs more: you are buying a safer failure, not just a lower ESR.</p>

<p>Aluminum electrolytics are usually operated at 80% of rating, with the additional constraint of lifetime. Every 10&nbsp;&deg;C reduction in operating temperature roughly doubles the expected life, so placement matters as much as the part number.</p>

<blockquote>If your design puts a MnO&#8322; tantalum at 80% of rated voltage next to a hot regulator, you have not chosen a capacitor — you have scheduled a failure.</blockquote>

<h2>When polymer is worth the premium</h2>

<ul>
  <li>Output filtering on high-frequency switching converters, where ESR dominates ripple</li>
  <li>Point-of-load decoupling where board space is tight and ripple is high</li>
  <li>Any design where a short-circuit failure would be dangerous or expensive to service</li>
  <li>Low-temperature operation, where aluminum electrolyte performance degrades</li>
</ul>

<h2>When aluminum still wins</h2>

<ul>
  <li>Bulk capacitance at low cost, where ESR is not the constraint</li>
  <li>Mains-side filtering and hold-up, where physical size is available</li>
  <li>Applications where the 105&nbsp;&deg;C lifetime derating is understood and designed for</li>
</ul>

<h2>Reading the datasheet properly</h2>

<p>Three numbers decide whether a capacitor will survive in your circuit, and only one of them is on the first page:</p>

<ol>
  <li><strong>ESR at 100&nbsp;kHz</strong>, at the temperature you will actually run at</li>
  <li><strong>Ripple current rating</strong>, with its frequency and temperature conditions</li>
  <li><strong>Voltage derating</strong> the manufacturer expects, which is often a separate application note rather than the datasheet</li>
</ol>

<p>If a datasheet quotes ripple current without a frequency, it is quoting a number that does not apply to a switching converter.</p>

<h2>What to put on the BOM</h2>

<p>Value, voltage, ESR limit, case size and family: <code>100&micro;F 25V polymer tantalum, ESR &lt; 25m&Omega;, D case</code>. Without the ESR limit, a substitution with the same capacitance and voltage can put you back to a high-ESR part and undo the reason you chose polymer in the first place.</p>

<p>When we quote a substitution on a power-path capacitor, the ESR and ripple rating are held as non-negotiable unless you tell us the part is not in a ripple path. <a href="../contact.html">Send the circuit context with the line</a> and the alternate will be the right one.</p>
""",
    },
    {
        "slug": "stm32-part-number-decoder",
        "cat": "Technical",
        "date": "2026-10-03",
        "title": "How to Read an STM32 Part Number",
        "desc": "STM32F103C8T6 is not one part. It is a family, a pin count, a flash size, a package and a temperature grade packed into five characters. Decoded here.",
        "body": """
<p>An STM32 order code is a compressed specification. Five or six characters carry the core, the pin count, the flash size, the package and the temperature range — and a single wrong character gets you a reel of parts that do not fit the footprint or do not survive the operating environment.</p>

<p>Take the most common one in the field: <code>STM32F103C8T6</code>.</p>

<h2>Decoding STM32F103C8T6</h2>

<table>
  <thead><tr><th>Segment</th><th>Value</th><th>Meaning</th></tr></thead>
  <tbody>
    <tr><td>STM32</td><td>—</td><td>ST 32-bit MCU family</td></tr>
    <tr><td>F</td><td>F</td><td>Mainstream / high-performance line (F0, F1, F3, F4, F7)</td></tr>
    <tr><td>103</td><td>F103</td><td>Sub-family within F1 (also F100, F101, F102, F105, F107)</td></tr>
    <tr><td>C</td><td>48 pins</td><td>Pin count: T=36, C=48, R=64, V=100, Z=144, I=176, B=208</td></tr>
    <tr><td>8</td><td>64 KB</td><td>Flash: 4=16K, 6=32K, 8=64K, B=128K, C=256K, D=384K, E=512K, G=1M</td></tr>
    <tr><td>T</td><td>LQFP</td><td>Package: T=LQFP, H=BGA, U=QFN/UFQFPN, Y=WLCSP</td></tr>
    <tr><td>6</td><td>&minus;40 to +85&nbsp;&deg;C</td><td>Temperature grade: 6=industrial 85&nbsp;&deg;C, 7=industrial 105&nbsp;&deg;C</td></tr>
  </tbody>
</table>

<p>So STM32F103C8T6 is a Cortex-M3, 48-pin LQFP, 64&nbsp;KB flash, industrial temperature part. Change the C to an R and you have 64 pins in a different footprint. Change the 8 to a B and you have double the flash at a different price. Change the 6 to a 7 and you have a wider temperature range that costs more.</p>

<h2>The three substitutions that hurt most</h2>

<h3>1. Temperature grade</h3>

<p>The <code>6</code> and <code>7</code> suffix are visually almost identical on a label and completely different in the field. A 6-grade part in an enclosure that reaches 95&nbsp;&deg;C is outside its specification, and the failures will look like software bugs for a month before anybody checks the order code.</p>

<h3>2. Package</h3>

<p>LQFP and UFQFPN in the same pin count are different footprints. So are LQFP and TFBGA. A &ldquo;same pin count&rdquo; substitution is not a footprint substitution, and there is no rework that fixes a land pattern.</p>

<h3>3. Flash size</h3>

<p>Buying the smaller flash variant to save cost works until firmware outgrows it, which usually happens one revision after the order is placed. Buying the larger variant for headroom is a legitimate engineering decision — just make sure the linker script and the part number change together.</p>

<h2>What the suffix after the temperature grade means</h2>

<p>Parts often carry additional characters for packaging and options: tray versus tape-and-reel, ST&rsquo;s internal option codes, and in some families a &ldquo;TR&rdquo; or similar packaging suffix. These do not change the silicon but do change the price, the MOQ and whether the part can go on an automated line.</p>

<p>If your assembly house loads from reels, the tray and reel variants are not interchangeable in practice even though they are the same device.</p>

<h2>Applying this to other STM32 families</h2>

<p>The structure holds across the range, with different letter tables:</p>

<ul>
  <li><strong>STM32L4 / L0 / U5</strong> — low power lines; the digit groups map to flash and package in the same pattern</li>
  <li><strong>STM32G0 / G4</strong> — newer mainstream; pin-count letters follow the same convention</li>
  <li><strong>STM32H7</strong> — high performance, often with an extra character for core variant and speed grade</li>
</ul>

<p>Do not assume the letters mean the same thing across families without checking the ordering-information page of that family&rsquo;s datasheet. ST publishes it as a table for exactly this reason.</p>

<h2>How to write it on a BOM</h2>

<p>The full order code, nothing abbreviated, and the package stated separately if your assembly house depends on it:</p>

<p><code>STM32F103C8T6 — LQFP-48 — tape &amp; reel — 5,000 pcs</code></p>

<p>If the design tolerates a substitute, say which characters are flexible. &ldquo;Flash 64K or larger, same package and temperature grade&rdquo; is a specification a supplier can act on. &ldquo;STM32F103 compatible&rdquo; is not.</p>

<blockquote>The most expensive BOM line is the one that was abbreviated. Two extra characters cost nothing to type and prevent a reel of parts nobody can use.</blockquote>

<p>We quote <a href="../products.html#semiconductors">STM32 and the wider MCU range</a> against the exact order code — including the packaging suffix, because that is where the surprises live.</p>
""",
    },
    {
        "slug": "bom-kitting-service",
        "cat": "Sourcing",
        "date": "2026-09-26",
        "title": "What BOM Kitting Is, and When It Pays Off",
        "desc": "Kitting turns a 200-line BOM into 200 labelled bags matched to your assembly. When it saves money, when it only adds handling, and how to price it.",
        "body": """
<p>A bill of materials with two hundred lines means two hundred opportunities to be short. Not short in aggregate — short on one line, at the point of assembly, with the board half populated and the line stopped.</p>

<p>Kitting is the practice of supplying those two hundred lines as a matched set, labelled by reference designator, so that assembly receives kits rather than cartons.</p>

<h2>Three models, and what differs</h2>

<table>
  <thead><tr><th>Model</th><th>You buy</th><th>Who owns the inventory risk</th></tr></thead>
  <tbody>
    <tr><td>Full BOM supply</td><td>Every line from one supplier, delivered as a kit</td><td>Supplier, until delivery</td></tr>
    <tr><td>Kitting from your stock</td><td>Only the missing lines, kitted with your existing stock</td><td>You, for the parts you already hold</td></tr>
    <tr><td>Consignment</td><td>Supplier holds stock and releases against your schedule</td><td>Shared, defined by the agreement</td></tr>
  </tbody>
</table>

<p>For most OEM and EMS buyers the first model is the one that changes the day-to-day experience, because it removes the job of reconciling eight deliveries against one BOM.</p>

<h2>The real value is not convenience</h2>

<p>Kitting transfers a specific risk: the risk that a kit is incomplete. When one supplier ships the whole BOM, a missing line is their problem to find before the box closes, not yours to discover at the assembly station.</p>

<p>That shift matters most on the cheap lines. A 0.1&nbsp;&micro;F capacitor costs almost nothing and can stop a build as effectively as a &micro;controller. When it comes from three suppliers, nobody notices it is missing until it is.</p>

<blockquote>A stopped line costs more per hour than most BOM lines cost per hundred pieces. That asymmetry is the entire economic argument for kitting.</blockquote>

<h2>What a good kit looks like</h2>

<ul>
  <li><strong>Bagged by designator</strong> — the label says <code>R14, R15, R22</code>, not &ldquo;resistors, assorted&rdquo;</li>
  <li><strong>Quantity per bag matching the build quantity</strong>, with a small overage on hand-placed parts</li>
  <li><strong>Labels carrying MPN, value, date code and quantity</strong>, readable at the bench</li>
  <li><strong>A packing list structured by line number</strong>, so receiving can reconcile in minutes</li>
  <li><strong>Moisture-sensitive parts in their original barrier bags</strong> with indicators intact</li>
  <li><strong>Reels intact</strong> for anything the placement machine will load — never cut down without asking</li>
</ul>

<p>Ask to see a sample kit before committing to a production run. It tells you more about a supplier&rsquo;s process than any quality certificate.</p>

<h2>When kitting is not worth it</h2>

<p>Three cases where it adds cost without adding much:</p>

<ol>
  <li><strong>You are the assembly house.</strong> If the parts land in your own warehouse and you kit internally, buying pre-kitted adds a handling layer you already perform.</li>
  <li><strong>Very high volume, very few lines.</strong> A ten-line BOM ordered in production reels does not need bagging; the reels are the kit.</li>
  <li><strong>Long-running products with stable supply.</strong> Scheduled releases from a single warehouse already give you the reconciliation benefit.</li>
</ol>

<p>Kitting earns its fee where the BOM is broad, the build is irregular, and the cost of a stopped line is high — which describes most prototype-to-production transitions and most OEM builds in the low thousands.</p>

<h2>What to ask before you buy kitting</h2>

<ul>
  <li>Are parts bagged per designator, or per line?</li>
  <li>What happens if a line is short at the time of kitting — do you ship a partial kit or hold it?</li>
  <li>Can you hold the kit and release against a schedule?</li>
  <li>How is the packing list structured, and can it be imported into our ERP?</li>
  <li>What is the overage policy on hand-placed parts?</li>
</ul>

<p>The second question is the important one. A supplier who ships a partial kit without telling you has not transferred the risk at all — they have moved it back to your assembly station with extra steps.</p>

<h2>How it works with us</h2>

<p>Send the BOM; we return one quote covering every line we can fill, mark the ones we cannot, and kit the approved set by reference designator with a packing list you can hand straight to the line. <a href="../bom-service.html">The process is described here</a>, and if you want to see the physical output first, <a href="../contact.html">ask for a sample kit</a> on a small build.</p>
""",
    },
    {
        "slug": "sourcing-from-china-checklist",
        "cat": "Sourcing",
        "date": "2026-09-18",
        "title": "Sourcing from China: A Due-Diligence List",
        "desc": "Supplier types, eight checks to run before the first payment, and the payment and shipping terms that protect you when an order goes wrong.",
        "body": """
<p>China is the largest source of electronic components in the world and also the largest source of counterfeit ones. Both statements are true at once, which is why the first order deserves more diligence than the tenth.</p>

<p>This is not a list of reasons to be suspicious. It is a list of things that are cheap to check and expensive to skip.</p>

<h2>Know which type of supplier you are talking to</h2>

<table>
  <thead><tr><th>Type</th><th>What they are</th><th>What you are buying</th></tr></thead>
  <tbody>
    <tr><td>Authorised distributor</td><td>Appointed by manufacturers, holds franchise</td><td>Traceability and warranty</td></tr>
    <tr><td>Independent distributor</td><td>Buys and resells from the open market</td><td>Availability, and their inspection quality</td></tr>
    <tr><td>Trading company</td><td>Sources on request, may not hold stock</td><td>Their network and their vetting</td></tr>
    <tr><td>Marketplace seller</td><td>Any of the above, on a platform</td><td>Platform dispute process, if you use it</td></tr>
    <tr><td>Manufacturer</td><td>Actually makes the part</td><td>Direct pricing at volume</td></tr>
  </tbody>
</table>

<p>The mistake is not choosing one of these. It is assuming you are talking to one when you are talking to another. Ask directly: <em>are you authorised for this brand, and can you show the channel the material comes through?</em></p>

<h2>Eight checks before the first payment</h2>

<ol>
  <li><strong>Business licence and legal entity name.</strong> The company name on the licence should match the name on the bank account. A mismatch is the single strongest warning sign there is.</li>
  <li><strong>Years in operation and registered capital.</strong> Publicly available, and a useful sanity check on a company that claims to have been supplying the industry for fifteen years.</li>
  <li><strong>Bank account name equals company name.</strong> Never pay a personal account for a company order, regardless of the explanation.</li>
  <li><strong>Address.</strong> An office address and a warehouse address are different things; ask which one the stock ships from.</li>
  <li><strong>Sample before volume.</strong> Order twenty pieces, test them, and see how the supplier handles a small order. Small orders reveal service quality faster than large ones.</li>
  <li><strong>Date code and packaging photographs.</strong> Ask before ordering. A supplier who cannot photograph a reel is not holding stock.</li>
  <li><strong>Written quotation with terms.</strong> Unit price, MOQ, lead time, incoterm, payment terms, warranty and return policy — in writing, on a document with the company name on it.</li>
  <li><strong>Reference customers, if the order is large.</strong> Two names you can contact is reasonable to ask for above a certain order value.</li>
</ol>

<h2>Payment terms that protect you</h2>

<ul>
  <li><strong>Samples:</strong> PayPal or another channel with buyer protection. The fee is worth it.</li>
  <li><strong>First production order:</strong> 30% deposit, 70% against shipping documents — the standard and reasonably balanced structure.</li>
  <li><strong>Large or critical orders:</strong> escrow, or a letter of credit if the value justifies the paperwork.</li>
  <li><strong>Repeat orders:</strong> negotiate net terms after a trading history exists. Most suppliers will offer them after three to six clean transactions.</li>
</ul>

<p>Never pay 100% in advance to a new supplier on a first order, however good the price. If the price only works with full prepayment, the price is not the issue.</p>

<h2>Shipping and incoterms</h2>

<p>EXW, FOB, CIF, DDP — the difference is who arranges and pays for what, and where risk transfers. For component orders the practical choices are usually:</p>

<ul>
  <li><strong>DDP</strong> — the supplier handles freight, duties and delivery. Simplest, and the price is comparable once you count your own handling.</li>
  <li><strong>FOB</strong> — you control the freight forwarder. Best when you already have rates or consolidate regularly.</li>
</ul>

<p>Whichever you choose, get the incoterm written into the quotation. &ldquo;Freight included&rdquo; without a term is an argument waiting to happen at customs.</p>

<h2>Red flags, in order of severity</h2>

<ol>
  <li>Price 30&ndash;50% below the market on an allocated or EOL part</li>
  <li>Willingness to accept any price you propose, immediately</li>
  <li>Refusal to state date codes before purchase</li>
  <li>Payment requested to a personal account or a third-party name</li>
  <li>Photographs that are clearly stock images rather than of the actual goods</li>
  <li>Answers that arrive instantly for every question, including technical ones</li>
  <li>Pressure to order today because &ldquo;the price changes tomorrow&rdquo;</li>
</ul>

<p>The first one is the classic. Scarcity creates a market where an unbelievable price is believed because the buyer wants it to be true.</p>

<h2>What good looks like</h2>

<p>A competent supplier answers questions slowly and precisely, sends photographs without being asked twice, states what they do not have, and puts their terms in writing. None of that is unusual — it is simply the behaviour of a business that expects to trade again next year.</p>

<blockquote>The best predictor of a supplier is not their price list. It is how they behave when you ask a question they would rather not answer.</blockquote>

<p>If you are evaluating suppliers now, <a href="../contact.html">send us a test line</a> and see how we answer. We would rather be measured on that than on a claim.</p>
""",
    },
]


# 老站迁移的 116 篇，与新写的 10 篇合并成同一个列表
ARTICLES = ARTICLES + ARTICLES_OLD


def read_minutes(body):
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    return max(3, round(words / 200))


def article_page(a):
    p = "../"
    mins = read_minutes(a["body"])
    # wrap tables so wide tables scroll instead of stretching the page
    body_html = (a["body"].strip()
                 .replace("<table>", '<div class="table-scroll"><table>')
                 .replace("</table>", "</table></div>"))
    schema = (
        '{"@context":"https://schema.org","@type":"Article",'
        '"headline":"%s","description":"%s",'
        '"datePublished":"%s","dateModified":"%s",'
        '"author":{"@type":"Organization","name":"Shenzhen Opoyon Electronics Co., Ltd."},'
        '"publisher":{"@type":"Organization","name":"OPOYON","url":"%s/"},'
        '"mainEntityOfPage":{"@type":"WebPage","@id":"%s/blog/%s.html"},'
        '"articleSection":"%s"}'
        % (a["title"].replace('"', "'"), a["desc"].replace('"', "'"),
           a["date"], a["date"], SITE, SITE, a["slug"], a["cat"])
    )

    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | OPOYON</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0a1626">
<link rel="canonical" href="{site}/blog/{slug}.html">
<meta property="og:type" content="article">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{site}/blog/{slug}.html">
<meta property="og:site_name" content="OPOYON Electronics">
<meta property="og:image" content="{site}/assets/img/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{site}/assets/img/og-cover.png">
<meta property="article:published_time" content="{date}">
<link rel="icon" href="{p}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{p}assets/img/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="{p}assets/img/icon-192.png">
<link rel="manifest" href="{p}manifest.json">
<link rel="preload" href="{p}assets/fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/css/style.css">
<script>document.documentElement.classList.add("js");</script>
<script type="application/ld+json">{schema}</script>
</head>
<body class="subpage">

{header}

<main>
<article>
<section class="page-hero article-hero">
  <div class="container">
    <div class="page-hero-inner">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="{p}index.html">Home</a>
        <svg viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M4 2.5 7.5 6 4 9.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <a href="{p}blog.html">Insights</a>
        <svg viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M4 2.5 7.5 6 4 9.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <a href="topic-{topic_slug}.html">{cat}</a>
      </nav>
      <h1>{title}</h1>
      <div class="article-meta">
        <span><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><rect x="2" y="3.2" width="12" height="10.4" rx="2" stroke="currentColor" stroke-width="1.3"/><path d="M2 6.6h12M5.6 2v2.4M10.4 2v2.4" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>{date_human}</span>
        <span><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><circle cx="8" cy="8" r="6.2" stroke="currentColor" stroke-width="1.3"/><path d="M8 4.6V8l2.4 1.5" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>{mins} min read</span>
        <a href="topic-{topic_slug}.html" class="article-cat-link"><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 3.4h10v8.2H8.2L5.4 13.6v-2H3z" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/></svg>{cat}</a>
      </div>
    </div>
  </div>
</section>

<div class="container article-layout">
  <div class="article-body">
{body}
  </div>

  <aside class="article-aside">
    <div class="aside-card aside-card--ink">
      <h4>Have a BOM to quote?</h4>
      <p>Send the file and get one line-by-line quote back within 24 hours — including the lines we cannot fill, clearly marked.</p>
      <a class="btn btn--primary btn--sm btn--block" href="{p}contact.html">Send your BOM
        <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2.5 8h11M9.5 4l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </a>
    </div>
    <div class="aside-card">
      <h4>Related reading</h4>
      <ul class="info-list" style="gap:12px;margin-top:4px">
{related}
      </ul>
    </div>
  </aside>
</div>

<section class="related">
  <div class="container">
    <div class="section-head" style="margin-bottom:28px">
      <p class="eyebrow">Keep reading</p>
      <h2 style="font-size:clamp(22px,2.6vw,30px)">More from the BOM desk</h2>
    </div>
    <div class="post-grid">
{cards}
    </div>
  </div>
</section>
</article>
</main>

{footer}

<script src="{p}assets/js/main.js" defer></script>
</body>
</html>
""".format(
        p=p, site=SITE, header=header(p, "insights"), footer=footer(p),
        title=a["title"], desc=a["desc"], slug=a["slug"], cat=a["cat"],
        topic_slug=(topic_of(a["cat"]) or ("sourcing",))[0],
        date=a["date"], date_human=human_date(a["date"]), mins=mins,
        schema=schema, body=body_html,
        related=related_list(a),
        cards=post_cards(3, exclude=a["slug"], prefix=""),
    )


def human_date(iso):
    y, m, d = iso.split("-")
    months = ["", "January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]
    return "%s %s, %s" % (months[int(m)], d.lstrip("0"), y)


def by_date():
    return sorted(ARTICLES, key=lambda a: a["date"], reverse=True)


def related_list(current):
    pool = [a for a in by_date() if a["slug"] != current["slug"]]
    # 先推荐同分类的，不够再用其他分类补齐
    same = [a for a in pool if a["cat"] == current["cat"]]
    rest = [a for a in pool if a["cat"] != current["cat"]]
    others = (same + rest)[:4]
    out = []
    for a in others:
        out.append(
            '        <li style="font-size:13.5px"><svg viewBox="0 0 20 20" fill="none" aria-hidden="true">'
            '<path d="M4 10h12M12 6l4 4-4 4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
            '<a href="%s.html" style="color:var(--text);text-decoration:none">%s</a></li>'
            % (a["slug"], a["title"])
        )
    return "\n".join(out)



# ============================================================
#  Blog topics（4 个大类，替代原来 8 个细分类）
# ============================================================
TOPICS = [
    ("sourcing", "Sourcing",
     "EOL parts, BOM preparation, allocation, counterfeit checks — the procurement side of the job.",
     "Every guide here answers a question that comes up while quoting: what to do when a part is ending, "
     "what makes a BOM quotable in a day, and how to tell a stocking distributor from a broker."),
    ("technical", "Technical",
     "Dielectrics, connectors, part-number decoding — the engineering side.",
     "Written for the engineer who has to defend a substitution choice: what actually changes when you "
     "swap a dielectric, a package or a suffix, and which of those changes breaks the circuit."),
    ("product-series", "Product series",
     "KRN parts on our own line card, documented one series at a time.",
     "These are our own parts, so the parameters here are the ones we can commit to: package, quiescent "
     "current, protection behaviour and the operating window each series is designed for."),
    ("industry-news", "Industry news",
     "What changed at the manufacturers — new releases, allocation, end-of-life.",
     "Short notes on what the manufacturers announced, written for buyers who need to know whether it "
     "affects a line on their board."),
]
TOPIC_BY_CAT = {t[1]: t for t in TOPICS}


def topic_of(cat):
    return TOPIC_BY_CAT.get(cat)


def articles_in(cat):
    return [a for a in by_date() if a["cat"] == cat]


def post_cards(n, exclude=None, prefix="blog/"):
    items = [a for a in by_date() if a["slug"] != exclude][:n]
    out = []
    for a in items:
        out.append(
            '''      <article class="post-card">
        <span class="post-cat">%s</span>
        <h3><a href="%s%s.html">%s</a></h3>
        <p>%s</p>
        <div class="post-foot"><span>%s</span><span>·</span><span>%d min</span></div>
      </article>''' % (a["cat"], prefix, a["slug"], a["title"], a["desc"],
                        human_date(a["date"]), read_minutes(a["body"]))
        )
    return "\n".join(out)


def post_rows(limit=None):
    out = []
    items = by_date()
    if limit:
        items = items[:limit]
    for a in items:
        out.append(
            '''      <article class="post-row">
        <span class="post-cat">%s</span>
        <div>
          <h3><a href="blog/%s.html">%s</a></h3>
          <p>%s</p>
          <div class="post-foot"><span>%s</span><span>·</span><span>%d min read</span></div>
        </div>
      </article>''' % (a["cat"], a["slug"], a["title"], a["desc"],
                        human_date(a["date"]), read_minutes(a["body"]))
        )
    return "\n".join(out)




def topic_page(t):
    slug, name, blurb, lead = t
    items = articles_in(name)
    url = "%s/blog/topic-%s.html" % (SITE, slug)
    title = "%s — %d guides | OPOYON Insights" % (name, len(items))
    desc = blurb[:152]
    schema = ('{"@context":"https://schema.org","@type":"CollectionPage","name":"%s","url":"%s",'
              '"isPartOf":{"@type":"WebSite","name":"OPOYON","url":"%s/"},'
              '"breadcrumb":{"@type":"BreadcrumbList","itemListElement":['
              '{"@type":"ListItem","position":1,"name":"Home","item":"%s/"},'
              '{"@type":"ListItem","position":2,"name":"Insights","item":"%s/blog.html"},'
              '{"@type":"ListItem","position":3,"name":"%s","item":"%s"}]}}'
              % (name, url, SITE, SITE, SITE, name, url))

    rows = "".join(
        '<article class="post-row">'
        '<span class="post-cat">%s</span><div><h3><a href="%s.html">%s</a></h3><p>%s</p>'
        '<div class="post-foot"><span>%s</span><span>·</span><span>%d min read</span></div>'
        "</div></article>"
        % (human_date(a["date"])[:0] or name, a["slug"], a["title"], a["desc"],
           human_date(a["date"]), read_minutes(a["body"]))
        for a in items)

    others = "".join('<li><a href="topic-%s.html">%s<span>%d</span></a></li>'
                     % (o[0], o[1], len(articles_in(o[1]))) for o in TOPICS if o[0] != slug)

    head = _head(title, desc, url, '<script type="application/ld+json">%s</script>' % schema, p="../")
    return head + """
{header}

<main>
<section class="page-hero">
  <div class="container">
    <div class="page-hero-inner">
      {crumbs}
      <p class="eyebrow" style="margin-bottom:14px">Insights &nbsp;·&nbsp; {narticles} guides in this topic</p>
      <h1>{name}</h1>
      <p class="lead" style="margin-top:16px;max-width:700px">{lead}</p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:36px">
  <div class="container">
    <div class="post-list">{rows}
    </div>
    <div class="topic-more">
      <p class="eyebrow" style="margin-bottom:12px">Other topics</p>
      <ul>{others}</ul>
      <p style="margin-top:22px"><a href="../blog.html"
        style="color:var(--teal-800);font-weight:600">All insights</a></p>
    </div>
  </div>
</section>
</main>

{footer}

<script src="../assets/js/main.js" defer></script>
</body>
</html>
""".format(header=header("../", "insights"), footer=footer("../"),
           crumbs=_crumbs("../", [("Insights", "blog.html"), (name, None)]),
           narticles=len(items), name=name, lead=lead, rows=rows, others=others)




def topic_cards():
    out = ['<div class="topic-band"><p class="eyebrow" style="margin-bottom:14px">Browse by topic</p>'
           '<ul class="topic-grid">']
    for slug, name, blurb, _lead in TOPICS:
        n = len(articles_in(name))
        if not n:
            continue
        out.append('<li><a href="blog/topic-%s.html"><span class="topic-name">%s</span>'
                   '<span class="topic-count">%d guide%s</span>'
                   '<span class="topic-blurb">%s</span></a></li>'
                   % (slug, name, n, "" if n == 1 else "s", blurb))
    out.append('</ul></div>')
    return "".join(out)


def blog_index():
    p = ""
    cats = sorted(set(a["cat"] for a in ARTICLES))
    schema = (
        '{"@context":"https://schema.org","@type":"Blog",'
        '"name":"OPOYON Insights","url":"%s/blog.html",'
        '"publisher":{"@type":"Organization","name":"OPOYON","url":"%s/"}}' % (SITE, SITE)
    )
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sourcing Guides for Component Buyers | OPOYON</title>
<meta name="description" content="Practical guides for component buyers and hardware engineers: BOM preparation, EOL replacement, MLCC selection, counterfeit checks, connectors and allocation.">
<meta name="theme-color" content="#0a1626">
<link rel="canonical" href="{site}/blog.html">
<meta property="og:type" content="website">
<meta property="og:title" content="OPOYON Insights — component sourcing guides">
<meta property="og:description" content="Practical guides for component buyers and hardware engineers.">
<meta property="og:url" content="{site}/blog.html">
<meta property="og:site_name" content="OPOYON Electronics">
<meta property="og:image" content="{site}/assets/img/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{site}/assets/img/og-cover.png">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="assets/img/icon-192.png">
<link rel="manifest" href="manifest.json">
<link rel="preload" href="{p}assets/fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
<script>document.documentElement.classList.add("js");</script>
<script type="application/ld+json">{schema}</script>
</head>
<body class="subpage">

{header}

<main>
<section class="page-hero">
  <div class="container">
    <div class="page-hero-inner">
      <nav class="breadcrumb" aria-label="Breadcrumb">
        <a href="index.html">Home</a>
        <svg viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M4 2.5 7.5 6 4 9.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <span>Insights</span>
      </nav>
      <h1>Notes from the BOM desk.</h1>
      <p>What we learn quoting components all day: how to read a datasheet before you order, how to replace a part that is ending, and how to tell a distributor from a broker. Written for buyers and hardware engineers, not for search engines.</p>
      <div class="page-hero-meta">
        <div><strong>{count}</strong><span>Published guides</span></div>
        <div><strong>{ncats}</strong><span>Topics covered</span></div>
        <div><strong>24 h</strong><span>Quote turnaround</span></div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head section-head--split" style="margin-bottom:32px">
      <div>
        <p class="eyebrow">All guides</p>
        <h2>Read by topic.</h2>
      </div>
      <p class="lead">Every guide ends with something you can act on: a checklist, a table, or a question to ask your supplier.</p>
    </div>
    <div class="post-list">
{rows}
    </div>
    {topic_cards}
  </div>
</section>

<section class="section section--tight">
  <div class="container">
    <div class="cta-band reveal">
      <div>
        <h2>Reading is cheap.<br>Being short is not.</h2>
        <p>If you have a BOM, an EOL list or a line you cannot find, send it over. We answer with what is possible, not with what sounds good.</p>
      </div>
      <div class="cta-actions">
        <a class="btn btn--primary" href="contact.html">Send your BOM
          <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2.5 8h11M9.5 4l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </a>
        <a class="btn btn--ghost" href="bom-service.html">BOM sourcing</a>
      </div>
    </div>
  </div>
</section>
</main>

{footer}

<script src="assets/js/main.js" defer></script>
</body>
</html>
""".format(site=SITE, header=header(p, "insights"), footer=footer(p),
           p="", count=len(ARTICLES), ncats=len(cats), rows=post_rows(12), topic_cards=topic_cards(), schema=schema)


def sitemap():
    urls = [
        ("/", "1.0", "weekly"),
        ("/products.html", "0.9", "monthly"),
        ("/bom-service.html", "0.9", "monthly"),
        ("/blog.html", "0.8", "weekly"),
        ("/about.html", "0.7", "monthly"),
        ("/contact.html", "0.7", "yearly"),
        ("/policies.html", "0.3", "yearly"),
        ("/categories.html", "0.9", "monthly"),
        ("/manufacturers.html", "0.8", "monthly"),
        ("/partnered-brands.html", "0.7", "monthly"),
        ("/product-groups.html", "0.8", "monthly"),
    ]
    for c in CATEGORIES:
        urls.append(("/category/%s/%s.html" % (c["l1"], c["slug"]), "0.7", "monthly"))
    for b in BRANDS:
        urls.append(("/manufacturer/%s.html" % b["slug"], "0.6", "monthly"))
    for _t in TOPICS:
        urls.append(("/blog/topic-%s.html" % _t[0], "0.6", "monthly"))
    for _a in ARTICLES:
        urls.append(("/blog/%s.html" % _a["slug"], "0.6", "monthly"))
    for _p in PRODUCTS:
        urls.append((_p["url"], "0.6", "monthly"))
    if KRN:
        urls.append(("/krn-semi/", "0.8", "monthly"))
        for _k in KRN_KIND_LIST:
            urls.append(("/krn-semi/%s/%s.html" % (_k["cat"], _k["key"]), "0.6", "monthly"))
        for _p in KRN_PROD_LIST:
            urls.append((_p["_path"], "0.5", "monthly"))
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, pri, freq in urls:
        out.append("  <url><loc>%s%s</loc><changefreq>%s</changefreq><priority>%s</priority></url>"
                   % (SITE, path, freq, pri))
    for a in by_date():
        out.append("  <url><loc>%s/blog/%s.html</loc><lastmod>%s</lastmod>"
                   "<changefreq>yearly</changefreq><priority>0.6</priority></url>"
                   % (SITE, a["slug"], a["date"]))
    out.append("</urlset>")
    return "\n".join(out)


ROBOTS = """# robots.txt for opoyon-tech.com
#
# Policy: search engines and AI *search* are welcome.
# Commercial SEO datasets and AI *training* crawlers are not.

# ---------- SEO / backlink data providers ----------
User-agent: AhrefsBot
Disallow: /

User-agent: SemrushBot
Disallow: /

User-agent: DataForSeoBot
Disallow: /

User-agent: MJ12bot
Disallow: /

User-agent: DotBot
Disallow: /

User-agent: BLEXBot
Disallow: /

User-agent: ia_archiver
Disallow: /

User-agent: rogerbot
Disallow: /

# ---------- AI training crawlers ----------
User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: Claude-Web
Disallow: /

User-agent: CCBot
Disallow: /

User-agent: Google-Extended
Disallow: /

User-agent: Applebot-Extended
Disallow: /

User-agent: meta-externalagent
Disallow: /

User-agent: Bytespider
Disallow: /

User-agent: Amazonbot
Disallow: /

User-agent: ImagesiftBot
Disallow: /

# ---------- Everyone else (Google, Bing, AI search) ----------
User-agent: *
Allow: /
Disallow: /api/
Disallow: /f/
Disallow: /product/demo/
Disallow: /thank-you.html

Sitemap: https://opoyon-tech.com/sitemap.xml
"""



# ============================================================
#  Catalog: category pages, brand pages, index pages
# ============================================================

def _crumbs(p, trail):
    parts = ['<a href="%sindex.html">Home</a>' % p]
    for label, href in trail:
        if href:
            parts.append('<a href="%s%s">%s</a>' % (p, href, label))
        else:
            parts.append('<span>%s</span>' % label)
    sep = ('<svg viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M4 2.5 7.5 6 4 9.5" '
           'stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return '<nav class="breadcrumb" aria-label="Breadcrumb">%s</nav>' % sep.join(parts)


def _head(title, desc, url, extra_schema, p="../"):
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0a1626">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="OPOYON Electronics">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}/assets/img/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{site}/assets/img/og-cover.png">
<link rel="icon" href="{p}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{p}assets/img/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="{p}assets/img/icon-192.png">
<link rel="manifest" href="{p}manifest.json">
<link rel="preload" href="{p}assets/fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/css/style.css">
<script>document.documentElement.classList.add("js");</script>
{schema}
</head>
<body class="subpage">
""".format(title=title, desc=desc, url=url, site=SITE, p=p, schema=extra_schema)


def _cta(label, href, pref="../"):
    return ('<div class="hero-actions" style="margin-top:40px">'
            '<a class="btn btn--primary" href="%s">%s'
            '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2.5 8h11M9.5 4l4 4-4 4" '
            'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a>'
            '<a class="btn btn--outline" href="%sbom-service.html">Send a BOM instead</a></div>' % (href, label, pref))


def category_page(c):
    pl = pillar_of(c["l1"])
    url = "%s/category/%s/%s.html" % (SITE, c["l1"], c["slug"])
    title = "%s (%s) — sourcing and cross-reference | OPOYON" % (c["en"], c["cn"])
    desc = ("%s Sourcing %s for OEM, ODM and EMS builds — send a part number list and get one "
            "quote with alternates and lead times." % (pl["blurb"], c["en"]))[:158]

    schema = ('{"@context":"https://schema.org","@type":"CollectionPage",'
              '"name":"%s","description":"%s","url":"%s",'
              '"isPartOf":{"@type":"WebSite","name":"OPOYON","url":"%s/"},'
              '"breadcrumb":{"@type":"BreadcrumbList","itemListElement":['
              '{"@type":"ListItem","position":1,"name":"Home","item":"%s/"},'
              '{"@type":"ListItem","position":2,"name":"Products","item":"%s/categories.html"},'
              '{"@type":"ListItem","position":3,"name":"%s","item":"%s/categories.html#%s"},'
              '{"@type":"ListItem","position":4,"name":"%s","item":"%s"}]}}'
              % (c["en"].replace('"', "'"), pl["blurb"].replace('"', "'"), url, SITE,
                 SITE, SITE, pl["name"].replace('"', "'"), SITE, c["l1"],
                 c["en"].replace('"', "'"), url))

    sibs = [x for x in CATEGORIES if x["l1"] == c["l1"] and x["slug"] != c["slug"]]
    sib_html = ""
    if sibs:
        sib_html = ('<h2>More in ' + pl["name"] + '</h2>'
                    '<ul style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));'
                    'gap:8px;list-style:none;padding:0;margin:16px 0 0">'
                    + "".join('<li><a href="%s.html" style="display:block;padding:11px 14px;border:1px solid '
                              'var(--line);border-radius:9px;font-size:14px;color:var(--text)">%s'
                              '<span style="display:block;margin-top:3px;font-size:12.5px;color:var(--muted-2)">%s</span></a></li>'
                              % (x["slug"], x["en"], x["cn"]) for x in sibs[:11]) + "</ul>")

    others = [x for x in PILLARS if x["key"] != c["l1"] and cats_of(x["key"])][:8]
    other_html = ('<ul style="display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:12px 0 0">'
                  + "".join('<li><a href="../../categories.html#%s" style="display:inline-block;padding:8px 14px;'
                            'border:1px solid var(--line-strong);border-radius:100px;font-size:13.5px;'
                            'color:var(--teal-800)">%s</a></li>' % (x["key"], x["name"]) for x in others)
                  + "</ul>")

    send = ["Full part numbers, including package and temperature suffix",
            "Quantities per line, and the annual volume if you have it",
            "Target date, and whether alternates are acceptable",
            "The application, if derating or grade matters"]

    prods = PRODUCTS_BY_CAT.get(c["slug"], [])
    rows = CAT_ROWS.get(c["slug"], [])
    listing = ""
    if prods:
        listing = ('<h2>%s part numbers we quote</h2>'
                   '<p>%d part number%s currently listed in this family. Each one has its own page with '
                   'package, temperature grade, lifecycle status and the closest alternates.</p>%s'
                   % (c["en"], len(prods), "" if len(prods) == 1 else "s",
                      product_list_table(prods, "../../")))
    if rows:
        listing += catalog_rows_block(rows, "../../", c["en"],
                                      heading=("More part numbers we quote" if prods else None))

    body = _head(title, desc, url, '<script type="application/ld+json">%s</script>' % schema, p="../../")

    return body + """
{header}

<main>
<section class="page-hero">
  <div class="container">
    <div class="page-hero-inner">
      {crumbs}
      <p class="eyebrow" style="margin-bottom:14px">{pillar_name} &nbsp;·&nbsp; {pillar_cn}</p>
      <h1>{en}</h1>
      <p class="lead" style="margin-top:16px;max-width:680px">{tagline}</p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:36px">
  <div class="container">
    <div class="article-body">
      <p style="font-size:17.5px">{intro}</p>

      {listing}

      <h2>What to send for a usable quote</h2>
      <ul>{send}</ul>

      <h2>How we handle this line</h2>
      <p>Every line is checked before it is quoted: the part number is confirmed against the manufacturer
      catalogue, the package and temperature grade are matched, and where the exact part is on a long lead
      we name the closest electrically compatible alternate instead of leaving the line blank. Stock lines
      normally leave Shenzhen within 48 hours; sourced lines carry a confirmed date.</p>

      {siblings}

      <h2>Other families we cover</h2>
      {others}

      <div style="margin-top:46px;padding:26px 28px;border:1px solid var(--line);border-radius:14px;
                  background:var(--mist)">
        <h3 style="margin:0 0 8px">Send a part list for {en}</h3>
        <p style="margin:0;color:var(--muted);font-size:15px">
          One spreadsheet, one quote back — usually inside 24 hours, with alternates and lead times flagged.
        </p>
        {cta}
      </div>

      <p style="margin-top:30px"><a href="../../categories.html" style="color:var(--teal-800);font-weight:600">
        All {total} categories</a></p>
    </div>
  </div>
</section>
</main>

{footer}

<script src="../../assets/js/main.js" defer></script>
</body>
</html>
""".format(header=header("../../", "products"), footer=footer("../../"),
           crumbs=_crumbs("../../", [("Products", "products.html"),
                                      (pl["name"], "categories.html#" + c["l1"]),
                                      (c["en"], None)]),
           pillar_name=pl["name"], pillar_cn=pl["cn"], en=c["en"], cn=c["cn"],
           tagline="%s — %s" % (c["cn"], pl["blurb"]),
           intro="%s This page covers %s (%s), one of %d categories in that family. We quote it line by line against your bill of materials, not from a catalogue page." % (
               pl["blurb"], c["en"], c["cn"],
               sum(1 for x in CATEGORIES if x["l1"] == c["l1"])),
           send="".join("<li>%s</li>" % x for x in send), listing=listing,
           siblings=sib_html, others=other_html, total=len(CATEGORIES),
           cta=_cta("Request a quote", "../../contact.html#rfq", "../../"))


def brand_page(b):
    url = "%s/manufacturer/%s.html" % (SITE, b["slug"])
    title = "%s — sourcing, cross-reference and alternates | OPOYON" % b["name"]
    desc = ("We source %s parts and quote them line by line, with package, grade and alternates "
            "confirmed before dispatch." % b["name"])[:158]

    schema = ('{"@context":"https://schema.org","@type":"Brand","name":"%s","url":"%s"}'
              % (b["name"].replace('"', "'"), url))

    prods = PRODUCTS_BY_BRAND.get(b["slug"], [])
    rows = BRAND_ROWS.get(b["slug"], [])
    listing = ""
    if prods:
        listing = ('<h2>%s part numbers we quote</h2>'
                   '<p>%d part number%s currently listed from this manufacturer.</p>%s'
                   % (b["name"], len(prods), "" if len(prods) == 1 else "s",
                      product_list_table(prods, "../")))
    if rows:
        listing += catalog_rows_block(rows, "../", b["name"], show_category=True,
                                      heading=("More part numbers we quote" if prods else None))

    body = _head(title, desc, url, '<script type="application/ld+json">%s</script>' % schema, p="../")

    return body + """
{header}

<main>
<section class="page-hero">
  <div class="container">
    <div class="page-hero-inner">
      {crumbs}
      <p class="eyebrow" style="margin-bottom:14px">Manufacturer</p>
      <h1>{name}</h1>
      <p class="lead" style="margin-top:16px;max-width:680px">
        We source and quote {name} parts against your bill of materials — full part number, package and
        temperature grade included.
      </p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:36px">
  <div class="container">
    <div class="article-body">
      <p style="font-size:17.5px">
        {name} parts come through our sourcing desk the same way as any other line on the BOM: we confirm
        the exact part number against the manufacturer catalogue, check that the package and suffix match
        what your board was designed for, and only then quote. Where a line is on allocation or
        end-of-life, we name the closest electrically compatible alternate rather than leaving it blank.
      </p>

      {listing}

      <h2>What to send for a {name} quote</h2>
      <ul>
        <li>The complete part number — the suffix carries package, grade and packing</li>
        <li>Quantity per line and the required date</li>
        <li>Whether a functional equivalent is acceptable if the exact line is short</li>
      </ul>

      <h2>How we handle manufacturer pricing</h2>
      <p>
        Pricing on {name} lines moves with allocation and channel stock, so a quote is only meaningful for
        the day it is issued. We state the validity window on every quotation, and we tell you when a line
        is being sourced rather than pulled from stock — the two carry different lead times and different
        risk.
      </p>

      <div style="margin-top:44px;padding:26px 28px;border:1px solid var(--line);border-radius:14px;
                  background:var(--mist)">
        <h3 style="margin:0 0 8px">Send a {name} part number</h3>
        <p style="margin:0;color:var(--muted);font-size:15px">
          A part number and quantity is enough to start. You will get stock, lead time and the closest
          alternate if the exact line is unavailable.
        </p>
        {cta}
      </div>

      <p style="margin-top:30px"><a href="../manufacturers.html" style="color:var(--teal-800);font-weight:600">
        All {total} manufacturers</a></p>
    </div>
  </div>
</section>
</main>

{footer}

<script src="../assets/js/main.js" defer></script>
</body>
</html>
""".format(header=header("../", "brands"), footer=footer("../"),
           crumbs=_crumbs("../", [("Manufacturers", "manufacturers.html"), (b["name"], None)]),
           name=b["name"], total=len(BRANDS), listing=listing,
           cta=_cta("Request a quote", "../contact.html#rfq", "../"))



# ============================================================
#  Migrated from the old site (opoyon-tech.com, 凡科)
#    /Partnered-Brands-and-Products/  ->  partnered-brands.html
#    /en/h-col-105.html               ->  product-groups.html
#  内容与图片见 partner_data.py
# ============================================================

def _cat_href(cat):
    """"l1/slug" -> 分类页；"categories.html#x" -> 分组锚点；空 -> 无链接"""
    if not cat:
        return ""
    if cat.startswith("categories.html"):
        return cat
    return "category/%s.html" % cat


def partnered_brands_page():
    url = "%s/partnered-brands.html" % SITE
    names = ", ".join(b["name"] for b in PARTNER_BRANDS)
    title = "Authorized brands — lines we represent | OPOYON"
    desc = ("The brands we are authorized to represent: %s. Each brand page lists what it covers "
            "and where it is used." % names)[:158]

    schema = ('{"@context":"https://schema.org","@type":"CollectionPage","name":"Authorized brands",'
              '"url":"%s","isPartOf":{"@type":"WebSite","name":"OPOYON","url":"%s/"},'
              '"breadcrumb":{"@type":"BreadcrumbList","itemListElement":['
              '{"@type":"ListItem","position":1,"name":"Home","item":"%s/"},'
              '{"@type":"ListItem","position":2,"name":"Authorized brands","item":"%s"}]}}'
              % (url, SITE, SITE, url))

    cards = []
    for b in PARTNER_BRANDS:
        links = []
        # 站内有产品目录的品牌（目前只有 KRN SEMI），卡片上先给目录入口
        if b.get("products_href"):
            pcount = "{:,}".format(len(KRN_PROD_LIST)) if KRN else ""
            links.append('<a class="pb-link" href="%s">Browse %s %s part numbers'
                         '<svg viewBox="0 0 14 14" fill="none" aria-hidden="true">'
                         '<path d="M2.5 7h9M8.5 3.5 12 7l-3.5 3.5" stroke="currentColor" '
                         'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></a>'
                         % (b["products_href"], pcount, b["name"]))
        if b["href"]:
            # 只显示「Visit website」，域名放在 href 里，不在页面上露出来
            links.append('<a class="pb-link"%s href="%s" target="_blank" rel="noopener">Visit website'
                         '<svg viewBox="0 0 14 14" fill="none" aria-hidden="true">'
                         '<path d="M4 10 10 4M5 4h5v5" stroke="currentColor" stroke-width="1.5" '
                         'stroke-linecap="round" stroke-linejoin="round"/></svg></a>'
                         % (' style="margin-top:8px;padding-top:0"' if links else "", b["href"]))
        else:
            links.append('<a class="pb-link" href="contact.html#rfq">Ask about %s'
                         '<svg viewBox="0 0 14 14" fill="none" aria-hidden="true">'
                         '<path d="M2.5 7h9M8.5 3.5 12 7l-3.5 3.5" stroke="currentColor" '
                         'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></a>'
                         % b["name"])
        link = "\n      ".join(links)
        cards.append("""
    <article class="pb-card" id="%s">
      <div class="pb-head">
        <h2>%s</h2>
        <span class="pb-note">%s</span>
      </div>
      <p class="pb-tag">%s</p>
      <dl class="pb-dl">
        <div><dt>Introduce</dt><dd>%s</dd></div>
        <div><dt>Application</dt><dd>%s</dd></div>
      </dl>
      %s
    </article>""" % (b["slug"], b["name"], b["note"], b["tag"], b["intro"], b["application"], link))

    body = _head(title, desc, url,
                 '<script type="application/ld+json">%s</script>' % schema, p="")
    return body + """
{header}

<main>
<section class="page-hero">
  <div class="container">
    <div class="page-hero-inner">
      {crumbs}
      <p class="eyebrow" style="margin-bottom:14px">Authorized brands</p>
      <h1>The brands we represent, not just quote.</h1>
      <p class="lead" style="margin-top:16px;max-width:700px">
        Five lines we are authorized to sell. For these we control the stock position, the
        datasheet and the price — which is why they are the ones we can commit to on a lead time
        rather than a hope.
      </p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:36px">
  <div class="container">
    <div class="pb-grid">{cards}
    </div>

    <div style="margin-top:46px;padding:26px 28px;border:1px solid var(--line);border-radius:14px;
                background:var(--mist)">
      <h3 style="margin:0 0 8px">Looking for one of these, or something adjacent?</h3>
      <p style="margin:0;color:var(--muted);font-size:15px;max-width:660px">
        Send the part number. If it is one of ours you get stock and a date; if it is not, you get an
        honest lead time from the channel instead of a guess.
      </p>
      {cta}
    </div>
  </div>
</section>
</main>

{footer}

<script src="assets/js/main.js" defer></script>
</body>
</html>
""".format(header=header("", "brands"), footer=footer(""),
           crumbs=_crumbs("", [("Authorized brands", None)]),
           cards="".join(cards),
           cta=_cta("Send a part number", "contact.html#rfq", ""))


def product_groups_page():
    url = "%s/product-groups.html" % SITE
    n_items = sum(len(g[3]) for g in PRODUCT_GROUPS)
    title = "Product groups — %d component families | OPOYON" % n_items
    desc = ("The component families we quote most, grouped the way a BOM is written: ICs, "
            "capacitors, resistors and connectors.")[:158]

    schema = ('{"@context":"https://schema.org","@type":"CollectionPage","name":"Product groups",'
              '"url":"%s","isPartOf":{"@type":"WebSite","name":"OPOYON","url":"%s/"}}'
              % (url, SITE))

    blocks = []
    for gi, (gname, gtag, blurb, items) in enumerate(PRODUCT_GROUPS, 1):
        cards = []
        for name, img, cat in items:
            href = _cat_href(cat)
            inner = ('<span class="pg-thumb"><img src="assets/img/product-groups/%s" alt="%s" '
                     'loading="lazy" width="300" height="300"></span>'
                     '<span class="pg-name">%s</span>' % (img, name.replace('"', "&quot;"), name))
            if href:
                cards.append('<li><a href="%s">%s</a></li>' % (href, inner))
            else:
                cards.append('<li><span class="pg-item--plain">%s</span></li>' % inner)
        blocks.append("""
  <div class="pg-block" id="g%d">
    <div class="pg-head">
      <h2>%s</h2>
      <span class="pg-tag">%s</span>
    </div>
    <p class="pg-blurb">%s</p>
    <ul class="pg-grid">%s</ul>
  </div>""" % (gi, gname, gtag, blurb, "".join(cards)))

    body = _head(title, desc, url,
                 '<script type="application/ld+json">%s</script>' % schema, p="")
    return body + """
{header}

<main>
<section class="page-hero">
  <div class="container">
    <div class="page-hero-inner">
      {crumbs}
      <p class="eyebrow" style="margin-bottom:14px">Product groups</p>
      <h1>Four groups, {n} families.</h1>
      <p class="lead" style="margin-top:16px;max-width:700px">
        The same way a BOM is written: a line item names a family, not a part. Find the family,
        then send the part numbers inside it.
      </p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:36px">
  <div class="container">{blocks}
    <div style="margin-top:46px;padding:26px 28px;border:1px solid var(--line);border-radius:14px;
                background:var(--mist)">
      <h3 style="margin:0 0 8px">Not sure which group your part belongs to?</h3>
      <p style="margin:0;color:var(--muted);font-size:15px;max-width:660px">
        Send the part number and we will tell you what it is, which family it belongs to, and what
        the closest in-stock alternate is.
      </p>
      {cta}
    </div>
    <p style="margin-top:34px"><a href="categories.html"
      style="color:var(--teal-800);font-weight:600">All {ncat} categories</a>
      &nbsp;·&nbsp; <a href="partnered-brands.html" style="color:var(--teal-800);font-weight:600">
      Authorized brands</a></p>
  </div>
</section>
</main>

{footer}

<script src="assets/js/main.js" defer></script>
</body>
</html>
""".format(header=header("", "products"), footer=footer(""),
           crumbs=_crumbs("", [("Products", "products.html"), ("Product groups", None)]),
           n=n_items, blocks="".join(blocks), ncat=len(CATEGORIES),
           cta=_cta("Ask us to classify it", "contact.html#rfq", ""))


def brand_wall_html():
    """老站 manufacturer 页的 37 个品牌 logo 墙。"""
    items = []
    for f, bslug, name, alt in BRAND_WALL:
        img = ('<img src="assets/img/brands/%s" alt="%s — %s" loading="lazy" width="300" '
               'height="150">' % (f, name, alt.replace('"', "&quot;")))
        if bslug:
            items.append('<li><a href="manufacturer/%s.html" title="%s">%s</a></li>'
                         % (bslug, name, img))
        else:
            items.append('<li><span>%s</span></li>' % img)
    return ('<h2 style="margin:44px 0 6px">The brands behind the quotes</h2>'
            '<p style="margin:0 0 20px;color:var(--muted);max-width:680px;font-size:15px">'
            'Thirty-seven lines we quote against a bill of materials. Each one has its own page '
            'with what to send and how the line is checked.</p>'
            '<ul class="brand-wall">%s</ul>' % "".join(items))



def categories_index():
    url = "%s/categories.html" % SITE
    title = "Product categories — %d component families | OPOYON" % len(CATEGORIES)
    desc = ("Browse every component family we quote across %d groups: ICs, discretes, passives, "
            "connectors, optoelectronics, sensors and more." % len(PILLARS))[:158]

    blocks = []
    for pl in PILLARS:
        kids = [c for c in CATEGORIES if c["l1"] == pl["key"]]
        if not kids:
            continue
        items = "".join(
            '<li><a href="category/%s/%s.html" style="display:flex;justify-content:space-between;gap:10px;'
            'padding:9px 12px;border-radius:8px;font-size:13.5px;color:var(--text)">%s'
            '<span style="flex:none;font-size:12px;color:var(--muted-2)">%s</span></a></li>'
            % (c["l1"], c["slug"], c["en"], c["cn"]) for c in kids)
        blocks.append("""
  <div id="{key}" style="margin-bottom:44px;scroll-margin-top:100px">
    <div style="display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:6px">
      <h2 style="margin:0;font-size:clamp(20px,2.2vw,26px)">{name}</h2>
      <span style="font-size:12.5px;color:var(--muted-2)">{cn} · {n} categories</span>
    </div>
    <p style="margin:0 0 14px;color:var(--muted);max-width:680px;font-size:14.5px">{blurb}</p>
    <ul style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:2px 18px;
               list-style:none;padding:0;margin:0">{items}</ul>
  </div>""".format(key=pl["key"], name=pl["name"], cn=pl["cn"], n=len(kids),
                   blurb=pl["blurb"], items=items))

    body = _head(title, desc, url, "", p="")
    return body + """
{header}

<main>
<section class="page-hero">
  <div class="container">
    <div class="page-hero-inner">
      {crumbs}
      <h1>Every component family we quote.</h1>
      <p class="lead" style="margin-top:16px;max-width:680px">
        {n_cat} categories across {n_pl} groups. Find the family, send the part numbers, get one quote back
        with alternates and lead times flagged.
      </p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:40px">
  <div class="container">
    {blocks}
    <div style="padding:26px 28px;border:1px solid var(--line);border-radius:14px;background:var(--mist)">
      <h3 style="margin:0 0 8px">Not sure which family your part belongs to?</h3>
      <p style="margin:0;color:var(--muted);font-size:15px">
        Send the part number and we will classify it for you — faster than working backwards from a datasheet.
      </p>
      {cta}
    </div>
  </div>
</section>
</main>

{footer}

<script src="assets/js/main.js" defer></script>
</body>
</html>
""".format(header=header("", "products"), footer=footer(""),
           crumbs=_crumbs("", [("Products", "products.html"), ("Categories", None)]),
           n_cat=len(CATEGORIES), n_pl=len([p for p in PILLARS if cats_of(p["key"])]),
           blocks="".join(blocks),
           cta=_cta("Ask us to classify it", "contact.html#rfq", ""))


def manufacturers_index():
    url = "%s/manufacturers.html" % SITE
    title = "Manufacturers — %d brands we source | OPOYON" % len(BRANDS)
    desc = ("The manufacturer line card behind our quotes: %d brands including TI, ST, NXP, Murata, TE "
            "and Vishay." % len(BRANDS))

    # 按首字母分组
    groups = {}
    for b in BRANDS:
        ch = b["name"][0].upper()
        if not ch.isalpha():
            ch = "#"
        groups.setdefault(ch, []).append(b)
    letters = sorted(groups.keys())

    nav = "".join('<a href="#l-%s" style="padding:6px 10px;border-radius:6px;font-size:13px;'
                  'color:var(--teal-800);font-weight:600">%s</a>' % (l, l) for l in letters)

    sections = []
    for l in letters:
        items = "".join(
            '<li><a href="manufacturer/%s.html" style="display:block;padding:8px 12px;border-radius:8px;'
            'font-size:13.5px;color:var(--text)">%s</a></li>' % (b["slug"], b["name"])
            for b in sorted(groups[l], key=lambda x: x["name"]))
        sections.append("""
  <div id="l-%s" style="margin-bottom:26px;scroll-margin-top:100px">
    <div style="display:flex;align-items:center;gap:12px;margin-bottom:6px">
      <h2 style="margin:0;font-size:15px;color:var(--muted-2);font-weight:640;width:26px">%s</h2>
      <div style="flex:1;height:1px;background:var(--line)"></div>
    </div>
    <ul style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:2px 16px;
               list-style:none;padding:0;margin:0">%s</ul>
  </div>""" % (l, l, items))

    body = _head(title, desc, url, "", p="")
    return body + """
{header}

<main>
<section class="page-hero">
  <div class="container">
    <div class="page-hero-inner">
      {crumbs}
      <h1>{n} manufacturers, one sourcing desk.</h1>
      <p class="lead" style="margin-top:16px;max-width:680px">
        Every brand below is one we quote against a bill of materials. For a manufacturer that is not
        listed, send the part number anyway — the brand on the reel is rarely the constraint.
      </p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:36px">
  <div class="container">
    {wall}
    <div style="display:flex;flex-wrap:wrap;gap:2px;margin:34px 0;padding-bottom:18px;
                border-bottom:1px solid var(--line)">{nav}</div>
    <p style="margin:0 0 10px;font-size:13px;color:var(--muted-2);letter-spacing:.04em">
      ALL {n} MANUFACTURERS, A–Z</p>
    {sections}
  </div>
</section>
</main>

{footer}

<script src="assets/js/main.js" defer></script>
</body>
</html>
""".format(header=header("", "brands"), footer=footer(""),
           crumbs=_crumbs("", [("Products", "products.html"), ("Manufacturers", None)]),
           n=len(BRANDS), nav=nav, sections="".join(sections), wall=brand_wall_html())



# ============================================================
#  Product detail pages
#   数据来自 _build/products.csv（见 product_data.py 里的字段定义）
#   页面结构：面包屑 + 型号 + 规格表 + 交期侧栏 + 替代料 + 同族内链
# ============================================================

import datetime as _dt
from urllib.parse import quote as _q

from product_data import (load as load_products, index as index_products,
                          spec_rows, headline_specs, print_report)


def _badge(kind, text):
    cls = {"Active": "pdp-badge--active",
           "NRND": "pdp-badge--nrnd",
           "EOL": "pdp-badge--eol",
           "Obsolete": "pdp-badge--eol"}.get(kind, "pdp-badge--plain")
    return '<span class="pdp-badge %s">%s</span>' % (cls, text)


def _truncate(text, limit):
    text = (text or "").strip()
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(",.;:")
    return cut


def _product_head(p, title, desc, url, schema, pref, demo):
    robots = '<meta name="robots" content="noindex, follow">\n' if demo else ''
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0a1626">
{canon}{robots}<meta property="og:site_name" content="OPOYON Electronics">
<meta property="og:type" content="product">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}/assets/img/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{site}/assets/img/og-cover.png">
<link rel="icon" href="{pref}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{pref}assets/img/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="{pref}assets/img/icon-192.png">
<link rel="manifest" href="{pref}manifest.json">
<link rel="preload" href="{pref}assets/fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pref}assets/css/style.css">
<script>document.documentElement.classList.add("js");</script>
{schema}
</head>
<body class="subpage">
""".format(title=title, desc=desc, url=url, site=SITE, pref=pref, robots=robots, schema=schema,
                    canon="" if demo else '<link rel="canonical" href="%s">\n' % url)


def product_page(p, demo=False, pref="../../"):
    """p 是 product_data.load() 规范化的 dict。pref 是回站点根的相对前缀。"""
    url = SITE + p["url"]
    today = _dt.date.today().strftime("%d %b %Y")

    # --- SEO ---
    base = "%s %s" % (p["mpn"], p["title"])
    title = p["meta_title"] or ("%s | OPOYON" % _truncate(base, 52))
    desc = p["meta_desc"] or _truncate(p["summary"], 155)
    if p["meta_desc"]:
        desc = p["meta_desc"]

    rows = spec_rows(p)

    # --- 结构化数据：Product（无 offers，报价制不编价格）+ 面包屑 ---
    import json as _json
    prod_schema = {
        "@context": "https://schema.org",
        "@type": "Product",
        "sku": p["mpn"],
        "mpn": p["mpn"],
        "name": p["mpn"],
        "description": _truncate(p["summary"], 300),
        "brand": {"@type": "Brand", "name": p["brand_name"]},
        "category": p["cat_en"],
        "url": url,
        "additionalProperty": [{"@type": "PropertyValue", "name": k, "value": v} for k, v in rows],
    }
    if p["datasheet"]:
        prod_schema["subjectOf"] = {"@type": "CreativeWork", "name": "%s datasheet" % p["mpn"],
                                    "url": p["datasheet"]}
    if p["image"]:
        prod_schema["image"] = SITE + "/" + p["image"].lstrip("/")
    crumbs_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Products", "item": SITE + "/categories.html"},
            {"@type": "ListItem", "position": 3, "name": p["cat_en"],
             "item": "%s/category/%s/%s.html" % (SITE, p["l1"], p["category"])},
            {"@type": "ListItem", "position": 4, "name": p["mpn"], "item": url},
        ],
    }
    schema = ('<script type="application/ld+json">%s</script>\n'
              '<script type="application/ld+json">%s</script>'
              % (_json.dumps(prod_schema, ensure_ascii=False), _json.dumps(crumbs_schema, ensure_ascii=False)))

    # --- hero 上的规格标签 ---
    chips = []
    if p["package"]:
        chips.append('<span class="pdp-chip">Package <b>%s</b></span>' % p["package"])
    if p["pin_count"]:
        chips.append('<span class="pdp-chip"><b>%s</b> pins</span>' % p["pin_count"])
    tmin, tmax = p["temp_min"], p["temp_max"]
    if tmin and tmax:
        chips.append('<span class="pdp-chip">Temp <b>%s to %s °C</b></span>' % (tmin, tmax))
    if p["lifecycle"]:
        chips.append(_badge(p["lifecycle"], p["lifecycle"]))
    if p["stock_status"]:
        chips.append('<span class="pdp-chip">%s</span>' % p["stock_status"])
    chips_html = '<div class="pdp-chips">%s</div>' % "".join(chips) if chips else ""

    # --- 规格表 ---
    spec_table = ""
    if rows:
        spec_table = ('<h2>Specifications</h2>\n<div class="table-scroll"><table><thead><tr>'
                      '<th>Parameter</th><th>Value</th></tr></thead><tbody>%s</tbody></table></div>'
                      % "".join("<tr><td>%s</td><td>%s</td></tr>" % (k, v) for k, v in rows))

    # --- 详细描述 ---
    desc_html = ""
    if p["paras"]:
        desc_html = "<h2>About this part</h2>" + "".join("<p>%s</p>" % x for x in p["paras"])

    # --- 替代与对照 ---
    alt_html = ""
    if p["alts"] or p["xref"]:
        rows_a = []
        for a in p["alts"]:
            rows_a.append("<tr><td>%s</td><td>Same manufacturer</td></tr>" % a)
        for a in p["xref"]:
            rows_a.append("<tr><td>%s</td><td>Other manufacturer — verify pinout</td></tr>" % a)
        alt_html = ('<h2>Alternates and cross-reference</h2>'
                    '<p>Substitution is only safe when the package, memory or value, temperature grade and '
                    'peripheral set all match. Confirm the suffix before you commit — a matching base part '
                    'number is not a matching part.</p>'
                    '<div class="table-scroll"><table><thead><tr><th>Part number</th><th>Relationship</th>'
                    '</tr></thead><tbody>%s</tbody></table></div>' % "".join(rows_a))

    # --- 应用 ---
    apps_html = ""
    if p["apps"]:
        apps_html = ('<h2>Typical applications</h2><div class="pdp-chips">%s</div>'
                     % "".join('<span class="pdp-chip">%s</span>' % a for a in p["apps"]))

    # --- 采购提示 ---
    notes_html = ""
    if p["notes"]:
        notes_html = ('<h2>Sourcing notes</h2><div class="pdp-note">%s</div>' % p["notes"])

    # --- 同族产品内链 ---
    related_html = ""
    if p.get("related"):
        related_html = ('<h2>Other parts in %s</h2><ul class="pdp-related">%s</ul>'
                        % (p["cat_en"], "".join(
                            '<li><a href="%s.html"><span style="display:block;font-size:14.5px;font-weight:620;'
                            'color:var(--text)">%s</span><span style="display:block;margin-top:4px;font-size:12.5px;'
                            'color:var(--muted)">%s · %s</span></a></li>'
                            % (r["slug"], r["mpn"], r["brand_name"], headline_specs(r))
                            for r in p["related"])))

    # --- 侧栏 ---
    kv = []
    if p["stock_status"]:
        kv.append(("Availability", p["stock_status"]))
    if p["lead_time"]:
        kv.append(("Lead time", p["lead_time"]))
    if p["moq"]:
        kv.append(("Minimum order", p["moq"]))
    if p["lifecycle"]:
        kv.append(("Lifecycle", p["lifecycle"]))
    kv.append(("Pricing", "Quoted per line"))
    kv_html = "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in kv)

    rfq = "%scontact.html?mpn=%s#rfq" % (pref, _q(p["mpn"]))
    ds = ""
    if p["datasheet"]:
        ds = ('<a class="btn btn--outline" href="%s" target="_blank" rel="noopener nofollow">'
              'Datasheet (PDF)</a>' % p["datasheet"])

    aside = """
      <div class="pdp-aside">
        <div class="aside-card">
          <h3 style="margin:0 0 4px;font-size:15px">Availability</h3>
          <dl class="pdp-kv">{kv}</dl>
          <div class="pdp-actions">
            <a class="btn btn--primary" href="{rfq}">Request a quote</a>
            {ds}
          </div>
          <p style="margin:14px 0 0;font-size:12.5px;line-height:1.55;color:var(--muted-2)">
            Prices move with allocation and channel stock, so every quote carries a validity window.
          </p>
        </div>
        <div class="aside-card">
          <h3 style="margin:0 0 6px;font-size:15px">{brand}</h3>
          <p style="margin:0 0 12px;font-size:13.5px;line-height:1.6;color:var(--muted)">
            All {brand} lines are checked against the manufacturer catalogue before they are quoted —
            package, grade and suffix included.
          </p>
          <a href="{pref}manufacturer/{bslug}.html" style="font-size:13.5px;font-weight:600;color:var(--teal-800)">
            More from {brand} &rarr;</a>
        </div>
        <div class="aside-card">
          <h3 style="margin:0 0 6px;font-size:15px">In a hurry?</h3>
          <p style="margin:0 0 12px;font-size:13.5px;line-height:1.6;color:var(--muted)">
            Send the whole BOM instead of one line. You get one quote back with alternates and lead times.
          </p>
          <a href="{pref}bom-service.html" style="font-size:13.5px;font-weight:600;color:var(--teal-800)">
            How BOM sourcing works &rarr;</a>
        </div>
      </div>""".format(kv=kv_html, rfq=rfq, ds=ds, brand=p["brand_name"], bslug=p["brand_slug"], pref=pref)

    head = _product_head(p, title, desc, url, schema, pref, demo)
    ribbon = ('<div class="pdp-demo">Template preview — layout only. This page is not indexed and the '
              'data is sample data.</div>' if demo else '')

    return head + """
{header}

<main>
<section class="page-hero">
  <div class="container">
    <div class="page-hero-inner">
      {crumbs}
      <p class="eyebrow" style="margin-bottom:12px">{brand}</p>
      <h1 style="font-size:clamp(30px,4vw,46px);letter-spacing:-.02em">{mpn}</h1>
      <p class="lead" style="margin-top:12px;max-width:720px">{title}</p>
      {chips}
      {ribbon}
    </div>
  </div>
</section>

<section class="section" style="padding-top:32px">
  <div class="container">
    <div class="pdp-grid">
      <div class="article-body">
        <p style="font-size:17.5px">{summary}</p>
        {spec_table}
        {desc_html}
        {alt_html}
        {apps_html}
        {notes_html}
        {related_html}
        <p style="margin-top:34px;font-size:12.5px;color:var(--muted-2)">
          Specification summary reviewed {today}. Always confirm against the current manufacturer datasheet
          before design freeze.
        </p>
      </div>
      {aside}
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div style="padding:28px 30px;border:1px solid var(--line);border-radius:14px;background:var(--mist)">
      <h3 style="margin:0 0 8px">Need {mpn} in volume?</h3>
      <p style="margin:0;color:var(--muted);font-size:15px;max-width:640px">
        Send the quantity and the required date. If the exact line is short we come back with the closest
        compatible alternate rather than leaving it blank.
      </p>
      {cta}
    </div>
  </div>
</section>
</main>

{footer}

<script src="{pref}assets/js/main.js" defer></script>
</body>
</html>
""".format(header=header(pref, "products"), footer=footer(pref),
           crumbs=_crumbs(pref, [("Products", "categories.html"),
                                 (p["cat_en"], "category/%s/%s.html" % (p["l1"], p["category"])),
                                 (p["mpn"], None)]),
           brand=p["brand_name"], cat_en=p["cat_en"], mpn=p["mpn"], title=p["title"],
           chips=chips_html, summary=p["summary"], spec_table=spec_table, desc_html=desc_html,
           alt_html=alt_html, apps_html=apps_html, notes_html=notes_html, related_html=related_html,
           today=today, aside=aside, pref=pref, ribbon=ribbon,
           cta=_cta("Request a quote", rfq, pref))


def _attach_related(products):
    """给每个产品挂上同分类的其他产品（最多 6 个），用于内链。"""
    by_cat, _ = index_products(products)
    for p in products:
        others = [x for x in by_cat.get(p["category"], []) if x is not p]
        p["related"] = others[:6]
    return products


def product_list_table(products, pref, limit=None):
    """品类页 / 品牌页里的产品列表。"""
    items = products[:limit] if limit else products
    rows = []
    for p in items:
        rows.append(
            '<tr><td><a href="%sproduct/%s/%s.html">%s</a></td><td>%s</td><td>%s</td><td>%s</td></tr>'
            % (pref, p["brand_slug"], p["slug"], p["mpn"], p["brand_name"],
               headline_specs(p) or "—", p["lifecycle"] or "—"))
    return ('<div class="table-wrap"><table class="data"><thead><tr><th>Part number</th>'
            '<th>Manufacturer</th><th>Key specification</th><th>Lifecycle</th></tr></thead>'
            '<tbody>%s</tbody></table></div>' % "".join(rows))


# ---- 料号清单（列表型）------------------------------------------------------
_CAT_BY_SLUG = {c["slug"]: c for c in CATEGORIES}


def _esc(s):
    return ((s or "").replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def catalog_rows_block(rows, pref, name, show_category=False, heading=None):
    """分类页 / 品牌页里的料号清单。

    这些料号来自图册抓取，只有型号、品牌、一句英文描述，没有电气参数也没有图片，
    所以不建独立产品页 —— 型号列是纯文本，询价统一走页面底部的 CTA。

    两种形态：
      · 有描述 → 表格（能用描述的是图册A 那批）
      · 只有型号 → 型号标签墙（图册B 那批，752 个品牌属于这种；摆成表格会是
        一整列破折号，很难看）
    """
    if not rows:
        return ""
    mono = "font-family:ui-monospace,SFMono-Regular,Menlo,monospace;white-space:nowrap"
    has_desc = any(r["desc"] for r in rows)
    ttl = _esc(heading or (name + (" part numbers we quote" if has_desc
                                   else " part numbers we source")))

    if has_desc:
        body = []
        for r in rows:
            cat_cell = ""
            if show_category:
                cat = _CAT_BY_SLUG.get(r.get("cat_slug") or "")
                cat_cell = ('<td><a href="%scategory/%s/%s.html">%s</a></td>'
                            % (pref, cat["l1"], cat["slug"], _esc(cat["en"]))) if cat else "<td>—</td>"
            body.append('<tr><td style="%s">%s</td><td>%s</td>%s<td>%s</td></tr>'
                        % (mono, _esc(r["mpn"]), _esc(r["brand_name"]), cat_cell,
                           _esc(r["desc"]) or "—"))
        head = ("<th>Part number</th><th>Manufacturer</th><th>Category</th><th>Description</th>"
                if show_category else
                "<th>Part number</th><th>Manufacturer</th><th>Description</th>")
        block = ('<div class="table-wrap"><table class="data"><thead><tr>%s</tr></thead>'
                 '<tbody>%s</tbody></table></div>' % (head, "".join(body)))
        intro = ('%d part numbers listed under this line. Package, temperature grade and stock are '
                 'confirmed per line before we quote — send the numbers you need and the reply comes '
                 'back as one sheet with alternates and lead times, not a link to a catalogue.'
                 % len(rows))
    else:
        pills = "".join(
            '<span style="display:inline-block;padding:5px 10px;border:1px solid var(--line);'
            'border-radius:7px;background:var(--paper);font-size:12.5px;color:var(--text);%s">%s</span>'
            % (mono, _esc(r["mpn"])) for r in rows)
        block = ('<div style="display:flex;flex-wrap:wrap;gap:6px;margin:18px 0 0">%s</div>' % pills)
        intro = ('%d part numbers we source from this manufacturer. Prices and stock are not '
                 'published here — send the list and every line comes back confirmed, with an '
                 'alternate named where the exact part is short.' % len(rows))

    return '<h2>%s</h2><p>%s</p>%s' % (ttl, intro, block)


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    return len(content)


PRODUCTS, PRODUCT_REPORT = load_products(os.path.join(os.path.dirname(os.path.abspath(__file__)), "products.csv"))
PRODUCTS = _attach_related(PRODUCTS)
PRODUCTS_BY_CAT, PRODUCTS_BY_BRAND = index_products(PRODUCTS)
PRODUCTS_BY_MPN = {p["mpn"].upper(): p for p in PRODUCTS}

# ---- 料号清单（列表型）------------------------------------------------------
# 来源：_build/catalog_rows.json，由 _build/build_catalog_rows.py 从两本 censtry 图册生成。
# 这些料号只出现在分类页 / 品牌页的列表里，不生成独立产品页（没有参数、没有图片，
# 建出来就是空壳页）。将来有真实数据的产品走 products.csv，两者互不影响。
_CATALOG_ROWS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "catalog_rows.json")
CAT_ROWS, BRAND_ROWS = {}, {}
if os.path.exists(_CATALOG_ROWS):
    import json as _json
    with open(_CATALOG_ROWS, encoding="utf-8") as _f:
        _cr = _json.load(_f)
    CAT_ROWS = _cr.get("by_category", {})
    BRAND_ROWS = _cr.get("by_brand", {})


# ============================================================
#  KRN SEMI 产品目录
#  数据源：https://krnsemi.com/api/v1/export?lang=en（国外站专用 key；_build/sync_krn.py 定时刷新）
#  页面：/krn-semi/index.html 目录页、/krn-semi/{cat}/{kind}.html 47 条产品线、
#        /krn-semi/{slug}.html 4002 个型号页
#  规则：参数表写死在 HTML 里（不只靠 JS）；不放 krnsemi.com 产品页外链；
#        规格书用 API 给的 datasheet PDF 直链；询价走本站 contact.html?mpn=...
# ============================================================

_KRN_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "krn_export.json")
_KRN_MONO = "font-family:ui-monospace,SFMono-Regular,Menlo,monospace;white-space:nowrap"
KRN = None
KRN_KIND_LIST = []
KRN_BY_KIND = {}
KRN_BY_KIND_PRODUCTS = {}
KRN_PROD_LIST = []


def _krn_slug(text):
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")


def _krn_load():
    global KRN
    if not os.path.exists(_KRN_FILE):
        return
    import json as _json
    with open(_KRN_FILE, encoding="utf-8") as fh:
        KRN = _json.load(fh)
    for c in KRN.get("categories", []):
        for k in c.get("kinds", []):
            kk = {"cat": c["id"], "cat_name": c["name"], "key": k["key"], "name": k["name"],
                  "count": k.get("product_count", 0), "fields": k.get("fields", [])}
            KRN_KIND_LIST.append(kk)
            KRN_BY_KIND[(c["id"], k["key"])] = kk
    prods = KRN.get("products", [])
    groups = {}
    for p in prods:
        groups.setdefault(_krn_slug(p["model"]), []).append(p)
    used = set()
    for p in prods:
        s = _krn_slug(p["model"]) or ("p%s" % p["id"])
        if len(groups.get(s, [])) > 1 or s in used:
            s = "%s-%s" % (s, p["id"])
        used.add(s)
        p["_slug"] = s
        p["_path"] = "/krn-semi/%s.html" % s
        KRN_PROD_LIST.append(p)
        KRN_BY_KIND_PRODUCTS.setdefault((p["category"]["id"], p["kind"]["key"]), []).append(p)
    for v in KRN_BY_KIND_PRODUCTS.values():
        v.sort(key=lambda x: x["model"].lower())


_krn_load()


def _krn_updated():
    ts = (KRN or {}).get("data_updated", "")[:10]
    try:
        return _dt.datetime.strptime(ts, "%Y-%m-%d").strftime("%d %b %Y").lstrip("0")
    except Exception:
        return "19 Nov 2026"


def krn_hub_page():
    nprod = KRN["counts"]["products"]
    nkinds = KRN["counts"]["kinds"]
    ncats = KRN["counts"]["categories"]
    nds = sum(1 for p in KRN_PROD_LIST if p.get("datasheet"))
    nstr = "{:,}".format(nprod)
    url = "%s/krn-semi/" % SITE
    title = "KRN SEMI catalogue — %s parts in %d lines | OPOYON" % (nstr, nkinds)
    desc = ("KRN SEMI product catalogue: %s part numbers across %d categories — diodes, ESD protection, "
            "MOSFETs, power management ICs and more, with package and electrical specs."
            % (nstr, ncats))[:158]
    schema = ('<script type="application/ld+json">'
              '{"@context":"https://schema.org","@type":"CollectionPage","name":"KRN SEMI catalogue",'
              '"url":"%s","isPartOf":{"@type":"WebSite","name":"OPOYON","url":"%s/"},'
              '"breadcrumb":{"@type":"BreadcrumbList","itemListElement":['
              '{"@type":"ListItem","position":1,"name":"Home","item":"%s/"},'
              '{"@type":"ListItem","position":2,"name":"Authorized brands","item":"%s/partnered-brands.html"},'
              '{"@type":"ListItem","position":3,"name":"KRN SEMI","item":"%s"}]}}</script>'
              % (url, SITE, SITE, SITE, url))

    cards = []
    for c in KRN["categories"]:
        items = []
        for k in c.get("kinds", []):
            items.append(
                '<li><a href="' + c["id"] + "/" + k["key"] + '.html" style="display:flex;justify-content:space-between;'
                'gap:14px;padding:7px 0;border-bottom:1px solid var(--line);font-size:14px;color:var(--text)">'
                '<span>' + _esc(k["name"]) + '</span><span style="color:var(--muted-2);font-size:12.5px;'
                'white-space:nowrap">' + "{:,}".format(k.get("product_count", 0)) + '</span></a></li>')
        cards.append(
            '<article class="pb-card" id="' + c["id"] + '"><div class="pb-head"><h2>' + _esc(c["name"])
            + '</h2><span class="pb-note">' + "{:,}".format(c.get("product_count", 0)) + ' parts</span></div>'
            '<ul style="list-style:none;padding:0;margin:16px 0 0">' + "".join(items) + '</ul></article>')

    body = _head(title, desc, url, schema, p="../")
    return body + """
{header}

<main>
<section class="page-hero">
  <div class="container">
    <div class="page-hero-inner">
      {crumbs}
      <p class="eyebrow" style="margin-bottom:14px">Authorized brand</p>
      <h1>KRN SEMI</h1>
      <p class="lead" style="margin-top:16px;max-width:740px">
        Diodes, ESD protection, MOSFETs, power management and more — the full KRN SEMI catalogue.
        {n} part numbers with package and electrical specifications; pick a line below or send the
        part numbers straight to our team.
      </p>
      <div class="pdp-chips">
        <span class="pdp-chip"><b>{n}</b> part numbers</span>
        <span class="pdp-chip"><b>{nc}</b> categories</span>
        <span class="pdp-chip"><b>{nk}</b> product lines</span>
        <span class="pdp-chip"><b>{nds}</b> datasheets</span>
      </div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:36px">
  <div class="container">
    <div class="pb-grid">
{cards}
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div style="padding:28px 30px;border:1px solid var(--line);border-radius:14px;background:var(--mist)">
      <h3 style="margin:0 0 8px">Need a quote on KRN SEMI parts?</h3>
      <p style="margin:0;color:var(--muted);font-size:15px;max-width:660px">
        Send the part numbers and quantities. Every line is checked against the KRN SEMI catalogue
        before it is quoted, and the reply carries stock and lead time.
      </p>
      {cta}
    </div>
  </div>
</section>
</main>

{footer}

<script src="{pref}assets/js/main.js" defer></script>
</body>
</html>
""".format(header=header("../", "brands"), footer=footer("../"),
           crumbs=_crumbs("../", [("Authorized brands", "partnered-brands.html"), ("KRN SEMI", None)]),
           n=nstr, nc=ncats, nk=nkinds, nds=nds, cards="\n".join(cards),
           cta=_cta("Send a part number", "../contact.html#rfq", "../"), pref="../")


def krn_kind_page(k):
    prods = KRN_BY_KIND_PRODUCTS.get((k["cat"], k["key"]), [])
    n = len(prods)
    fields = [f for f in k["fields"] if f["key"] != "package"]
    url = "%s/krn-semi/%s/%s.html" % (SITE, k["cat"], k["key"])
    title = "%s — %d KRN SEMI part numbers | OPOYON" % (k["name"], n)
    desc = ("KRN SEMI %s: %d part numbers with package and electrical specifications. "
            "Filter the table and send the lines you need for a quote." % (k["name"], n))[:158]
    schema = ('<script type="application/ld+json">'
              '{"@context":"https://schema.org","@type":"CollectionPage","name":"%s",'
              '"url":"%s","isPartOf":{"@type":"WebSite","name":"OPOYON","url":"%s/"},'
              '"breadcrumb":{"@type":"BreadcrumbList","itemListElement":['
              '{"@type":"ListItem","position":1,"name":"Home","item":"%s/"},'
              '{"@type":"ListItem","position":2,"name":"Authorized brands","item":"%s/partnered-brands.html"},'
              '{"@type":"ListItem","position":3,"name":"KRN SEMI","item":"%s/krn-semi/"},'
              '{"@type":"ListItem","position":4,"name":"%s","item":"%s"}]}}</script>'
              % (k["name"].replace('"', "'"), url, SITE, SITE, SITE, SITE,
                 k["name"].replace('"', "'"), url))

    rows = []
    for p in prods:
        raw = p.get("specs_raw") or {}
        cells = []
        for f in fields:
            v = raw.get(f["key"], "")
            cells.append("<td>" + (_esc(str(v)) if v not in ("", None) else "—") + "</td>")
        ds = p.get("datasheet")
        dsc = ('<td><a href="%s" target="_blank" rel="noopener nofollow">PDF</a></td>' % _esc(ds)
               if ds else "<td>—</td>")
        rows.append('<tr><td style="%s"><a href="../%s.html">%s</a></td><td>%s</td>%s%s</tr>'
                    % (_KRN_MONO, p["_slug"], _esc(p["model"]),
                       _esc(p.get("package") or "—"), "".join(cells), dsc))

    head_th = "<th>Part number</th><th>Package</th>" + "".join(
        "<th>%s</th>" % _esc(f["name"]) for f in fields) + "<th>Datasheet</th>"

    sibs = [x for x in KRN_KIND_LIST if x["cat"] == k["cat"] and x["key"] != k["key"]]
    sib_html = ""
    if sibs:
        sib_html = ('<h2>More in ' + _esc(k["cat_name"]) + '</h2>'
                    '<ul style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));'
                    'gap:8px;list-style:none;padding:0;margin:16px 0 0">'
                    + "".join('<li><a href="%s.html" style="display:block;padding:11px 14px;border:1px solid '
                              'var(--line);border-radius:9px;font-size:14px;color:var(--text)">%s'
                              '<span style="display:block;margin-top:3px;font-size:12.5px;color:var(--muted-2)">'
                              '%d parts</span></a></li>' % (x["key"], _esc(x["name"]), x["count"])
                              for x in sibs) + "</ul>")

    body = _head(title, _esc(desc), url, schema, p="../../")
    return body + """
{header}

<main>
<section class="page-hero">
  <div class="container">
    <div class="page-hero-inner">
      {crumbs}
      <p class="eyebrow" style="margin-bottom:14px">KRN SEMI &nbsp;·&nbsp; {cat_name}</p>
      <h1>{kind_name}</h1>
      <p class="lead" style="margin-top:16px;max-width:700px">
        {n} KRN SEMI part numbers in this line, with package and electrical specifications.
        Filter the table below, then send the lines you need — every line is quoted with stock
        and lead time.
      </p>
    </div>
  </div>
</section>

<section class="section" style="padding-top:36px">
  <div class="container">
    <div class="article-body" style="max-width:none">
      <p style="margin:0 0 14px"><input id="krnFilter" type="search" placeholder="Filter by part number, package or value — {n} parts" style="width:100%;max-width:460px;padding:10px 14px;border:1px solid var(--line);border-radius:10px;font:inherit"></p>
      <div class="table-wrap"><table class="data krn"><thead><tr>{head_th}</tr></thead><tbody>{rows}</tbody></table></div>
      {sib_html}
      <div style="margin-top:46px;padding:26px 28px;border:1px solid var(--line);border-radius:14px;background:var(--mist)">
        <h3 style="margin:0 0 8px">Send a part list for {kind_name}</h3>
        <p style="margin:0;color:var(--muted);font-size:15px">
          One spreadsheet, one quote back — with stock, lead times and alternates flagged.
        </p>
        <div class="hero-actions" style="margin-top:40px"><a class="btn btn--primary" href="../../contact.html#rfq">Request a quote<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2.5 8h11M9.5 4l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a><a class="btn btn--outline" href="../../bom-service.html">Send a BOM instead</a></div>
      </div>
      <p style="margin-top:30px"><a href="../" style="color:var(--teal-800);font-weight:600">All KRN SEMI part numbers</a></p>
    </div>
  </div>
</section>
</main>

{footer}

<script>
(function(){{var i=document.getElementById("krnFilter");if(!i)return;var b=document.querySelector("table.data tbody");if(!b)return;
i.addEventListener("input",function(){{var q=i.value.trim().toLowerCase();var rows=b.rows;
for(var r=0;r<rows.length;r++){{rows[r].style.display=(!q||rows[r].textContent.toLowerCase().indexOf(q)>-1)?"":"none";}}}});}})();
</script>
<script src="{pref}assets/js/main.js" defer></script>
</body>
</html>
""".format(header=header("../../", "brands"), footer=footer("../../"),
           crumbs=_crumbs("../../", [("Authorized brands", "partnered-brands.html"),
                                     ("KRN SEMI", "krn-semi/"), (k["name"], None)]),
           cat_name=_esc(k["cat_name"]), kind_name=_esc(k["name"]), n="{:,}".format(n),
           head_th=head_th, rows="".join(rows), sib_html=sib_html, pref="../../")


def krn_product_page(p):
    model = p["model"]
    pkg = p.get("package") or ""
    cat = p["category"]
    kind = p["kind"]
    specs = p.get("specs") or []
    ds = p.get("datasheet")
    url = SITE + p["_path"]
    nprod = "{:,}".format(KRN["counts"]["products"])
    title = "%s — KRN SEMI %s | OPOYON" % (model, kind["name"])
    desc = _truncate(p.get("description") or "", 155)
    updated = _krn_updated()
    kind_url = "/krn-semi/%s/%s.html" % (cat["id"], kind["key"])
    lead = kind["name"] + ((", " + pkg + " package") if pkg else "")

    import json as _json
    prod_schema = {
        "@context": "https://schema.org", "@type": "Product",
        "sku": model, "mpn": model, "name": model,
        "description": p.get("description") or "",
        "brand": {"@type": "Brand", "name": "KRN SEMI"},
        "category": kind["name"],
        "url": url,
        "additionalProperty": [{"@type": "PropertyValue", "name": s["name"], "value": s["value"]}
                               for s in specs],
    }
    if ds:
        prod_schema["subjectOf"] = {"@type": "CreativeWork", "name": "%s datasheet" % model, "url": ds}
    crumbs_schema = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Authorized brands",
             "item": SITE + "/partnered-brands.html"},
            {"@type": "ListItem", "position": 3, "name": "KRN SEMI", "item": SITE + "/krn-semi/"},
            {"@type": "ListItem", "position": 4, "name": kind["name"], "item": SITE + kind_url},
            {"@type": "ListItem", "position": 5, "name": model, "item": url},
        ],
    }
    schema = ('<script type="application/ld+json">%s</script>\n<script type="application/ld+json">%s</script>'
              % (_json.dumps(prod_schema, ensure_ascii=False), _json.dumps(crumbs_schema, ensure_ascii=False)))

    chips = []
    if pkg:
        chips.append('<span class="pdp-chip">Package <b>%s</b></span>' % _esc(pkg))
    chips.append('<span class="pdp-chip">Line <b>%s</b></span>' % _esc(kind["name"]))
    if ds:
        chips.append('<span class="pdp-chip">Datasheet <b>PDF</b></span>')
    chips_html = '<div class="pdp-chips">%s</div>' % "".join(chips)

    spec_table = ('<h2>Specifications</h2>\n<div class="table-scroll"><table><thead><tr>'
                  '<th>Parameter</th><th>Value</th></tr></thead><tbody>%s</tbody></table></div>'
                  % "".join("<tr><td>%s</td><td>%s</td></tr>" % (_esc(s["name"]), _esc(str(s["value"])))
                            for s in specs))

    rfq = "../contact.html?mpn=%s#rfq" % _q(model)
    if ds:
        ds_html = ('<h2>Datasheet</h2>\n<p>The KRN SEMI datasheet is published as a PDF: '
                   '<a href="%s" target="_blank" rel="noopener nofollow">download the %s datasheet (PDF)</a>.</p>'
                   % (_esc(ds), _esc(model)))
    else:
        ds_html = ('<h2>Datasheet</h2>\n<p>No public datasheet is listed for %s. '
                   '<a href="%s">Ask our team</a> and we will send the datasheet or a cross-reference.</p>'
                   % (_esc(model), rfq))

    others = [x for x in KRN_BY_KIND_PRODUCTS.get((cat["id"], kind["key"]), [])
              if x["_slug"] != p["_slug"]][:12]
    related_html = ""
    if others:
        related_html = ('<h2>Other parts in %s</h2><ul class="pdp-related">%s</ul>'
                        % (_esc(kind["name"]), "".join(
                            '<li><a href="%s.html"><span style="display:block;font-size:14.5px;font-weight:620;'
                            'color:var(--text)">%s</span><span style="display:block;margin-top:4px;font-size:12.5px;'
                            'color:var(--muted)">%s</span></a></li>'
                            % (r["_slug"], _esc(r["model"]), _esc(r.get("package") or "—"))
                            for r in others)))

    ds_btn = ""
    if ds:
        ds_btn = ('<a class="btn btn--outline" href="%s" target="_blank" rel="noopener nofollow">'
                  'Datasheet (PDF)</a>' % _esc(ds))

    aside = """
      <div class="pdp-aside">
        <div class="aside-card">
          <h3 style="margin:0 0 4px;font-size:15px">Get a quote</h3>
          <dl class="pdp-kv">
            <div><dt>Package</dt><dd>{pkg}</dd></div>
            <div><dt>Line</dt><dd>{kind}</dd></div>
            <div><dt>Pricing</dt><dd>Quoted per line</dd></div>
            <div><dt>Datasheet</dt><dd>{ds_kv}</dd></div>
          </dl>
          <div class="pdp-actions">
            <a class="btn btn--primary" href="{rfq}">Request a quote</a>
            {ds_btn}
          </div>
          <p style="margin:14px 0 0;font-size:12.5px;line-height:1.55;color:var(--muted-2)">
            Prices move with allocation and channel stock, so every quote carries a validity window.
          </p>
        </div>
        <div class="aside-card">
          <h3 style="margin:0 0 6px;font-size:15px">KRN SEMI catalogue</h3>
          <p style="margin:0 0 12px;font-size:13.5px;line-height:1.6;color:var(--muted)">
            {n} KRN SEMI part numbers across diodes, protection, MOSFETs and power management.
          </p>
          <a href="../" style="font-size:13.5px;font-weight:600;color:var(--teal-800)">All KRN SEMI parts &rarr;</a>
        </div>
        <div class="aside-card">
          <h3 style="margin:0 0 6px;font-size:15px">In a hurry?</h3>
          <p style="margin:0 0 12px;font-size:13.5px;line-height:1.6;color:var(--muted)">
            Send the whole BOM instead of one line. You get one quote back with alternates and lead times.
          </p>
          <a href="../bom-service.html" style="font-size:13.5px;font-weight:600;color:var(--teal-800)">
            How BOM sourcing works &rarr;</a>
        </div>
      </div>""".format(pkg=_esc(pkg or "—"), kind=_esc(kind["name"]), rfq=rfq, ds_btn=ds_btn,
                        ds_kv="Available (PDF)" if ds else "On request", n=nprod)

    head = _head(title, _esc(desc), url, schema, p="../")
    return head + """
{header}

<main>
<section class="page-hero">
  <div class="container">
    <div class="page-hero-inner">
      {crumbs}
      <p class="eyebrow" style="margin-bottom:12px">KRN SEMI &nbsp;·&nbsp; {kind_name}</p>
      <h1 style="font-size:clamp(30px,4vw,46px);letter-spacing:-.02em">{model}</h1>
      <p class="lead" style="margin-top:12px;max-width:720px">{lead}</p>
      {chips}
    </div>
  </div>
</section>

<section class="section" style="padding-top:32px">
  <div class="container">
    <div class="pdp-grid">
      <div class="article-body">
        <p style="font-size:17.5px">{desc_text}</p>
        {spec_table}
        {ds_html}
        {related_html}
        <p style="margin-top:34px;font-size:12.5px;color:var(--muted-2)">
          Catalogue data published by KRN SEMI, last updated {updated}. Always confirm against the
          current manufacturer datasheet before design freeze.
        </p>
      </div>
      {aside}
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="container">
    <div style="padding:28px 30px;border:1px solid var(--line);border-radius:14px;background:var(--mist)">
      <h3 style="margin:0 0 8px">Need {model} in volume?</h3>
      <p style="margin:0;color:var(--muted);font-size:15px;max-width:640px">
        Send the quantity and the required date. If the exact line is short we come back with the
        closest compatible alternate rather than leaving it blank.
      </p>
      {cta}
    </div>
  </div>
</section>
</main>

{footer}

<script src="../assets/js/main.js" defer></script>
</body>
</html>
""".format(header=header("../", "brands"), footer=footer("../"),
           crumbs=_crumbs("../", [("Authorized brands", "partnered-brands.html"),
                                  ("KRN SEMI", "krn-semi/"), (kind["name"], kind_url),
                                  (model, None)]),
           cat_name=_esc(cat["name"]), kind_name=_esc(kind["name"]), model=_esc(model),
           lead=_esc(lead), chips=chips_html, desc_text=_esc(p.get("description") or ""),
           spec_table=spec_table, ds_html=ds_html, related_html=related_html, updated=updated,
           aside=aside, cta=_cta("Request a quote", rfq, "../"))


if __name__ == "__main__":
    import sys as _sys
    demo = "--demo" in _sys.argv

    total = 0
    for _t in TOPICS:
        total += write(os.path.join("blog", "topic-%s.html" % _t[0]), topic_page(_t))
    total += write("blog.html", blog_index())
    for a in ARTICLES:
        total += write(os.path.join("blog", a["slug"] + ".html"), article_page(a))
    total += write("categories.html", categories_index())
    for c in CATEGORIES:
        total += write(os.path.join("category", c["l1"], c["slug"] + ".html"), category_page(c))
    total += write("partnered-brands.html", partnered_brands_page())
    total += write("product-groups.html", product_groups_page())
    total += write("manufacturers.html", manufacturers_index())
    for b in BRANDS:
        total += write(os.path.join("manufacturer", b["slug"] + ".html"), brand_page(b))
    for p in PRODUCTS:
        total += write(os.path.join("product", p["brand_slug"], p["slug"] + ".html"),
                       product_page(p, demo=False, pref="../../"))

    # KRN SEMI 产品目录（数据来自 krnsemi.com API，见 _build/krn_export.json）
    krn_pages = 0
    if KRN:
        total += write(os.path.join("krn-semi", "index.html"), krn_hub_page())
        krn_pages = 1
        for _k in KRN_KIND_LIST:
            total += write(os.path.join("krn-semi", _k["cat"], _k["key"] + ".html"),
                           krn_kind_page(_k))
            krn_pages += 1
        for _p in KRN_PROD_LIST:
            total += write(os.path.join("krn-semi", _p["_slug"] + ".html"), krn_product_page(_p))
            krn_pages += 1

    # 模板预览：--demo 时用示例数据渲染两份，noindex，供看版式
    demo_products = []
    demo_dir = os.path.join(ROOT, "product", "demo")
    if demo:
        import shutil
        demo_products, demo_report = load_products(
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "products_demo.csv"))
        demo_products = _attach_related(demo_products)
        for p in demo_products:
            total += write(os.path.join("product", "demo", p["brand_slug"], p["slug"] + ".html"),
                           product_page(p, demo=True, pref="../../../"))
    elif os.path.isdir(demo_dir):
        import shutil
        shutil.rmtree(demo_dir)

    total += write("sitemap.xml", sitemap())
    total += write("robots.txt", ROBOTS)
    print("articles: %d | total bytes: %d" % (len(ARTICLES), total))
    print("products:")
    print_report(PRODUCT_REPORT)
    if demo:
        print("  preview pages: %d (noindex, at /product/demo/)" % len(demo_products))
    if krn_pages:
        print("KRN SEMI pages: %d (hub 1 + lines %d + parts %d)"
              % (krn_pages, len(KRN_KIND_LIST), len(KRN_PROD_LIST)))
