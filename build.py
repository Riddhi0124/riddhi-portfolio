"""Builds site/index.html. Edit the content lists below, then run: python3 build.py <logo-source-dir>"""
import html, pathlib, re, sys

ROOT = pathlib.Path(__file__).parent
SITE = ROOT
E = html.escape

# Put a photo at img/riddhi.jpg and rebuild; until then the cover shows initials.
PHOTO = SITE / "img" / "riddhi.jpg"


def logos():
    """Company marks, cached in site/img/logos so later builds need no source dir."""
    out = SITE / "img" / "logos"
    if len(sys.argv) > 1:
        src = pathlib.Path(sys.argv[1])
        h = re.search(r"<svg.*?</svg>", (src / "h.html").read_text(), re.S).group(0)
        h = re.sub(r'\sclass="[^"]*"', "", h).replace("currentColor", "#fff")
        (out / "hadrian.svg").write_text(h)
        (out / "juvare.svg").write_text((src / "juvare.svg").read_text().replace("mix-blend-mode:difference", ""))
        a = (src / "amazon.svg").read_text().replace("<svg ", '<svg fill="#111" ', 1)
        (out / "amazon.svg").write_text(a)


ARROW = '<svg viewBox="0 0 16 16" width="12" height="12" aria-hidden="true"><path d="M4 12 12 4M5 4h7v7" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'


def a(url, label, cls=""):
    return f'<a class="{cls}" href="{E(url)}" target="_blank" rel="noopener">{E(label)} {ARROW}</a>'


GH = "https://github.com/Riddhi0124/"

PROJECTS = [
    ("Phishing Email Triage", "phishing", "Security", "https://phishing-email-triage-analyzer.onrender.com/", GH + "Phishing-Email-Triage-Analyzer",
     "Checks SPF, DKIM, DMARC and lookalike domains in a raw email, then gives a risk verdict.", ["Python", "Flask"]),
    ("Chaos Theater", "chaos", "Distributed systems", "https://riddhi0124.github.io/chaos-theater/", GH + "chaos-theater",
     "Break a simulated streaming backend and watch it recover. 99.98% availability under an 800ms slowdown.", ["TypeScript", "React"]),
    ("CoSign Health AI", "cosign", "Senior capstone", "https://alexanderyauchler.github.io/capstone-frontend/", "https://github.com/AlexanderYauchler/capstone-frontend",
     "Turns clinic visits into AI-drafted notes. I own the patient portal and analytics UI.", ["TypeScript", "React", "AI/ML"]),
    ("Explore Near Me", "explore", "Web and Android", "https://remix-explore-near-me-135575503567.us-east1.run.app/", GH + "Explore-near-me",
     "Finds places around you from live GPS, with Google sign-in and saved spots.", ["TypeScript", "React", "Kotlin"]),
    ("Face Recognition Attendance", "face", "Computer vision", "https://riddhi0124.github.io/Face-Recognition-and-Attendance-Project/", GH + "Face-Recognition-and-Attendance-Project",
     "Recognises faces from a webcam and logs attendance with no duplicates.", ["Python", "AI/ML"]),
]

# logo key, circle style, company, place, role, dates, bullets, tags
JOBS = [
    ("hadrian", "dark", "Hadrian", "", "Software Engineer Intern, IT Security and Infrastructure", "Jun 2026 to Aug 2026",
     ["Built and deployed **Poiroot**, an internal AI-assisted tool that maps Tenable findings to the exact Terraform file and line across a 20-node on-prem and **AWS EKS Kubernetes** fleet.",
      "Cut **2,463 scanner findings to 18 verified code changes** with a four-phase Python pipeline and two read-only AI agents.",
      "Caught **3 real EKS rollout risks** and a fleet-wide scan coverage gap, then demoed it at the intern showcase."],
     ["Python", "Terraform", "AWS", "Kubernetes", "AI/ML", "Internal tools"]),
    ("juvare", "blue", "Juvare", "Fort Wayne, IN", "Full Stack Developer Intern", "May 2025 to Jul 2025",
     ["Shipped a production **VS Code extension** for WebEOC board builders, reducing repetitive development time by **25%**.",
      "Built GitLab CI/CD pipelines that cut manual deployment steps **from 8 to 3**.",
      "Automated Confluence documentation with a Node.js CLI, **from 30 minutes down to 10**."],
     ["TypeScript", "Node.js", "CI/CD", "Internal tools"]),
    ("purdue", "light", "Purdue University", "", "Undergraduate AI/ML Researcher", "Jan 2025 to present",
     ["Own the full ML pipeline for a multi-label neural network trained on **287K+ auto finance deals** on Purdue's Anvil cluster, with Vision Dealer Solutions.",
      "Tuned for heavy class imbalance with Bayesian optimization and learned embeddings for **1,069 vehicle models**.",
      "Benchmarked 3 package recommenders and showed the simpler baseline matched or beat weighted lift."],
     ["Python", "TensorFlow", "AI/ML"]),
    ("amazon", "white", "Amazon", "Nashville, TN", "Sortation Center Associate", "May 2024 to Aug 2024",
     ["Streamlined workflows and data handling, finding bottlenecks and making efficiency improvements.",
      "Worked with cross-functional teams to meet tight deadlines in a fast-paced environment."],
     []),
]

