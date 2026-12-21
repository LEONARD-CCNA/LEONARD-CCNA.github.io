"""Builds the site from tools/content.py.

    python tools/build.py

Writes index.html, 404.html and projects/<slug>/index.html. CI runs this and fails if the
committed pages are out of date, so content.py is the one place to change what the site says.
"""
from __future__ import annotations

import hashlib
import html
import json
import re
from pathlib import Path

import content as C

ROOT = Path(__file__).resolve().parent.parent
VLAN = {v["id"]: v for v in C.VLANS}
RESUME = "/assets/Leonard-Kiprotich-Resume.pdf"

# Host names on the network map and in the terminal.
HOSTNAMES = {
    "logsentry": "logsentry", "lan-inventory": "lan-inventory", "ios-config-toolkit": "ios-config-toolkit",
    "endpoint-health": "endpoint-health", "onboard-offboard": "onboard-offboard", "snapback": "snapback",
    "food-price-forecasting": "food-prices", "hardaudit": "hardaudit", "helpdesk": "helpdesk", "upcheck": "upcheck", "mpesa-analyser": "mpesa-analyser", "kenya-fuel-tracker": "fuel-tracker", "daraja-starter": "daraja", "deadline-tracker": "deadlines", "duka-pos": "duka-pos", "lan-chat": "lan-chat", "hikers-home": "hikers-home",
    "support-chatbot": "chatbot", "acilah": "acilah", "first-portfolio": "first-site",
    "mysql-labs": "mysql-labs", "data-science-labs": "ds-labs", "git-assignment": "git-basics",
}


def e(text) -> str:
    return html.escape(str(text), quote=True)


def fmt(text: str) -> str:
    """Escape, then turn `code` into <code>."""
    parts = str(text).split("`")
    return "".join(f"<code>{e(p)}</code>" if i % 2 else e(p) for i, p in enumerate(parts))


def asset_version(*paths: str) -> str:
    h = hashlib.sha256()
    for p in paths:
        h.update((ROOT / p).read_bytes())
    return h.hexdigest()[:10]


def ext(url: str) -> str:
    return ' target="_blank" rel="noopener"' if url.startswith("http") and not url.startswith(C.SITE + "/#") else ""


def hosts():
    """Every project and earlier piece of work, as hosts on the map, grouped by VLAN."""
    out = []
    for p in C.PROJECTS:
        out.append({
            "slug": p["slug"], "host": HOSTNAMES[p["slug"]], "name": p["name"], "title": p["title"],
            "vlan": p["vlan"], "oneliner": p["oneliner"], "proof": p["proof"], "ci": p["ci"],
            "url": f"/projects/{p['slug']}/", "kind": p["kind"], "stack": p["stack"], "year": p["year"],
            "code": p["links"][0][1], "featured": True,
        })
    for p in C.EARLIER:
        out.append({
            "slug": p["slug"], "host": HOSTNAMES[p["slug"]], "name": p["name"], "title": p["name"],
            "vlan": p["vlan"], "oneliner": p["oneliner"], "proof": "Earlier work", "ci": False,
            "url": p["url"], "kind": "Earlier work", "stack": [p["stack"]], "year": p["year"],
            "code": p["url"], "featured": False,
        })
    return out


# ---------------------------------------------------------------- shared page parts

FONTS = """<link rel="preload" href="/assets/fonts/archivo.woff" as="font" type="font/woff" crossorigin />"""


