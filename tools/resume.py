"""Builds the downloadable resume from the same facts as the site.

    python tools/resume.py           # writes assets/Leonard-Kiprotich-Resume.pdf (needs Google Chrome)
    python tools/resume.py --check   # only checks the resume still agrees with content.py

Names, test counts, status, education and certificates come from content.py, so they can't drift
from the site. The resume's short project lines and stacks live here, because a page of A4 has less
room than a project card. --check fails if a tested project on the site is missing from the resume.
"""
from __future__ import annotations

import hashlib
import shutil
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import content as C  # noqa: E402

PDF = ROOT / "assets" / "Leonard-Kiprotich-Resume.pdf"
# Fingerprint of the page the PDF was printed from, so --check can tell when the PDF is out of date.
STAMP = ROOT / "tools" / "resume.sha256"

# slug: (stack shown on the resume, one line on what it is)
LINES = {
    "duka-pos": ("C#, ASP.NET Core, SQLite",
                 "Point of sale for a small shop: cash and M-Pesa payments, VAT, stock, refunds and an end-of-day report."),
    "deadline-tracker": ("Kotlin, Jetpack Compose, Room, WorkManager",
                         "Android app showing students what's due first, warning of busy weeks, reminding before deadlines."),
    "daraja-starter": ("TypeScript, Node.js, SQLite",
                       "M-Pesa payments through Safaricom's Daraja API: STK Push, verified callbacks, lost callbacks reconciled."),
    "helpdesk": ("Java, Jakarta Servlets, MySQL, Docker",
                 "Staff raise tickets; IT works a queue against service targets that count only working hours."),
    "endpoint-health": ("Python, PowerShell",
                        "Checks Windows and Linux PCs for common IT support problems; one report per office."),
    "onboard-offboard": ("Python, PowerShell, Active Directory",
                         "Creates and removes staff accounts from HR's list, on Linux or Active Directory, logging every step."),
    "snapback": ("Python, AES-256-GCM",
                 "Encrypted, deduplicated Windows and Linux backups with checked restores and ransomware recovery."),
    "ios-config-toolkit": ("Python, Jinja2, Cisco IOS",
                           "Generates hardened configs for every Cisco router and switch from one YAML file, and audits live configs."),
    "lan-inventory": ("Python, asyncio",
                      "Finds every device on an office network and its services, flags risky ones, and reports what changed."),
    "upcheck": ("Node.js, MongoDB, Docker",
                "Checks websites, ports and DNS every minute, alerts on outages, and serves a public status page."),
    "lan-chat": ("Java, TCP and UDP sockets",
                 "Office chat over TCP: rooms, private messages and automatic server discovery, built to survive floods and slow clients."),
    "logsentry": ("Python",
                  "Reads a Linux server's logs and reports who is attacking it, mapped to MITRE ATT&CK techniques."),
    "hardaudit": ("Python, Bash",
                  "Audits how well a Linux server is locked down, with evidence per finding and a reviewed fix script."),
    "mpesa-analyser": ("Python, pandas, pdfplumber",
                       "Reads M-Pesa statement PDFs offline and reports income, spending, charges and Fuliza by month."),
    "kenya-fuel-tracker": ("Python, GitHub Actions",
                           "Daily pipeline collecting EPRA pump prices for 230 towns and Kenya's CPI, with a live dashboard."),
    "food-price-forecasting": ("Common Lisp",
                               "Three forecasting models written from scratch to predict Nairobi maize, cooking oil and bread prices."),
}

GROUPS = [
    ("Apps", ["duka-pos", "deadline-tracker", "daraja-starter", "helpdesk"]),
    ("IT support", ["endpoint-health", "onboard-offboard", "snapback"]),
    ("Networking and security", ["ios-config-toolkit", "lan-inventory", "upcheck", "lan-chat", "logsentry", "hardaudit"]),
    ("Data", ["mpesa-analyser", "kenya-fuel-tracker", "food-price-forecasting"]),
]

SKILLS = [
    ("Languages", "Python, Java, Kotlin, C#, TypeScript and JavaScript, SQL, PowerShell, Bash, Common Lisp"),
    ("Software", "ASP.NET Core, Jetpack Compose, Room, Node.js, Express, Jakarta Servlets, Django, React Native, Next.js, Supabase"),
    ("Data", "pandas, MySQL, MongoDB, SQLite, spreadsheets and pivot tables, data cleaning, visualisation, time-series forecasting"),
    ("IT and networking", "Windows and Linux administration, Active Directory, routing and switching (VLANs, OSPF, ACLs, NAT), "
                          "firewalls, network defense, backups, endpoint security"),
    ("Practice", "Automated testing (pytest, JUnit, xUnit, Robolectric, node:test), GitHub Actions CI, Docker, Git"),
]

SPRINT = ("Independent app developer", "Apr 2026 to Jun 2026", [
    "Set myself the challenge of building and shipping 20 apps in three months, working with Kotlin, React Native, Expo, Next.js and Supabase.",
    "Took an Android app through Google Play's testing requirement (12 testers for 14 days) and integrated AdMob.",
])

UNITS = ("Advanced Java, Advanced Application Programming (C#), Network Programming, Distributed Systems, Advanced Databases, "
         "Software Testing, Advanced Software Engineering, Mobile Programming, Programming for Data Science and AI Programming")


def projects() -> dict[str, dict]:
    return {p["slug"]: p for p in C.PROJECTS}


