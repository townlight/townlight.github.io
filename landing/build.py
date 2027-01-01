"""Render the landing pages for the existing branch-based GitHub Pages site."""

import argparse
import json
import re
from html import escape
from pathlib import Path

from content import COMMUNITY, GROUPS, PARKED, PRODUCTS

SITE = Path(__file__).resolve().parent.parent
VERSION = "1.13.0.3"
TAG = f"townlight-windows-v{VERSION}"
RELEASE = f"https://github.com/townlight/townlight/releases/tag/{TAG}"
ASSETS = f"https://github.com/townlight/townlight/releases/download/{TAG}"
MSI = f"{ASSETS}/Townlight-Windows-x64-{VERSION}.msi"
ACCEPTANCE = f"{ASSETS}/ACCEPTANCE-Windows-{VERSION}.md"
CHECKSUMS = f"{ASSETS}/SHA256SUMS-Windows-{VERSION}.txt"
PINS = json.loads((SITE / f"reference/windows-{VERSION}-source-pins.json").read_text(encoding="utf-8"))
PUBLIC_SITE = "https://townlight.org"
AGENT_READY_STANDARD = "https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md"
RELEASE_GUIDE = ACCEPTANCE
FEATURE_SUMMARY = (
    f"Townlight for Windows {VERSION} is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: "
    "a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and "
    "Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's "
    "private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator "
    "turns it on). Townlight Safety 0.1.1 is included as an unpublished <code>inspections-preview</code> candidate: it stores approved public "
    "information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website "
    "gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up "
    "screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, "
    "Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2."
)
TESTED = (
    f"Townlight for Windows {VERSION} was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in "
    "strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data."
)


def link(label, url, css_class=None):
    classes = f' class="{escape(css_class)}"' if css_class else ""
    return f'<a href="{escape(url)}"{classes}>{escape(label)}</a>'


def links(items):
    return '<ul class="landing-link-list">' + "".join(
        f"<li>{link(label, url)}</li>" for label, url in items
    ) + "</ul>"


def actions(primary, secondary):
    return '<div class="actions">' + link(*primary, "button primary") + link(*secondary, "button") + "</div>"


FORK_COMMONS = {
    "/": "https://forkcommons.org/townlight.html",
    "/agent-ready.html": "https://forkcommons.org/townlight.html",
    "/products/311/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/access/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/boards/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/budget/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/code/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/comms/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/contracts/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/core/": "https://forkcommons.org/core.html#components",
    "/products/court/": "https://forkcommons.org/townlight.html#parked-prototypes-not-in-the-windows-release",
    "/products/data/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/elections/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/grants/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/hr/": "https://forkcommons.org/townlight.html#parked-prototypes-not-in-the-windows-release",
    "/products/inspections/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/legal/": "https://forkcommons.org/townlight.html#parked-prototypes-not-in-the-windows-release",
    "/products/library/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/meetings/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/notice/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/parks/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/permitting/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/planning/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/procurement/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/records/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/safety/": "https://forkcommons.org/townlight.html#parked-prototypes-not-in-the-windows-release",
    "/products/station/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/utility/": "https://forkcommons.org/townlight.html#shipping-now",
    "/products/zoning/": "https://forkcommons.org/townlight.html#shipping-now",
}