def head(title: str, description: str, path: str, css_v: str, extra: str = "") -> str:
    url = C.SITE + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}" />
  <meta name="author" content="Leonard Kiprotich" />
  <link rel="canonical" href="{e(url)}" />
  <meta name="theme-color" content="#0E1A2E" />
  <meta name="color-scheme" content="dark" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(description)}" />
  <meta property="og:url" content="{e(url)}" />
  <meta property="og:image" content="{C.SITE}/assets/og.png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  {FONTS}
  <link rel="stylesheet" href="/css/site.css?v={css_v}" />
{extra}</head>
"""


def header(home: bool) -> str:
    pre = "" if home else "/"
    return f"""<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="wordmark" href="/" aria-label="Leonard Kiprotich, home"><span class="wordmark-led" aria-hidden="true"></span>Leonard Kiprotich</a>
      <nav aria-label="Sections">
        <a href="{pre}#network">Network</a>
        <a href="{pre}#work">Projects</a>
        <a class="nav-optional" href="{pre}#learning">Learning</a>
        <a class="nav-optional" href="{pre}#certificates">Certificates</a>
        <a class="nav-contact" href="{pre}#contact">Contact</a>
      </nav>
    </div>
  </header>
"""


def footer(js: list[str]) -> str:
    scripts = "\n".join(f'  <script src="{s}" defer></script>' for s in js)
    return f"""  <footer class="site-footer">
    <div class="wrap footer-inner">
      <p>Leonard Kiprotich, Nairobi. Built by hand and generated with a small Python script; the source is <a href="https://github.com/LEONARD-CCNA/LEONARD-CCNA.github.io" target="_blank" rel="noopener">on GitHub</a>.</p>
      <p><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p>
    </div>
  </footer>
{scripts}
</body>
</html>
"""


# ---------------------------------------------------------------- network map

def topology_svg(all_hosts) -> str:
    W, H = 800, 470
    core_x, core_y = W / 2, 46
    sw_y = 150
    cols = {v["id"]: 80 + i * 160 for i, v in enumerate(C.VLANS)}
    parts = [f'<svg class="topology" id="topology" viewBox="0 0 {W} {H}" role="group" aria-labelledby="topology-title">',
             '<title id="topology-title">Network map: my projects as hosts on five VLANs</title>',
             '<g class="links" aria-hidden="true">']
    by_vlan = {v["id"]: [h for h in all_hosts if h["vlan"] == v["id"]] for v in C.VLANS}
    for vid, cx in cols.items():
        parts.append(f'<path class="link link-uplink" id="up-{vid}" data-cable="{VLAN[vid]["key"]}" d="M{core_x},{core_y + 18} L{cx},{sw_y - 18}" />')
        hs = by_vlan[vid]
        bx = cx - 58
        last = 222 + (len(hs) - 1) * 40
        parts.append(f'<path class="link link-bus" data-cable="{VLAN[vid]["key"]}" d="M{bx},{sw_y + 18} L{bx},{last}" />')
    parts.append("</g>")
    # core router
    parts.append(f'''<g class="core" aria-hidden="true">
<rect x="{core_x - 78}" y="{core_y - 18}" width="156" height="36" rx="4" />
<text x="{core_x}" y="{core_y + 5}" text-anchor="middle">leokip-core</text>
</g>''')
    for v in C.VLANS:
        cx = cols[v["id"]]
        parts.append(f'''<g class="switch" data-vlan="{v["id"]}" data-cable="{v["key"]}" aria-hidden="true">
<rect x="{cx - 64}" y="{sw_y - 18}" width="128" height="36" rx="4" />
<text class="sw-id" x="{cx}" y="{sw_y - 2}" text-anchor="middle">VLAN {v["id"]}</text>
<text class="sw-name" x="{cx}" y="{sw_y + 12}" text-anchor="middle">{e(v["name"])}</text>
</g>''')
        bx = cx - 58
        for i, h in enumerate(by_vlan[v["id"]]):
            y = 222 + i * 40
            cls = "host" + (" is-up" if h["ci"] else "") + ("" if h["featured"] else " is-earlier")
            label = f'{h["name"]}: {h["oneliner"]}'
            parts.append(f'''<a class="{cls}" href="{e(h["url"])}"{ext(h["url"])} data-host="{e(h["host"])}" data-vlan="{v["id"]}" aria-label="{e(label)}">
<rect class="host-hit" x="{bx - 12}" y="{y - 15}" width="132" height="30" rx="4" />
<path class="link link-stub" data-cable="{v["key"]}" d="M{bx},{y} L{bx + 6},{y}" />
<circle class="host-led" cx="{bx + 6}" cy="{y}" r="6" />
<text x="{bx + 20}" y="{y + 4}">{e(h["host"])}</text>
</a>''')
    parts.append('<g class="packets" aria-hidden="true"></g>')
    parts.append("</svg>")
    return "\n".join(parts)


def topology_tree(all_hosts) -> str:
    rows = []
    for v in C.VLANS:
        items = "".join(
            f'<li><a class="tree-host{" is-up" if h["ci"] else ""}" href="{e(h["url"])}"{ext(h["url"])} data-host="{e(h["host"])}">'
            f'<span class="tree-led" aria-hidden="true"></span><span class="tree-name">{e(h["host"])}</span>'
            f'<span class="tree-desc">{e(h["oneliner"])}</span></a></li>'
            for h in all_hosts if h["vlan"] == v["id"])
        rows.append(f'<li data-cable="{v["key"]}"><p class="tree-vlan"><span>VLAN {v["id"]}</span> {e(v["name"])}</p><ul>{items}</ul></li>')
    return f'<ul class="map-tree" aria-label="Projects by VLAN">{"".join(rows)}</ul>'


# ---------------------------------------------------------------- home page

def project_card(p) -> str:
    v = VLAN[p["vlan"]]
    led = '<span class="led led-up" aria-hidden="true"></span>CI passing' if p["ci"] else '<span class="led" aria-hidden="true"></span>No automated tests'
    if p["slug"] in ("food-price-forecasting",):
        led = '<span class="led" aria-hidden="true"></span>Evaluated on real data'
    if p["slug"] == "hikers-home":
        led = '<span class="led led-up" aria-hidden="true"></span>APK built by CI'
    return f'''<li class="card" data-vlan="{v["key"]}">
  <a class="card-link" href="/projects/{p["slug"]}/">
    <p class="card-vlan">VLAN {v["id"]}, {e(v["name"])}</p>
    <h3 class="card-name">{e(p["name"])}</h3>
    <p class="card-title">{e(p["title"])}</p>
    <p class="card-desc">{e(p["oneliner"])}</p>
    <p class="card-proof">{e(p["proof"])}</p>
    <p class="card-foot"><span class="card-status">{led}</span><span class="card-stack">{e(", ".join(p["stack"][:3]))}</span></p>
  </a>
</li>'''


def earlier_item(p) -> str:
    v = VLAN[p["vlan"]]
    return f'''<li class="earlier-item" data-vlan="{v["key"]}">
  <a href="{e(p["url"])}" target="_blank" rel="noopener">{e(p["name"])}</a>
  <p>{e(p["oneliner"])}</p>
  <p class="earlier-meta">{e(p["stack"])}, {p["year"]}</p>
</li>'''


def learning_section() -> str:
    uses: dict[str, list] = {k: [] for k in C.COURSES}
    for p in C.PROJECTS:
        for key, where in p["practised"]:
            uses[key].append((p["name"], f'/projects/{p["slug"]}/', where))
    for p in C.EARLIER:
        for key in p.get("courses", []):
            uses[key].append((p["name"], p["url"], ""))
    groups = []
    for provider in ("KCA University", "Cisco", "Google"):
        rows = []
        for key, (prov, name) in C.COURSES.items():
            if prov != provider or not uses[key]:
                continue
            chips = "".join(
                f'<li><a href="{e(u)}"{ext(u)}' + (f' title="{e(w)}"' if w else "") + f'>{e(n)}</a></li>'
                for n, u, w in uses[key])
            rows.append(f'<li class="course"><p class="course-name">{e(name)}</p><ul class="chips">{chips}</ul></li>')
        groups.append(f'<div class="course-group"><h3>{e(provider)}</h3><ul class="courses">{"".join(rows)}</ul></div>')
    return "\n".join(groups)


def certs_html() -> str:
    rows = []
    for name, issuer, date, where, url in C.CERTS:
        rows.append(f'''<li>
  <p class="cert-name">{e(name)}</p>
  <p class="cert-meta">{e(issuer)}, {e(date)}</p>
  <a class="cert-link" href="{e(url)}" target="_blank" rel="noopener" aria-label="Verify {e(name)} on {e(where)}">Verify on {e(where)}</a>
</li>''')
    return "\n".join(rows)


def console_data(all_hosts) -> str:
    data = {
        "vlans": C.VLANS,
        "hosts": all_hosts,
        "email": C.EMAIL,
        "github": C.GITHUB,
        "linkedin": C.LINKEDIN,
        "skills": C.SKILLS,
        "certs": [{"name": c[0], "issuer": c[1], "date": c[2], "url": c[4]} for c in C.CERTS],
        "education": C.EDUCATION,
        "person": C.PERSON,
    }
    raw = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return raw.replace("</", "<\\/")


def build_home(css_v: str, js_v: str) -> str:
    all_hosts = hosts()
    n_hosts = len(all_hosts)
    n_ci = sum(1 for h in all_hosts if h["ci"])
    filters = '<button type="button" class="filter" aria-pressed="true" data-filter="all">All</button>' + "".join(
        f'<button type="button" class="filter" aria-pressed="false" data-filter="{v["key"]}">{e(v["name"])}</button>' for v in C.VLANS)
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "Person", "name": "Leonard Kiprotich",
        "url": C.SITE + "/", "image": C.SITE + "/assets/leonard.jpg", "jobTitle": "Software developer",
        "email": "mailto:" + C.EMAIL,
        "address": {"@type": "PostalAddress", "addressLocality": "Nairobi", "addressCountry": "KE"},
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "KCA University"},
        "sameAs": [C.GITHUB, C.LINKEDIN],
    }, indent=2)
    extra = f'  <script type="application/ld+json">\n{ld}\n  </script>\n'
    title = "Leonard Kiprotich | IT support, networking, data and software"
    desc = ("Leonard Kiprotich is a developer in Nairobi, Kenya, with a background in IT support, networking and "
            "data analysis. Projects, the courses behind them, certificates and contact details.")
    about = "".join(f"<p>{e(p)}</p>" for p in C.ABOUT)
    skills = "".join(
        f'<div class="skill-group"><h3>{e(g)}</h3><ul>{"".join(f"<li>{e(s)}</li>" for s in items)}</ul></div>'
        for g, items in C.SKILLS)
    edu = "".join(f'<li><p class="edu-when">{e(w)}</p><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for w, t, d in C.EDUCATION)
    cards = "\n".join(project_card(p) for p in C.PROJECTS)
    earlier = "\n".join(earlier_item(p) for p in C.EARLIER)

    return head(title, desc, "/", css_v, extra) + header(True) + f"""
  <main id="main">
    <section class="hero wrap" aria-labelledby="hero-title">
      <div class="hero-text">
        <p class="availability"><span class="led led-up" aria-hidden="true"></span>{e(C.PERSON["status"])}</p>
        <h1 id="hero-title">{e(C.PERSON["headline"])}</h1>
        <p class="hero-lede">{e(C.PERSON["lede"])}</p>
        <div class="actions">
          <a class="button button-primary" href="{RESUME}" download>Download my resume<span class="button-note">PDF, 2 pages</span></a>
          <a class="button" href="#work">See the projects</a>
          <a class="button" href="mailto:{C.EMAIL}">Email me</a>
        </div>
        <p class="hero-links"><a href="{C.GITHUB}" target="_blank" rel="noopener">GitHub</a><a href="{C.LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></p>
      </div>
      <aside class="id-card" aria-label="At a glance">
        <img src="/assets/leonard.jpg" width="640" height="800" alt="Portrait of Leonard Kiprotich" />
        <dl class="id-rows">
          <div><dt>Location</dt><dd>Nairobi, Kenya</dd></div>
          <div><dt>Local time</dt><dd><time id="nairobi-time">EAT, UTC+3</time></dd></div>
          <div><dt>Studies</dt><dd>{e(C.PERSON["graduating"])}</dd></div>
        </dl>
      </aside>
    </section>

    <section class="console-band" id="network" aria-labelledby="network-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="network-title">My work, as a network</h2>
          <p>Every project is a host. Projects sit on VLANs by the kind of work, the way an office network separates its departments. Point at a host to see what it is, or use the terminal.</p>
        </div>
        <div class="console">
          <div class="console-bar">
            <p class="console-name">leokip-core</p>
            <p><span class="led led-up" aria-hidden="true"></span>{n_hosts} hosts up</p>
            <p>{len(C.VLANS)} VLANs</p>
            <p class="console-optional">{n_ci} tested or built on every push</p>
          </div>
          <div class="console-body">
            <figure class="map">
              {topology_svg(all_hosts)}
              {topology_tree(all_hosts)}
              <figcaption class="map-info" id="map-info" aria-live="polite">
                <span class="map-legend"><span class="led led-up" aria-hidden="true"></span>Tests or builds run on every push</span>
                <span class="map-legend"><span class="led" aria-hidden="true"></span>No automated checks</span>
              </figcaption>
            </figure>
            <div class="terminal" id="terminal">
              <div class="term-output" id="term-output" role="log" aria-live="polite" aria-label="Terminal output">
                <p>Welcome to leokip-core. Type <kbd>help</kbd> to see what you can do here, or pick a command below.</p>
              </div>
              <form class="term-form" id="term-form" autocomplete="off">
                <label for="term-input"><span class="term-prompt">leonard@nairobi:~$</span><span class="visually-hidden">Command</span></label>
                <input id="term-input" name="cmd" type="text" spellcheck="false" autocapitalize="off" enterkeyhint="send" />
              </form>
              <div class="term-chips" aria-label="Suggested commands">
                <button type="button" data-cmd="help">help</button>
                <button type="button" data-cmd="show vlan brief">show vlan brief</button>
                <button type="button" data-cmd="ping snapback">ping snapback</button>
                <button type="button" data-cmd="whoami">whoami</button>
                <button type="button" data-cmd="contact">contact</button>
              </div>
              <noscript><p class="term-noscript">The terminal needs JavaScript. Everything it shows is also on this page.</p></noscript>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="wrap section" id="work" aria-labelledby="work-title">
      <div class="section-head section-head-row">
        <div>
          <h2 id="work-title">Projects</h2>
          <p>{len(C.PROJECTS)} projects, each with its own write-up and code. The tools come with tests that run on every change.</p>
        </div>
        <div class="filters" role="group" aria-label="Show projects by VLAN">{filters}</div>
      </div>
      <ul class="cards" id="cards">
{cards}
      </ul>
      <p class="filter-empty" id="filter-empty" hidden>No projects on this VLAN yet.</p>
      <div class="earlier">
        <h3>Earlier projects and coursework</h3>
        <p class="earlier-note">Where I started: university work, course labs and my first site.</p>
        <ul class="earlier-list" id="earlier">
{earlier}
        </ul>
      </div>
    </section>

    <section class="band" id="learning" aria-labelledby="learning-title">
      <div class="wrap">
        <div class="section-head">
          <h2 id="learning-title">Where each project comes from</h2>
          <p>I build to practise what I study. Each course below links to the projects that put it to work.</p>
        </div>
        <div class="learning">
          <div class="about prose">{about}</div>
          <div class="course-groups">
{learning_section()}
          </div>
        </div>
      </div>
    </section>

    <section class="wrap section" id="skills" aria-labelledby="skills-title">
      <div class="section-head"><h2 id="skills-title">Skills</h2></div>
      <div class="skills">{skills}</div>
    </section>

    <section class="wrap section" id="certificates" aria-labelledby="certs-title">
      <div class="section-head">
        <h2 id="certs-title">Education and certificates</h2>
        <p>Every certificate links to the issuer's page, where you can check it's real.</p>
      </div>
      <ol class="education">{edu}</ol>
      <ul class="certs">
{certs_html()}
      </ul>
    </section>

    <section class="contact" id="contact" aria-labelledby="contact-title">
      <div class="wrap">
        <h2 id="contact-title">Let's talk</h2>
        <p class="contact-lede">I'm looking for an industrial attachment from January 2027, and for entry-level IT support, data and developer roles in Nairobi or remote. Email is the fastest way to reach me.</p>
        <p class="contact-email"><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p>
        <div class="actions">
          <button type="button" class="button button-primary copy" data-copy="{C.EMAIL}">Copy email</button>
          <a class="button" href="{RESUME}" download>Download my resume</a>
          <a class="button" href="{C.LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
          <a class="button" href="{C.GITHUB}" target="_blank" rel="noopener">GitHub</a>
        </div>
        <p class="copy-status" role="status"></p>
      </div>
    </section>
  </main>

  <script type="application/json" id="console-data">{console_data(all_hosts)}</script>