def problems() -> list[str]:
    """Ways the resume no longer matches the site."""
    by_slug = projects()
    listed = [s for _, slugs in GROUPS for s in slugs]
    out = [f"resume lists {s}, which isn't on the site" for s in listed if s not in by_slug]
    out += [f"resume has no line for {s}" for s in listed if s not in LINES]
    out += [f"{p['slug']} has {p['tests']} tests on the site but isn't on the resume"
            for p in C.PROJECTS if p.get("tests") and p["slug"] not in listed]
    if not PDF.exists():
        out.append("assets/Leonard-Kiprotich-Resume.pdf is missing: run python tools/resume.py")
    elif not out and (not STAMP.exists() or STAMP.read_text().strip() != fingerprint()):
        out.append("the site changed since the resume PDF was printed: run python tools/resume.py")
    return out


def fingerprint() -> str:
    return hashlib.sha256(html().encode("utf-8")).hexdigest()


def html() -> str:
    by_slug = projects()
    tested = [by_slug[s] for _, slugs in GROUPS for s in slugs if by_slug[s].get("tests")]
    total = sum(p["tests"] for p in tested)
    e = escape
    contact = "".join([
        "<span>Nairobi, Kenya</span>",
        f'<a href="mailto:{e(C.EMAIL)}">{e(C.EMAIL)}</a>',
        f'<a href="{e(C.SITE)}">{e(C.SITE.removeprefix("https://"))}</a>',
        f'<a href="{e(C.GITHUB)}">{e(C.GITHUB.removeprefix("https://"))}</a>',
        f'<a href="{e(C.LINKEDIN)}">{e(C.LINKEDIN.removeprefix("https://www.").rstrip("/"))}</a>',
    ])
    profile = (
        "BSc Software Development student at KCA University, with a background in IT support, networking and data "
        "analysis. I build tools that keep small offices secure and running, such as security audits, backups, account "
        "management and uptime monitoring, and apps for Kenya, including a point-of-sale system, M-Pesa payments and an "
        f"Android app. Each of my {len(tested)} recent projects has its own automated tests, {total} in all, run by CI on "
        f"every change. {C.PERSON['status']}."
    )
    skills = "".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a, b in SKILLS)
    rows = []
    for heading, slugs in GROUPS:
        rows.append(f"<h3>{e(heading)}</h3>")
        for s in slugs:
            p = by_slug[s]
            stack, line = LINES[s]
            meta = f'{p["tests"]} tests' if p.get("tests") else e(p.get("team", ""))
            if not p.get("tests") and p.get("team", "Solo") == "Solo":
                meta = ""
            rows.append(
                f'<div class="item"><div class="line"><span><span class="name">{e(p["name"])}</span> '
                f'<span class="stack">{e(stack)}</span></span><span class="meta">{meta}</span></div>'
                f'<p class="desc">{e(line)}</p></div>')
    name, dates, bullets = SPRINT
    experience = (f'<div class="item"><div class="line"><span class="name">{e(name)}</span><span class="meta">{e(dates)}</span></div>'
                  "<ul>" + "".join(f"<li>{e(b)}</li>" for b in bullets) + "</ul></div>")
    edu_dates, edu_title, _ = C.EDUCATION[0]
    education = (f'<div class="item"><div class="line"><span><span class="name">{e(edu_title)}</span> '
                 f'<span class="stack">KCA University, Nairobi</span></span><span class="meta">{e(edu_dates)}</span></div>'
                 f'<p class="desc">Relevant units: {e(UNITS)}.</p></div>')
    cisco = "; ".join(n for n, issuer, *_ in C.CERTS if issuer == "Cisco")
    google = [(n, d) for n, issuer, d, *_ in C.CERTS if issuer == "Google"]
    it_support = [d for n, d in google if n.startswith("IT Support")]
    analytics = [d for n, d in google if not n.startswith("IT Support")]
    certs = (
        f"<dt>Cisco NetAcad</dt><dd>{e(cisco)} (Jan to Feb 2025)</dd>"
        f"<dt>Google, Coursera</dt><dd>IT Support Professional Certificate ({e(it_support[0])}); "
        f"{len(analytics)} courses of the Data Analytics certificate, from Foundations to Analyze Data (Feb to Mar 2025)</dd>"
    )
    css = (ROOT / "tools" / "resume.css").read_text(encoding="utf-8") + ".nb { white-space: nowrap; }\n"
    return keep_whole(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{e(C.PERSON["name"])}, Resume</title>
<style>{css}</style></head><body>
<header><h1>{e(C.PERSON["name"])}</h1><p class="role">Junior Developer, IT Support and Data Analysis</p><p class="contact">{contact}</p></header>
<section><h2>Profile</h2><p>{e(profile)}</p></section>
<section><h2>Skills</h2><dl class="skills">{skills}</dl></section>
<section><h2>Projects</h2><p class="lead">On GitHub, with write-ups at {e(C.SITE.removeprefix("https://"))}. Built in 2026, solo unless noted.</p>{"".join(rows)}</section>
<section><h2>Experience</h2>{experience}</section>
<section><h2>Education</h2>{education}</section>
<section><h2>Certifications</h2><dl class="skills">{certs}</dl></section>
</body></html>""")


def keep_whole(page: str) -> str:
    """Stop a line break from splitting M-Pesa at its hyphen."""
    head, body = page.split("<body>", 1)
    return head + "<body>" + body.replace("M-Pesa", '<span class="nb">M-Pesa</span>')


def chrome() -> str:
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        if path := shutil.which(name):
            return path
    sys.exit("Google Chrome or Chromium is needed to print the PDF.")


def main() -> int:
    if "--check" in sys.argv:
        found = problems()
        for line in found:
            print(line)
        return 1 if found else 0
    found = [p for p in problems() if "run python tools/resume.py" not in p]
    if found:
        print("\n".join(found))
        return 1
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "resume.html"
        page.write_text(html(), encoding="utf-8")
        subprocess.run([chrome(), "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={PDF}", page.as_uri()], check=True, capture_output=True)
    STAMP.write_text(fingerprint() + "\n")
    print(f"Wrote {PDF.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