# name, issuer, date
CERTS = [
    ("Certificate of Contribution, Season 5", "Social Summer of Code", "Aug 2026"),
    ("Introduction to Kubernetes (LFS158)", "The Linux Foundation", "Jul 2026"),
    ("AI Fluency: Foundations", "Anthropic", ""),
    ("GitLab CI Fundamentals", "GitLab", "Jun 2025"),
    ("TypeScript for Professionals", "Udemy", "Jun 2025"),
    ("Professional JavaScript (Beginner to Advanced)", "Udemy", "Jun 2025"),
    ("Software Engineering Job Simulation", "J.P. Morgan, via Forage", "Sep 2024"),
    ("Cybersecurity Job Simulation", "JPMorgan Chase, via Forage", "Sep 2024"),
    ("Explore Digital Technology Job Simulation", "GE Aerospace, via Forage", "Sep 2024"),
    ("Excel for Data and Analytics", "Chegg Skills", "Sep 2024"),
]

SKILLS = [
    ("Languages", "Python, Java, C++, TypeScript, JavaScript, Kotlin, SQL, HTML, CSS"),
    ("Frameworks", "React, Node.js, Express, Flask, Vite, Firebase, Retrofit, VS Code Extension API"),
    ("Data", "PostgreSQL, MySQL, Firestore, Prisma, relational design"),
    ("Cloud and DevOps", "AWS (EKS), Docker, Kubernetes, Terraform, GitHub Actions, GitLab CI/CD, HashiCorp Vault, Linux, Git"),
    ("AI and ML", "PyTorch, TensorFlow, Keras, scikit-learn, Pandas, NumPy, OpenCV, LLM agents, Claude Code, GitHub Copilot, Cursor"),
    ("Practices", "Data structures and algorithms, system design, distributed systems, REST APIs, JWT auth, unit testing, code review, Agile"),
]


def logo(key):
    return f'<img src="img/logos/{key}.svg" alt="">'


def mark(text):
    return re.sub(r"\*\*(.+?)\*\*", r"<mark>\1</mark>", E(text))


def tags(items):
    return "".join(f"<li>{E(t)}</li>" for t in items)


def project(p):
    name, img, cat, live, code, desc, stack = p
    return f"""<article class="card rv" data-tags="{E("|".join(stack))}">
<a class="shot" href="{E(live)}" target="_blank" rel="noopener" data-cursor="Open" aria-label="Open {E(name)}"><img src="img/{img}.jpg" alt="Screenshot of {E(name)}" loading="lazy"></a>
<div class="card-body"><p class="kicker">{E(cat)}</p><h3>{E(name)}</h3><p>{E(desc)}</p>
<ul class="tags">{tags(stack)}</ul>
<div class="actions">{a(live, "Live demo", "btn")}{a(code, "Code", "link")}</div></div></article>"""


def job(j):
    key, style, co, place, role, dates, bullets, stack = j
    where = f' <span class="place">· {E(place)}</span>' if place else ""
    return f"""<li class="job rv" data-tags="{E("|".join(stack))}">
<div class="job-side"><div class="logo {style} {key}">{logo(key)}</div><p class="date">{E(dates)}</p></div>
<div><h3>{E(role)}</h3><p class="co">{E(co)}{where}</p>
<ul class="bullets">{"".join(f"<li>{mark(b)}</li>" for b in bullets)}</ul>
<ul class="tags">{tags(stack)}</ul></div></li>"""


def cert(c):
    name, org, date = c
    return f'<li class="cert rv"><div><h3>{E(name)}</h3><p>{E(org)}</p></div><span>{E(date)}</span></li>'


def words(t):
    out, i = [], 0
    for word in t.split():
        out.append('<b>' + "".join(f'<span style="--i:{i + n}">{c}</span>' for n, c in enumerate(word)) + "</b>")
        i += len(word)
    return "".join(out)


def build():
    logos()
    portrait = ('<img src="img/riddhi.jpg" alt="Portrait of Riddhi Patel">' if PHOTO.exists()
                else '<div class="monogram" aria-label="Riddhi Patel">RP</div>')
    ticker = "".join(f"<span>{t}</span>" for t in ["Internal tools", "Developer tools", "Full stack", "AI and ML", "Security automation", "Cloud and DevOps"]) * 2
    filters = ["Python", "TypeScript", "React", "AI/ML", "AWS", "Kubernetes", "CI/CD", "Internal tools"]
    page = (ROOT / "template.html").read_text()
    for key, value in {
        "MAST": words("RIDDHI PATEL"), "PORTRAIT": portrait, "TICKER": ticker,
        "FILTERS": "".join(f'<button type="button" aria-pressed="false" data-skill="{E(f)}">{E(f)}</button>' for f in filters),
        "JOBS": "".join(map(job, JOBS)),
        "PROJECTS": "".join(map(project, PROJECTS)),
        "CERTS": "".join(map(cert, CERTS)),
        "SKILLS": "".join(f'<div class="skill rv"><dt>{E(k)}</dt><dd>{"".join(f"<span>{E(x.strip())}</span>" for x in v.split(","))}</dd></div>' for k, v in SKILLS),
    }.items():
        page = page.replace("{{" + key + "}}", value)
    assert "{{" not in page.split("<script")[0], "unfilled placeholder"
    (SITE / "index.html").write_text(page)


build()