""" + footer([f"/js/site.js?v={js_v}", f"/js/console.js?v={js_v}"])


# ---------------------------------------------------------------- project pages

def build_project(p, prev_p, next_p, css_v: str, js_v: str) -> str:
    v = VLAN[p["vlan"]]
    path = f"/projects/{p['slug']}/"
    links = "".join(
        f'<a class="button{" button-primary" if i == 0 else ""}" href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
        for i, (t, u) in enumerate(p["links"]))
    facts = [("Year", str(p["year"])), ("Team", p["team"]), ("Built with", ", ".join(p["stack"])), ("Proof", p["proof"])]
    facts_html = "".join(f"<div><dt>{e(k)}</dt><dd>{e(val)}</dd></div>" for k, val in facts)

    sections = []
    if p["image"]:
        demo = p["links"][1][1] if len(p["links"]) > 1 else p["links"][0][1]
        caption = p.get("caption", ("Open the full example report", ", generated by the tool from its sample data."))
        sections.append(f'''<figure class="shot">
  <div class="shot-bar" aria-hidden="true"><span></span><span></span><span></span></div>
  <img src="/assets/projects/{p["image"]}.webp" width="1400" height="{IMAGE_SIZES[p["image"]]}" alt="{e(p["image_alt"])}" loading="lazy" />
  <figcaption><a href="{e(demo)}" target="_blank" rel="noopener">{e(caption[0])}</a>{e(caption[1])}</figcaption>
</figure>''')
    sections.append(f'<section class="detail"><h2>The problem</h2><div class="detail-body prose"><p>{fmt(p["why"])}</p></div></section>')
    feats = "".join(f"<li>{fmt(f)}</li>" for f in p["features"])
    sections.append(f'<section class="detail"><h2>What it does</h2><div class="detail-body"><ul class="ticks">{feats}</ul></div></section>')
    if p["how"]:
        steps = "".join(f'<li><h3>{e(t)}</h3><p>{fmt(d)}</p></li>' for t, d in p["how"])
        sections.append(f'<section class="detail"><h2>How it works</h2><div class="detail-body"><ol class="steps">{steps}</ol></div></section>')
    if p["sample"]:
        label = "Results" if p["slug"] == "food-price-forecasting" else ("The API" if p["slug"] == "support-chatbot" else "Try it")
        sections.append(f'<section class="detail"><h2>{label}</h2><div class="detail-body"><pre class="sample" tabindex="0"><code>{e(p["sample"])}</code></pre></div></section>')
    if p["practised"]:
        rows = "".join(
            f'<tr><th scope="row"><span class="provider">{e(C.COURSES[k][0])}</span> {e(C.COURSES[k][1])}</th><td>{fmt(w)}</td></tr>'
            for k, w in p["practised"])
        sections.append(f'''<section class="detail"><h2>What I practised</h2><div class="detail-body">
<table class="practised"><thead><tr><th scope="col">Course</th><th scope="col">Where it shows up</th></tr></thead><tbody>{rows}</tbody></table>
</div></section>''')
    if p["limits"]:
        lim = "".join(f"<li>{fmt(x)}</li>" for x in p["limits"])
        sections.append(f'<section class="detail"><h2>Known limits</h2><div class="detail-body"><ul class="limits">{lim}</ul></div></section>')

    pager = f'''<nav class="pager wrap" aria-label="More projects">
  <a href="/projects/{prev_p["slug"]}/"><span>Previous</span>{e(prev_p["name"])}</a>
  <a href="/#work"><span>All</span>Projects</a>
  <a href="/projects/{next_p["slug"]}/"><span>Next</span>{e(next_p["name"])}</a>
</nav>'''

    title = f'{p["name"]}: {p["title"]} | Leonard Kiprotich'
    return head(title, p["oneliner"], path, css_v) + header(False) + f"""
  <main id="main" class="project" data-cable="{v["key"]}">
    <article>
      <header class="project-hero wrap">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/#work">Projects</a><span aria-hidden="true">/</span><span aria-current="page">{e(p["name"])}</span></nav>
        <p class="project-kind"><span class="tag">VLAN {v["id"]}, {e(v["name"])}</span> {e(p["kind"])}</p>
        <h1>{e(p["name"])}</h1>
        <p class="project-title">{e(p["title"])}</p>
        <p class="project-lede">{e(p["summary"])}</p>
        <div class="actions">{links}</div>
        <dl class="facts">{facts_html}</dl>
      </header>
      <div class="wrap project-body">
        {"".join(sections)}
      </div>
    </article>
    {pager}
  </main>