def structured_data(route, description, repository):
    """Machine-readable facts for search engines and AI tools. Parked products get none."""
    data = {"@context": "https://schema.org", "url": f"{PUBLIC_SITE}{route}", "description": description,
            "license": "https://www.apache.org/licenses/LICENSE-2.0"}
    slug = route.strip("/").removeprefix("products/")
    if route == "/":
        data |= {"@type": "SoftwareApplication", "name": "Townlight", "applicationCategory": "BusinessApplication",
                 "operatingSystem": "Windows", "softwareVersion": VERSION, "downloadUrl": MSI,
                 "releaseNotes": RELEASE, "isAccessibleForFree": True, "sameAs": [repository],
                 "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
    elif slug in PRODUCTS:
        data |= {"@type": "SoftwareSourceCode", "name": f"Townlight {PRODUCTS[slug]['name']}",
                 "codeRepository": repository}
    else:
        return ""
    body = json.dumps(data, indent=2).replace("<", "\\u003c")
    return f'  <script type="application/ld+json">\n{body}\n  </script>\n'


def llms_text():
    """Plain summary for AI tools, built from the same product data as the pages."""
    entries = {**PARKED, **COMMUNITY, **PRODUCTS}
    groups = []
    for label, slugs in GROUPS:
        lines = []
        for slug in slugs:
            product = entries[slug]
            status = f" ({product['status']})" if "status" in product else ""
            code = f" | Code: https://github.com/townlight/{product['repo']}" if "repo" in product else ""
            lines.append(f"- [{product['name']}]({PUBLIC_SITE}/products/{slug}/){status}: {product['short']}{code}")
        groups.append(f"## {label}\n\n" + "\n".join(lines) + "\n")
    pending = [repo for _, repo in AGENT_READY_PRODUCTS if repo in AGENT_READY_PENDING]
    if pending:
        pending_text = (", ".join(pending[:-1]) + " and " + pending[-1] if len(pending) > 1 else pending[0])
        pending_sentence = (
            "Repositories with merged Agent-Ready files publish install-manifest.json, docs/AGENT-API.md, and docs/llms.txt on their default branch "
            f"(sunshine uses master). {pending_text} {'are' if len(pending) > 1 else 'is'} pending merge to main.\n"
        )
    else:
        pending_sentence = (
            "All product repositories publish install-manifest.json, docs/AGENT-API.md, and docs/llms.txt on their default branch "
            "(sunshine uses master).\n"
        )
    suite_manifest = (
        "Suite install manifest: pending merge to main\n\n"
        if "townlight" in AGENT_READY_PENDING
        else "- [Suite install manifest](https://github.com/townlight/townlight/blob/main/install-manifest.json)\n\n"
    )
    return (
        "# Townlight\n\n"
        "> Open source municipal software (Apache-2.0) that runs on a Windows installation the city controls. "
        f"A Fork Commons project. Current release: Townlight for Windows {VERSION}, a signed public beta.\n\n"
        "## Install\n\n"
        "- Operating system: Windows\n- Price: free\n"
        f"- [Download the signed installer]({MSI})\n- [SHA-256 checksums]({CHECKSUMS})\n"
        f"- [Acceptance and limits: read before use]({ACCEPTANCE})\n- [Release page]({RELEASE})\n"
        f"- [Operating guide]({PUBLIC_SITE}/manuals/suite.html)\n\n"
        "## Agent-Ready\n\n"
        f"- [Agent-Ready overview]({PUBLIC_SITE}/agent-ready.html)\n"
        f"- [ForkCommons Agent-Ready Standard v1.0]({AGENT_READY_STANDARD})\n"
        f"- Windows {VERSION} is declared Level 1 (install manifest and docs only) by the product manifests on their default branches. "
        "Townlight Core 1.3.0.dev4 in the installer predates the Agent-Ready files; the Level 3 agent library was first released in Core 1.3.0.dev5, "
        "and the product apps that use it are on unreleased `main`. The operator screen is pending and agent tokens are off by default.\n"
        "- " + pending_sentence +
        "- Running services of merged products expose /robots.txt, /llms.txt, /api/v1/public/openapi.json, /api/v1/agent/mcp, "
        "operator policy/token/audit controls, and human-only gates. Core is a library and runs no service.\n"
        "- This website is static: it publishes /robots.txt and /llms.txt and has no /api/... or /health endpoints.\n"
        f"- [Core install manifest](https://github.com/townlight/core/blob/main/install-manifest.json) · "
        + suite_manifest
        + "\n".join(groups)
    )


def page(title, description, route, guide, repository, main, nav=None):
    nav = nav or [("Products", "/#products"), ("Guide", guide), ("Download", MSI), ("Source", repository)]
    nav_html = "\n        ".join(link(label, url) for label, url in nav)
    if any(route == f"/products/{slug}/" for slug in PARKED):
        release_notice = ""
    elif route == "/":
        release_notice = (
            f'<aside class="release-note" aria-label="Current release"><p><strong>Current release:</strong> '
            f'Townlight for Windows {VERSION}. {link(f"Download signed Windows {VERSION} MSI", MSI)} · '
            f'{link("Release catalog", RELEASE)} · {link("SHA-256 checksums", CHECKSUMS)} · '
            f'{link("Acceptance and limits", ACCEPTANCE)}.</p></aside>\n'
        )
    else:
        release_notice = (
            f'<aside class="release-note" aria-label="Current release"><p><strong>Current release:</strong> '
            f'Townlight for Windows {VERSION} is a signed public beta. The release acceptance identifies tested workflows and limits. '
            f'{link("Download MSI", MSI)} · {link("Release catalog", RELEASE)} · {link("SHA-256 checksums", CHECKSUMS)} · '
            f'{link("Acceptance and limits", ACCEPTANCE)} · {link("Versions", "/versions.html")}</p></aside>\n'
        )
    fork_commons = (
        f'<br><a href="{FORK_COMMONS[route]}" style="color:inherit;text-decoration:underline">A Fork Commons project</a>'
        if route in FORK_COMMONS else ""
    )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <link rel="canonical" href="{PUBLIC_SITE}{route}">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:image" content="{PUBLIC_SITE}/brand/png/townlight-hall-social-preview.png">
  <link rel="icon" href="/brand/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/brand/png/townlight-hall-app-icon-180.png">
  <link rel="stylesheet" href="/assets/site.css">
  <link rel="stylesheet" href="/assets/landing.css">
{structured_data(route, description, repository)}</head>
<body class="landing">
  <a class="skip" href="#main">Skip to content</a>
  <header class="masthead">
    <div class="landing-wrap masthead-inner">
      <a href="/" aria-label="Townlight home">
        <img src="/brand/svg/townlight-hall-lockup.svg" alt="Townlight" width="161" height="34">
      </a>
      <nav aria-label="Main navigation">
        {nav_html}
      </nav>
    </div>
  </header>
  <main id="main">
{main}
  </main>
{release_notice}  <footer class="landing-footer">
    <div class="landing-wrap">
      <span>Townlight · Open source municipal software{fork_commons}</span>
      {links([("Support", "/support.html"), ("Versions", "/versions.html"), ("Agent-Ready", "/agent-ready.html"), ("Brand", "/brand/"), ("Terms and license", "/terms.html")])}
    </div>
  </footer>
</body>
</html>
"""


def workflow(title, steps):
    items = "\n".join(
        f"        <li><strong>{escape(label)}</strong><span>{escape(detail)}</span></li>"
        for label, detail in steps
    )
    return f"""<figure class="workflow-sheet">
      <figcaption><span class="eyebrow">Workflow guide</span>{escape(title)}</figcaption>
      <ol>
{items}
      </ol>
      <p class="sheet-note">Workflow · staff review at each decision</p>
    </figure>"""


def hero(eyebrow, headline, intro, primary, secondary, workflow_title, steps, release_line, extra_action=None):
    hero_actions = actions(primary, secondary)
    if extra_action:
        hero_actions = hero_actions.removesuffix('</div>') + link(*extra_action, 'button') + '</div>'
    return f"""  <section class="landing-hero" aria-labelledby="title">
    <div class="landing-wrap hero-layout">
      <div>
        <div class="eyebrow">{escape(eyebrow)}</div>
        <h1 id="title">{escape(headline)}</h1>
        <p class="hero-copy">{escape(intro)}</p>
        {hero_actions}
        <p class="release-line">{escape(release_line)}</p>
      </div>
      {workflow(workflow_title, steps)}
    </div>
  </section>"""


def capabilities(features, heading, eyebrow):
    blocks = "\n".join(
        f"        <article><h3>{escape(label)}</h3><p>{escape(detail)}</p></article>"
        for label, detail in features
    )
    return f"""  <section class="landing-section" aria-labelledby="capabilities">
    <div class="landing-wrap">
      <div class="eyebrow">{escape(eyebrow)}</div>
      <h2 id="capabilities">{escape(heading)}</h2>
      <div class="capability-columns">
{blocks}
      </div>
    </div>
  </section>"""


COMPONENT_VERSIONS = {
    "core": ("townlight-core", "1.3.0.dev4"),
    "records": ("townlight-records", "1.8.3"),
    "meetings": ("townlight-meetings", "1.0.9"),
    "code": ("townlight-code", "1.0.11"),
    "zoning": ("townlight-zoning", "0.2.3"),
    "planning": ("townlight-planning", "0.4.0.dev2"),
    "permitting": ("townlight-permitting", "0.3.0+dev.2"),
    "inspections": ("townlight-inspections", "0.3.0+dev.2"),
    "station": ("townlight-station", "0.4.4"),
    "access": ("townlight-access", "0.5.0"),
    "notice": ("townlight-notice", "0.3.0"),
    "boards": ("townlight-boards", "0.2.1"),
    "contracts": ("townlight-contracts", "0.2.1"),
    "procurement": ("townlight-procurement", "0.3.1"),
    "data": ("townlight-data", "0.2.0"),
    "budget": ("townlight-budget", "0.2.0"),
    "grants": ("townlight-grants", "0.3.0"),
    "safety": ("civicsafety", "0.1.1"),
    "utility": ("civicutility", "0.2.0"),
    "library": ("civiclibrary", "0.2.0"),
    "elections": ("civicelections", "0.2.0"),
}


def release_notice(slug, summary):
    safe_slug = escape(slug)
    heading = f"candidate-{safe_slug}"
    component_identity = f'<p class="component-version">Townlight for Windows {VERSION} is the current signed public beta.</p>' if slug == "home" else ""
    edition_label = ""
    if slug != "home":
        _distribution, component_version = COMPONENT_VERSIONS[slug]
        edition_label = ""
        if "dev" in component_version:
            component_identity = (
                f'<p class="component-version">Townlight {escape(PRODUCTS[slug]["name"])} '
                f'is packaged with Windows beta {VERSION}.</p>'
            )
        else:
            component_identity = (
                f'<p class="component-version">Townlight {escape(PRODUCTS[slug]["name"])} '
                f'v{escape(component_version)} is packaged with Windows beta {VERSION}.</p>'
            )
    if slug == "safety":
        component_identity = (
            f'<p class="component-version">Townlight Safety v0.1.1 is an unpublished <code>inspections-preview</code> candidate '
            f'packaged with Windows beta {VERSION}. It has no standalone release.</p>'
        )
    if slug == "data":
        component_identity += '<p class="component-version">No live CKAN publication.</p>'
    if slug == "budget":
        component_identity = (
            (f'<p class="component-version">Townlight Budget v0.2.0 is packaged with Windows beta {VERSION}. '
            '<a href="https://github.com/townlight/budget/blob/main/docs/release-recovery-status.md">Release status</a>. '
            'This package statement does not imply production readiness.</p>')
        )
    if slug == "safety":
        section_intro = (
            f"Townlight for Windows {VERSION} includes Townlight Safety 0.1.1 as an unpublished <code>inspections-preview</code> candidate. "
            "It stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. "
            "It has no standalone release, and Safety backup and restore proof on the installed product is pending. "
            f"{TESTED}"
        )
    elif slug == "home":
        section_intro = (
            f"{FEATURE_SUMMARY} {TESTED} Station needs a fast PC: it records 1080p at 30 frames per second on the processor only (no graphics-card encoder)."
        )
    else:
        section_intro = f"{FEATURE_SUMMARY} {TESTED}"
    eyebrow = f"Unpublished candidate · Windows {VERSION}" if slug == "safety" else f"Signed public beta · Windows {VERSION}{edition_label}"
    current = f"""  <section class="landing-section landing-band" aria-labelledby="{heading}">
    <div class="landing-wrap">
      <div class="eyebrow">{eyebrow}</div>
      <h2 id="{heading}">Windows {VERSION}</h2>
      {component_identity}
      <p class="section-intro">{section_intro}</p>
      {links([(f"Windows {VERSION} installer", MSI), ("Release catalog", RELEASE), ("SHA-256 checksums", CHECKSUMS), ("Acceptance and limits", ACCEPTANCE)])}
    </div>
  </section>"""
    if not summary:
        return current
    match = re.search(r"(?<![\d.])(1\.\d+\.\d+\.\d+)(?![\d.])", summary)
    if not match:
        raise ValueError("summary must name a historical Windows version")
    version = match.group(1)
    hist_release = RELEASE.replace(VERSION, version)
    hist_acceptance = ACCEPTANCE.replace(VERSION, version)
    hist_heading = f"previous-{escape(version.replace('.', '-'))}"
    return current + f"""
  <section class="landing-section landing-band" aria-labelledby="{hist_heading}">
    <div class="landing-wrap">
      <div class="eyebrow">Historical release</div>
      <h2 id="{hist_heading}">Historical Windows {version} release</h2>
      <p class="section-intro">{escape(summary)}</p>
      {links([(f"Windows {version} acceptance", hist_acceptance), ("Release catalog", hist_release), ("Acceptance and limits", hist_acceptance)])}
    </div>
  </section>"""


def product_page(slug):
    p = PRODUCTS[slug]
    guide = p.get("guide", f"/manuals/{slug}.html")
    api = p.get("api") if slug == "safety" else p.get("api", f"/api/{slug}.html")
    guide_label = p.get("guide_label", "Read the operating guide")
    guide_link_label = p.get("guide_link_label", "Operating guide")
    source_label = p.get("source_label", "Released component source")
    repository = f"https://github.com/townlight/{p['repo']}"
    pin = PINS["repositories"][p["repo"]]["commit"]
    status = p.get("status", "Windows public beta")
    product = f"Townlight {p['name']}"
    heading = hero(
        f"{product} / {p['category']}", p["headline"], p["intro"],
        (guide_label, guide), ("View Windows release", RELEASE),
        p["workflow"], p["steps"], f"{status} · Townlight {VERSION} · Code: Apache-2.0 · Documents: CC BY 4.0",
    )
    release = release_notice(slug, p.get("release"))
    release_markup = f"\n{release}" if release else ""
    diagram = ""
    if p.get("diagram"):
        diagram = f"""
      <details>
        <summary>View the {escape(p['name'])} architecture diagram</summary>
        <img class="landing-diagram" loading="lazy" src="/assets/{p['diagram']}-architecture.svg"
          alt="{escape(product)} architecture. The operating guide describes the services and workflow in text.">
      </details>"""
    technical_links = [
        (source_label, f"{repository}/tree/{pin}"),
    ]
    if api:
        technical_links.append(("API reference", api))
    if p.get("owner_manual"):
        technical_links.append(("Owner manual (Markdown)", p["owner_manual"]))
    if p.get("downloads"):
        pdf, word = p["downloads"]
        pdf_label = "Printable manual (PDF)" + (" (1.11.0.1 edition)" if "1.11.0.1" in pdf else "")
        word_label = "Editable manual (Word)" + (" (1.11.0.1 edition)" if "1.11.0.1" in word else "")
        technical_links.extend([(pdf_label, pdf), (word_label, word)])
    if p.get("staff_guide"):
        technical_links.append(("Windows staff workflow", p["staff_guide"]))
    technical_links.append(("Repository and contributions", repository))
    body = f"""{heading}{release_markup}
{capabilities(p["features"], f"What {p['name']} supports", "Inside the workflow")}
  <section class="landing-section landing-band" aria-labelledby="getting-started">
    <div class="landing-wrap landing-split">
      <div>
        <div class="eyebrow">Evaluate locally</div>
        <h2 id="getting-started">Start with one synthetic workflow.</h2>
        <p>{escape(p['setup'])}</p>
        {links([(guide_link_label, guide), ("Release and checksums", RELEASE)])}
      </div>
      <div class="landing-panel">
        <h3>Scope of this beta</h3>
        <p>{escape(p['limits'])}</p>
        {link("Read the installed acceptance", ACCEPTANCE)}
      </div>
    </div>
  </section>
  <section class="landing-section" aria-labelledby="technical">
    <div class="landing-wrap">
      <div class="eyebrow">For technical teams</div>
      <h2 id="technical">Inspect the implementation.</h2>
      <p class="section-intro">Trace the workflow to the component source pinned by the Windows release. Use the reference for integration details and the repository to report an issue or contribute a change.</p>
      {links(technical_links)}
{diagram}
    </div>
  </section>"""
    return page(product, p["intro"], f"/products/{slug}/", guide, repository, body)


def parked_page(slug):
    p = PARKED[slug]
    repository = f"https://github.com/townlight/{p['repo']}"
    suite = "/versions.html"
    product = f"Townlight {p['name']}"
    status = """<figure class="workflow-sheet">
      <figcaption><span class="eyebrow">Status</span>Parked foundation</figcaption>
      <ol>
        <li><strong>Not a completed product</strong><span>The repository holds exploratory and support code.</span></li>
        <li><strong>Outside the Windows suite</strong><span>The Townlight Windows installer does not install or support it.</span></li>
        <li><strong>Open for review</strong><span>The source stays public under its open source license.</span></li>
      </ol>
      <p class="sheet-note">Status taken from the notice in the repository README</p>
    </figure>"""
    body = f"""  <section class="landing-hero" aria-labelledby="title">
    <div class="landing-wrap hero-layout">
      <div>
        <div class="eyebrow">{escape(product)} / {escape(p['category'])}</div>
        <h1 id="title">{escape(p['headline'])}</h1>
        <p class="hero-copy">{escape(p['intro'])}</p>
        {actions(("View the source", repository), ("See the released Windows suite", suite))}
        <p class="release-line">Parked foundation · Not in the Windows release · Code: Apache-2.0 · Documents: CC BY 4.0</p>
      </div>
      {status}
    </div>
  </section>
{capabilities(p["features"], f"What the {p['name']} foundation contains", "Inside the repository")}
  <section class="landing-section landing-band" aria-labelledby="status">
    <div class="landing-wrap landing-split">
      <div>
        <div class="eyebrow">Current status</div>
        <h2 id="status">Parked, and outside the released suite.</h2>
        <p>{escape(product)} is a parked foundation. It is not a completed Townlight product, and the Townlight Windows release does not install or support it. Examples and package names in the repository describe the foundation. Do not use them as suite installation instructions.</p>
        {links([("Released Windows suite, current modules and limits", suite), ("Current Townlight products", "/#products")])}
      </div>
      <div class="landing-panel">
        <h3>What it does not do</h3>
        <p>{escape(p['limits'])}</p>
      </div>
    </div>
  </section>
  <section class="landing-section" aria-labelledby="technical">
    <div class="landing-wrap">
      <div class="eyebrow">For technical teams</div>
      <h2 id="technical">Inspect the foundation.</h2>
      <p class="section-intro">Read the source and the parked notice in the repository. Code is Apache-2.0. Documentation is CC BY 4.0.</p>
      {links([("Repository", repository), ("README and parked notice", f"{repository}#readme")])}
    </div>
  </section>"""
    nav = [("Products", "/#products"), ("Released suite", suite), ("Source", repository)]
    return page(f"{product} (parked foundation)", p["intro"], f"/products/{slug}/", suite, repository, body, nav)


# Published directory entries in these groups separate the link and description with a space.
DIRECTORY_SPACED = {"utility", "library", "elections", "311", "comms", "parks"}


def directory():
    entries = {**PARKED, **COMMUNITY, **PRODUCTS}
    groups = []
    for label, slugs in GROUPS:
        items = []
        for slug in slugs:
            product = entries[slug]
            status = f' <span class="status">{escape(product["status"])}</span>' if "status" in product else ""
            space = " " if slug in DIRECTORY_SPACED else ""
            items.append(
                f'<li>{link(product["name"], f"/products/{slug}/")}{status}{space}'
                f'<p>{escape(product["short"])}</p></li>'
            )
        groups.append(
            f'<div class="directory-group"><h3>{escape(label)}</h3>'
            f'<ul class="directory-list">{"".join(items)}</ul></div>'
        )
    return "\n      ".join(groups)


def home_page():
    guide = "/manuals/suite.html"
    repository = "https://github.com/townlight/townlight"
    intro = "Run connected municipal workflows on a Windows installation your city controls. Keep original sources, staff decisions and approved records together."
    heading = hero(
        "Townlight / Windows public beta", "Municipal software cities can actually own.",
        intro, (f"Download Windows {VERSION}", MSI), ("Explore the products", "#products"),
        "A meeting decision, end to end",
        [
            ("Code → Meetings", "Bring a proposed ordinance to an agenda item with its source."),
            ("Meetings → Station", "Pair the proceedings with a recording through the configured media service."),
            ("Station → Records", "Preserve the original recording with a verifiable file identity."),
        ],
        "Signed Windows x64 installer · Code: Apache-2.0 · Documents: CC BY 4.0 · Public beta",
        ("Start a records request", "/manuals/records.html#daily-workflow"),
    )
    release = release_notice("home", None)
    features = [
        ("Keep original evidence", "Use source links and original files to make the basis for a decision available for review."),
        ("Give staff the decision", "Use named staff actions, review steps and separate release copies to document what was approved."),
        ("Connect the record", "Carry meeting, ordinance and media context into the next workflow without losing its source."),
    ]
    agent = f"""  <section class="landing-section landing-band" aria-labelledby="agent-home">
    <div class="landing-wrap">
      <div class="eyebrow">Agent-friendly</div>
      <h2 id="agent-home">Agent-friendly. Your city holds the switch.</h2>
      <p class="section-intro"><strong>Today:</strong> your AI agent can follow the published install files to set up Townlight. <strong>In a future release:</strong> it can work inside it through MCP (Model Context Protocol, the common plug between AI agents and software). That part is in the code now, not in the Windows {VERSION} installer.</p>
      <p class="section-intro">Agent access stays off until your staff issue an access key. Publishing records stays with people.</p>
      {links([("What agents can do", "/agent-ready.html")])}
    </div>
  </section>"""
    body = f"""{heading}
{agent}
{release}
  <section class="landing-section" aria-labelledby="inside">
    <div class="landing-wrap">
      <div class="eyebrow">Inside the Windows app</div>
      <h2 id="inside">What staff see.</h2>
      <p class="section-intro">Real screens from the Windows app interface, filled with demo data for a fictional town.</p>
      <div class="app-screens">
        <figure><a href="/assets/screens/staff-home.jpg"><img src="/assets/screens/staff-home.jpg" width="1200" height="1566" loading="lazy" alt="Staff home after sign-in, with the module list in the sidebar and the local AI model readiness panel"></a><figcaption>Staff workspace (demo data)</figcaption></figure>
        <figure><a href="/assets/screens/records-request.jpg"><img src="/assets/screens/records-request.jpg" width="1200" height="1486" loading="lazy" alt="A records request marked fulfilled, showing its messages, cited document, exemption decision, release package and status updates"></a><figcaption>One records request from intake to release (demo data)</figcaption></figure>
        <figure><a href="/assets/screens/system-health.jpg"><img src="/assets/screens/system-health.jpg" width="1200" height="1566" loading="lazy" alt="System Health with backup and restore buttons and a status card for each local service"></a><figcaption>System Health: backup, restore and service status (demo data)</figcaption></figure>
      </div>
    </div>
  </section>
  <section class="landing-section" id="products" aria-labelledby="product-title">
    <div class="landing-wrap">
      <div class="eyebrow">Product directory</div>
      <h2 id="product-title">Workspaces built around city work.</h2>
      <p class="section-intro">Explore the shipped workflows, operating guides and source for each component of the Windows beta.</p>
      {directory()}      <p>Module status is tracked in the <a href="/versions.html#candidate-{VERSION}">Windows {VERSION} module inventory</a>; see the <a href="{ACCEPTANCE}">acceptance record</a>.</p><p><a href="/manuals/windows-utilities-library-elections.html">Utilities, Library and Elections operating guide</a> · <a href="/manuals/utility.html">Utilities</a> · <a href="/manuals/library.html">Library</a> · <a href="/manuals/elections.html">Elections</a>.</p>      <p>See the <a href="/manuals/windows-community-modules-candidate.html">combined operator and administrator guide</a> and module manuals with downloads: <a href="/manuals/311.html">311</a> (<a href="/pdf/Townlight-311-Manual-Beta-1.pdf">PDF</a> · <a href="/docx/Townlight-311-Manual-Beta-1.docx">Word</a>), <a href="/manuals/communications.html">Communications</a> (<a href="/pdf/Townlight-Communications-Manual-Beta-1.pdf">PDF</a> · <a href="/docx/Townlight-Communications-Manual-Beta-1.docx">Word</a>), and <a href="/manuals/parks.html">Parks</a> (<a href="/pdf/Townlight-Parks-Manual-Beta-1.pdf">PDF</a> · <a href="/docx/Townlight-Parks-Manual-Beta-1.docx">Word</a>). Resident portal, SMTP and payment processor integrations are separately configured where applicable; they are not included or preconfigured by the modules.</p>
    </div>
  </section>
  <div class="landing-band">
{capabilities(features, "A record you can trace.", "How the suite works")}
  </div>
  <section class="landing-section" aria-labelledby="evaluate">
    <div class="landing-wrap landing-split">
      <div>
        <div class="eyebrow">Start an evaluation</div>
        <h2 id="evaluate">Try one workflow with your team.</h2>
        <p>Install the signed Windows x64 beta, set up a test profile and choose a workflow from the suite manual. Use synthetic data first and commission city-specific sources, staff roles and equipment separately.</p>
        {links([("Suite manual", guide), ("First run", "/manuals/suite.html#first-run"), ("Technical specifications", "/manuals/suite.html#technical-specifications"), ("Records daily workflow", "/manuals/records.html#daily-workflow"), ("Windows staff access", "/manuals/windows-staff-workflows.html#staff-access"), ("Backup, recovery and maintenance", "/manuals/suite.html#backup-recovery-and-maintenance"), ("Verified workflows and limits", "/manuals/suite.html#verified-workflows-and-limits"), ("PDF manual", "/pdf/Townlight-Suite-Manual-Beta-1.pdf"), ("Word manual", "/docx/Townlight-Suite-Manual-Beta-1.docx"), ("Public announcement", "/announcement.html"), ("Agent-Ready and API access", "/agent-ready.html")])}
      </div>
      <div class="landing-panel">
        <h3>Release identity and evidence</h3>
        <p>Windows {VERSION} is the current public beta. See the release, checksums and acceptance record for current scope and limits.</p>
        {links([("Windows x64 MSI", MSI), ("Release and source catalog", RELEASE), ("SHA-256 checksums", CHECKSUMS), ("Acceptance and limits", ACCEPTANCE)])}
      </div>
    </div>
  </section>
  <section class="landing-section landing-band" aria-labelledby="portal">
    <div class="landing-wrap">
      <div class="eyebrow">Separate deployment</div>
      <h2 id="portal">A resident-facing portal.</h2>
      <p class="section-intro">Townlight sends staff-approved meeting packets and eligible Records releases to a separately deployed resident portal. The portal that matches Windows {VERSION} is the <code>portal/</code> folder at the release tag; deploy it with the portal guide.</p>
      {links([("Portal guide", "/manuals/portal.html"), (f"Portal source for Windows {VERSION}", f"https://github.com/townlight/townlight/tree/{TAG}/portal"), ("Older portal prerelease (November 2026)", "https://github.com/townlight/townlight/releases/tag/townlight-beta-1-resident-portal")])}
    </div>
  </section>"""
    return page("Townlight | Municipal software cities can own", intro, "/", guide, repository, body)


AGENT_READY_PRODUCTS = [
    ("Townlight Suite (umbrella)", "townlight"),
    ("Townlight Core", "core"),
    ("Records", "sunshine"),
    ("Meetings", "meetings"),
    ("Code", "ordinances"),
    ("Access", "access"),
    ("Notice", "notice"),
    ("Zoning", "zone"),
    ("Planning", "plan"),
    ("Permitting", "permit"),
    ("Inspections (preview)", "inspect"),
    ("Station", "station"),
    ("Boards & Commissions", "boards"),
    ("Contracts", "contracts"),
    ("Procurement", "procure"),
    ("Data", "data"),
    ("Budget", "budget"),
    ("Grants", "grants"),
    ("311", "311"),
    ("Communications", "comms"),
    ("Parks", "parks"),
    ("Utilities", "utility"),
    ("Library", "library"),
    ("Elections", "elections"),
    ("QuorumRelay (preview)", "quorumrelay"),
    ("Courts (parked)", "court"),
    ("HR (parked)", "hr"),
    ("Legal (parked)", "legal"),
    ("Safety (unpublished candidate)", "safety"),
]


# Update this set as each pending repository merges its Agent-Ready PR to main, then rerun
# `python -B landing/build.py`. llms.txt and agent-ready.html are generated from this set;
# update the README.md pending sentence too (--check verifies it matches this set).
AGENT_READY_PENDING = set()
AGENT_READY_BRANCHES = {"sunshine": "master"}
ROBOTS_TEXT = (
    "User-agent: *\n"
    "Content-Signal: search=yes, ai-input=yes, ai-train=no\n"
    "Allow: /\n"
    "\n"
    "Sitemap: https://townlight.org/sitemap.xml\n"
)


def agent_ready_page():
    guide = "/manuals/suite.html"
    repository = "https://github.com/townlight/townlight"
    rows = []
    for name, repo in AGENT_READY_PRODUCTS:
        base = f"https://github.com/townlight/{repo}"
        if repo in AGENT_READY_PENDING:
            rows.append(
                f'<tr><td>{escape(name)}</td>'
                f'<td>{link("Repository", base)}</td>'
                f'<td>Pending merge to <code>main</code></td>'
                f'<td>Pending merge to <code>main</code></td></tr>'
            )
            continue
        branch = AGENT_READY_BRANCHES.get(repo, "main")
        rows.append(
            f'<tr><td>{escape(name)}</td>'
            f'<td>{link("Repository", base)}</td>'
            f'<td>{link("install-manifest.json", base + f"/blob/{branch}/install-manifest.json")}</td>'
            f'<td>{link("docs/AGENT-API.md", base + f"/blob/{branch}/docs/AGENT-API.md")}</td></tr>'
        )
    table = (
        '<table><thead><tr><th>Product</th><th>Repository</th>'
        "<th>Manifest</th><th>Agent API guide</th></tr></thead><tbody>"
        + "".join(rows)
        + "</tbody></table>"
    )
    body = f"""  <section class="landing-section" aria-labelledby="agent-ready">
    <div class="landing-wrap">
      <div class="eyebrow">ForkCommons Agent-Ready Standard v1.0</div>
      <h1 id="agent-ready">Agent-Ready Townlight</h1>
      <p class="section-intro">Townlight products follow the <a href="{AGENT_READY_STANDARD}">ForkCommons Agent-Ready Standard v1.0</a>. Windows {VERSION} is declared <strong>Level 1 (install manifest and docs only)</strong> by the product manifests on their default branches. Townlight Core 1.3.0.dev4 in the installer predates the Agent-Ready files; the Level 3 agent library was first released in Core 1.3.0.dev5, and the product apps that use it are on unreleased <code>main</code> and are not in the {VERSION} installer. The operator screen is pending, and agent tokens are off by default.</p>
      <p>This website is static: it publishes <a href="/robots.txt">robots.txt</a> with <code>Content-Signal: search=yes, ai-input=yes, ai-train=no</code> and <a href="/llms.txt">llms.txt</a>, and it has no <code>/api/...</code> or <code>/health</code> endpoints.</p>
      <h2 id="what-products-expose">What Townlight products expose on unreleased main</h2>
      {links([
          ("ForkCommons Agent-Ready Standard v1.0", AGENT_READY_STANDARD),
          ("Core install manifest", "https://github.com/townlight/core/blob/main/install-manifest.json"),
      ])}
      <ul>
        <li><strong>Public discovery:</strong> <code>/robots.txt</code> with <code>Content-Signal: search=yes, ai-input=yes, ai-train=no</code> and <code>Allow</code> before <code>Disallow</code>; <code>/llms.txt</code>; and a filtered public-only <code>/api/v1/public/openapi.json</code> with no security schemes or private prefixes.</li>
        <li><strong>Health and policy:</strong> <code>GET /health</code> stays available when public agent access is off; operators can set the public-agents switch, AI-training policy, delegated-agent policy, and per-client public rate limit with <code>GET/PUT /api/v1/agent/policy</code>.</li>
        <li><strong>Scoped agent tokens:</strong> operators issue and revoke <code>tl_agent_&lt;id&gt;.&lt;secret&gt;</code> bearer tokens through <code>/api/v1/agent/tokens</code>; the JSON-RPC 2.0 MCP endpoint at <code>/api/v1/agent/mcp</code> requires a scoped bearer token and writes an audit trail readable at <code>/api/v1/agent/audit</code>.</li>
        <li><strong>Human-only gates:</strong> delegated agent tokens are rejected on staff decisions and official actions; some persisted workpaper routes require staff authorization, and some routes still have no login check. Read each product's <code>docs/AGENT-API.md</code>.</li>
        <li><strong>Boundaries:</strong> the Windows desktop and bundled Station boundary does not expose a direct product MCP server. QuorumRelay is a standalone connector engine; its Agent-Ready files are pending merge to <code>main</code>.</li>
      </ul>
    </div>
  </section>
  <section class="landing-section landing-band" aria-labelledby="manifests">
    <div class="landing-wrap">
      <h2 id="manifests">Product manifests and agent API guides</h2>
      <p class="section-intro">Repositories with merged Agent-Ready files publish <code>install-manifest.json</code>, <code>docs/AGENT-API.md</code>, and <code>docs/llms.txt</code> on their default branch. Safety 0.1.1 is in the Windows 1.13.0.3 installer as an unpublished <code>inspections-preview</code> candidate. Parked products (Courts, HR, Legal) publish the same files.</p>
      {table}
      <h2 id="verify">Verify a manifest</h2>
      <pre><code>python &lt;forkcommons-.github&gt;/tools/forkcommons-agent-check/agent_check.py verify-manifest install-manifest.json
python -c "import json, jsonschema; jsonschema.validate(json.load(open('install-manifest.json')), json.load(open('&lt;forkcommons-.github&gt;/schemas/install-manifest.v1.schema.json')))"</code></pre>
      <p>See the <a href="/versions.html">versions and release notes</a>, the <a href="/support.html">support page</a>, and the <a href="/announcement.html">public announcement</a> for release scope and limits.</p>
    </div>
  </section>"""
    return page(
        "Agent-Ready Townlight | ForkCommons Agent-Ready Standard v1.0",
        "Townlight products follow the ForkCommons Agent-Ready Standard v1.0 with public discovery, filtered public OpenAPI, scoped agent tokens, operator controls, audit trails, and human-only gates on unreleased main.",
        "/agent-ready.html",
        guide,
        repository,
        body,
        [("Products", "/#products"), ("Agent-Ready", "/agent-ready.html"), ("Standard", AGENT_READY_STANDARD), ("Source", repository)],
    )


def sitemap():
    pages = sorted(p.relative_to(SITE).as_posix() for p in SITE.rglob("*.html"))
    urls = [PUBLIC_SITE + "/" + (p[:-len("index.html")] if p.endswith("index.html") else p)
            for p in pages if not p.startswith("history/") and p != "products/utilities/index.html"]
    body = "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")


def readme_pending():
    """Repositories listed as pending in the README.md Agent-Ready section."""
    text = (SITE / "README.md").read_text(encoding="utf-8")
    match = re.search(r";\s*([^;.]+?)\s+(?:are|is) pending merge to `main`", text)
    return set(re.findall(r"`([^`]+)`", match.group(1))) if match else set()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages", nargs="*", help="home or product slugs. Default: all.")
    parser.add_argument("--check", action="store_true", help="Check that generated files match source.")
    args = parser.parse_args()
    for slug in args.pages or ["home", "agent-ready", *PRODUCTS, *PARKED]:
        if slug == "home":
            path, html = SITE / "index.html", home_page()
        elif slug == "agent-ready":
            path, html = SITE / "agent-ready.html", agent_ready_page()
        elif slug in PRODUCTS:
            path, html = SITE / "products" / slug / "index.html", product_page(slug)
        elif slug in PARKED:
            path, html = SITE / "products" / slug / "index.html", parked_page(slug)
        else:
            parser.error(f"Unknown landing page: {slug}")
        if args.check:
            if path.read_text(encoding="utf-8") != html:
                raise SystemExit(f"Regenerate {path.relative_to(SITE)}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(html, encoding="utf-8", newline="\n")
        print(path.relative_to(SITE))
    if not args.pages:
        llms = SITE / "llms.txt"
        sm = SITE / "sitemap.xml"
        rb = SITE / "robots.txt"
        if args.check:
            if not llms.exists() or llms.read_text(encoding="utf-8") != llms_text():
                raise SystemExit("Regenerate llms.txt")
            if not sm.exists() or sm.read_text(encoding="utf-8") != sitemap():
                raise SystemExit("Regenerate sitemap.xml")
            if not rb.exists() or rb.read_text(encoding="utf-8").replace("\r\n", "\n") != ROBOTS_TEXT:
                raise SystemExit("Update robots.txt")
            if readme_pending() != set(AGENT_READY_PENDING):
                raise SystemExit("Update README.md Agent-Ready pending list to match AGENT_READY_PENDING")
        else:
            llms.write_text(llms_text(), encoding="utf-8", newline="\n")
            sm.write_text(sitemap(), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
