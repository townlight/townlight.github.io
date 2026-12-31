# Townlight

Townlight is open source municipal software for towns. [A Fork Commons project](https://forkcommons.org/townlight.html).

[Products](https://townlight.org/#products) · [Suite manual](https://townlight.org/manuals/suite.html) · [Versions and release notes](https://townlight.org/versions.html)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="brand/svg/townlight-hall-lockup-tagline-reversed.svg">
    <img alt="Townlight — Municipal software cities can actually own." src="brand/svg/townlight-hall-lockup-tagline.svg" width="600">
  </picture>
</p>

[Signed Windows beta 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) · [Download signed MSI](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/Townlight-Windows-x64-1.13.0.3.msi) · [Checksums](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/SHA256SUMS-Windows-1.13.0.3.txt) · [Acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md) · [Public announcement](https://townlight.org/announcement.html) · [Support and feedback](https://townlight.org/support.html)

Townlight for Windows 1.13.0.3 is a feature update. It adds the Request pile and draft answers to Townlight Records on Windows: a clerk can bring in public records requests from email files, lists, or a read-only mailbox, count due dates under the Colorado and Massachusetts records laws, and draft, approve, and send answers one request at a time. It adds released-before copies, a requester's private page for requests sent from the town website, and optional local-AI help to find repeat requests (off until an administrator turns it on). Townlight Safety 0.1.1 is included as an unpublished `inspections-preview` candidate: it stores approved public information, training records, and aggregate statistics, excludes criminal-justice information, and is not police records. The city website gets fixes for Parks, 311, email preferences, meeting captions, and public records requests. Security fixes stop the Resident/Public walk-up screen from showing other people's records requests and clear staff data when switching to Resident/Public. Townlight Core is 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9, and Townlight Code 1.0.11. No module version changed from 1.13.0.2.

[Combined operator guide](https://townlight.org/manuals/windows-utilities-library-elections.html) · [Utilities manual](https://townlight.org/manuals/utility.html) · [Library manual](https://townlight.org/manuals/library.html) · [Elections manual](https://townlight.org/manuals/elections.html).

Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data. Back up and verify city data before an upgrade.

**Station needs a fast PC.** It records 1080p at 30 frames per second on the processor only (no graphics-card encoder). Make a test recording of a few minutes before relying on it.

[Tested installer and component source pins](https://townlight.org/reference/windows-1.13.0.3-source-pins.json). Configure the city portal and SMTP separately.

## Agent-Ready Standard

Townlight products follow the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md). Windows 1.13.0.3 is declared Level 1 (install manifest and docs only) by the product manifests on their default branches. Townlight Core 1.3.0.dev4 in the installer predates the Agent-Ready files; the Level 3 agent library was first released in Core 1.3.0.dev5, and the Level 3 agent runtime surface in the product apps is on unreleased `main` and is not in the 1.13.0.3 installer. The operator screen is pending, and agent tokens are off by default. Repositories with merged Agent-Ready files publish `install-manifest.json`, `docs/AGENT-API.md`, and `docs/llms.txt` on their default branch (`sunshine` uses `master`); `townlight`, `station`, `quorumrelay`, `court`, `hr`, `legal`, and `safety` are pending merge to `main`. Running services of merged products expose `/robots.txt`, `/llms.txt`, a filtered public-only `/api/v1/public/openapi.json`, operator policy/token/audit controls, a scoped-bearer `/api/v1/agent/mcp` endpoint, and human-only gates on staff decisions. See [agent-ready.html](https://townlight.org/agent-ready.html) for the overview and per-product links. This website is static: it publishes [robots.txt](robots.txt) with `Content-Signal: search=yes, ai-input=yes, ai-train=no` and [llms.txt](llms.txt), and has no `/api/...` or `/health` endpoints.

## Earlier Windows releases

[Windows 1.13.0.2](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.2) (2026-12-22) was a repair release. If the PostgreSQL database cannot be opened for Utilities, Library or Elections, that department now says that it is unavailable and does not open its older local file, so new records are not split between two places. A slow page load in Library or Elections no longer replaces the draft or item that you selected. It included Townlight Core 1.3.0.dev4, Townlight Records 1.8.3, Townlight Meetings 1.0.9 and Townlight Code 1.0.11. No module version changed from 1.13.0.1.

[Windows 1.13.0.1](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.1) (2026-12-20) moved the suite to Townlight Core 1.3.0.dev4, which added SharePoint and Microsoft 365 mail source types and a catalog import that does not depend on database collation, with Records 1.8.3, Meetings 1.0.9 and Code 1.0.11.

[Windows 1.12.0.1](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.12.0.1) kept Utilities, Library, and Elections records, their handoffs to other products, and staff sign-in sessions in the city's PostgreSQL database. Website publications were queued for the portal in the same database and could carry a signature. The Utilities, Library, and Elections workflows had the same features as in 1.11.0.1.

[Windows 1.11.0.1](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.11.0.1) added approved utility replies in 311, library program publication through Communications, and election guidance with separate official review and versioned Records archives. The hosted fresh Windows workflow verified Utilities, Library, Elections and backup and restore. A hosted run verified the signed upgrade from 1.10.0.1, including Elections, and uninstall preserved the tracked city data and configuration. See the [hosted upgrade and uninstall results](https://github.com/townlight/townlight/blob/main/release/ACCEPTANCE-Windows-1.11.0.1-hosted-upgrade.md). Configure the city portal and SMTP separately.

[Windows 1.10.0.1](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.10.0.1) added 311, Communications and Parks. The [Windows 1.10.0.1 operator guide](https://townlight.org/manuals/windows-community-modules-candidate.html) remains available.
[Windows 1.9.3.2](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.9.3.2) added private Records staff attachment downloads and updated Station controls. [Windows 1.9.3.1](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.9.3.1) remains available in the release catalog.

### Windows 1.9.2.1

The accepted MSI was tested on a physical Windows host and a clean Windows Sandbox guest on the same computer using synthetic data and a test portal. This does not establish direct-upgrade or live city-network acceptance. Read the [release guide](https://townlight.org/manuals/windows-1.9.2.1-candidate.html), [acceptance summary](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.2.1/ACCEPTANCE-Windows-1.9.2.1.md) and [corresponding-source archive](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.2.1/Townlight-Windows-1.9.2.1-Corresponding-Source.zip).

### Windows 1.9.1.1

Windows 1.9.1.1 improved the clerk workflows for Records, Meetings, and Code, added Open Hall icons, and fixed the ten-second Station preview. It remains available as a historical release; its acceptance and artifact identities remain scoped to that version. [Acceptance and limits](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.9.1.1/ACCEPTANCE-Windows-1.9.1.1.md). It included Townlight Runtime 0.3.3; Windows 1.9.2.1 includes Runtime 0.3.4. The 1.9.2.1 release's exact component sources and archive hashes are listed in `reference/windows-1.9.2.1-source-pins.json`.

## Earlier release: shared meeting imports · Windows 1.8.1.1

Windows 1.8.1.1 added shared meeting imports for 31 source families, with 34 supported source/format pairs. Installed Windows Sandbox checks exercised preview, save and durable readback using public captures and fixtures, plus the documented Townlight handoffs. These checks do not establish automatic discovery on every live portal or a complete retest of every module.

[All 31 sources, formats and handoffs](https://townlight.org/manuals/meeting-imports.html) · [Installed acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.8.1.1/ACCEPTANCE-Windows-1.8.1.1.md).

## Separately deployed resident portal beta

[Portal source for Windows 1.13.0.3](https://github.com/townlight/townlight/tree/townlight-windows-v1.13.0.3/portal) · [Portal guide](https://townlight.org/manuals/portal.html). Townlight sends staff-approved meeting packets and eligible Records releases to a separately deployed resident portal. The portal that matches Windows 1.13.0.3 is the `portal/` folder at the release tag; deploy it with the portal guide. Includes the approved city-facing website and the Meetings → Station → Records publication workflow. Deploy the portal and matching native bridge separately; the portal and bridge use their own release and deployment steps. Acceptance uses synthetic data; CivicCast remains separate. The [November 2026 portal prerelease](https://github.com/townlight/townlight/releases/tag/townlight-beta-1-resident-portal) is an older portal kept for history.

[Open Hall brand package and usage guide](https://townlight.org/brand/).

## Site source and maintenance

Dependency-free static HTML/CSS/SVG documentation. GitHub Pages serves `main` at
the repository root; `.nojekyll` preserves the portable file layout. `products/`
contains the product landing pages, `manuals/` the operating guides, `api/` exact protocol/schema
references, `pdf/` and `docx/` printable/editable editions, and `reference/`
version/provenance/workflow evidence. `terms.html` includes terms and the full
license; current owned code is Apache-2.0 and documentation is CC BY 4.0.

Preview with a loopback-only static server. Check relative links, headings, the
first keyboard skip link, visible focus, reduced-motion behavior, image loading,
console errors and desktop/mobile overflow. Preserve the accepted companion ZIP
and its hash; publication banners describe the distribution change separately.
Publishing this site does not install an application or provision a city portal.

The Windows 1.9.2.1 release guide is maintained in
`manuals/windows-1.9.2.1-candidate.md`. Its HTML, PDF and Word editions are
prepared from that source with `python -B scripts/build-candidate-guide.py`.
The file names keep the existing candidate-guide URLs so earlier links continue
to resolve; the editions describe the published 1.9.2.1 release.

The current Suite and owner manuals are sourced from the Suite `USER-MANUAL.md`
and the colocated owner repositories' `USER-MANUAL.md` files; Station uses its
`beta-1/USER-MANUAL.md` source. Run
`python scripts/export-owner-manuals.py --suite <Suite USER-MANUAL.md> --owner-root <folder containing colocated owner repos> [--only slugs] [--html-only]`.
The exporter preserves site HTML structure, section anchors and Word artwork,
then regenerates tagged PDFs from updated Word editions. Newer manuals may be
HTML-only. The Portal Guide source is `Suite docs/portal/guide.md` and its
standalone export flow remains separate. Versioned Windows Staff Workflows
release files keep their original identities and contents.

## Maintain the landing pages

Edit the product copy in `landing/content.py` and the shared layout in
`landing/build.py`. The renderer uses the published source pins in
`reference/windows-1.13.0.3-source-pins.json`. The page style extends the
Open Hall palette and the site's existing tokens in `assets/site.css`.

From the site root:

```powershell
python -B landing/build.py
python -B landing/build.py --check
python -m http.server 8767 --bind 127.0.0.1
```

Open `http://127.0.0.1:8767/` to preview the generated site. You can render
one page with `python -B landing/build.py records`. Commit source and generated
HTML together. Merge to `main` to publish through the existing GitHub Pages
deployment from the repository root.

The Agent-Ready overview page (`agent-ready.html`), `llms.txt`, and `sitemap.xml` are generated by `landing/build.py`. `robots.txt` must match `ROBOTS_TEXT` in `landing/build.py` (`Content-Signal: search=yes, ai-input=yes, ai-train=no`); `--check` verifies it, so update both together. Update `AGENT_READY_PENDING` in `landing/build.py` when a pending repository merges its Agent-Ready files, then rerun the build; `llms.txt` and `agent-ready.html` are generated from that set, and `--check` verifies both `llms.txt` and the `README.md` pending list.