""" + footer([f"/js/site.js?v={js_v}"])


def build_404(css_v: str, js_v: str) -> str:
    return head("Page not found | Leonard Kiprotich", "This page doesn't exist.", "/404.html", css_v) + header(False) + """
  <main id="main" class="notfound wrap">
    <pre class="sample" aria-hidden="true"><code>$ ping this-page
ping: this-page: Name or service not known</code></pre>
    <h1>This page isn't on the network</h1>
    <p>The address may be mistyped, or the page has moved.</p>
    <div class="actions"><a class="button button-primary" href="/">Go to the home page</a><a class="button" href="/#work">See the projects</a></div>
  </main>
""" + footer([])


IMAGE_SIZES: dict[str, int] = {}


def main() -> None:
    from PIL import Image
    for p in C.PROJECTS:
        if p["image"]:
            with Image.open(ROOT / "assets" / "projects" / f"{p['image']}.webp") as im:
                IMAGE_SIZES[p["image"]] = round(im.height * 1400 / im.width)
    css_v = asset_version("css/site.css")
    js_v = asset_version("js/site.js", "js/console.js")
    (ROOT / "index.html").write_text(build_home(css_v, js_v), encoding="utf-8")
    (ROOT / "404.html").write_text(build_404(css_v, js_v), encoding="utf-8")
    n = len(C.PROJECTS)
    for i, p in enumerate(C.PROJECTS):
        out = ROOT / "projects" / p["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build_project(p, C.PROJECTS[i - 1], C.PROJECTS[(i + 1) % n], css_v, js_v), encoding="utf-8")
    print(f"Built index.html, 404.html and {n} project pages.")


if __name__ == "__main__":
    main()
