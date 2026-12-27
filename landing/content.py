"""Editorial copy grounded in the source pins of the public Windows beta."""

PRODUCTS = {
    "records": {
        "name": "Records", "repo": "sunshine", "category": "Public records",
        "headline": "From request to a defensible response.",
        "intro": "Give records officers one place to receive requests, find the right sources, and document exactly what the city approved for release.",
        "release": "Historical Windows release 1.9.2.1: lets staff on a workstation share a Records request, attach a private Station source, and approve a specific release copy. Only an explicitly approved copy is eligible for portal publication.",
        "workflow": "A public records request",
        "steps": [
            ("Receive and assign", "Record the request, requester, deadline and staff assignment."),
            ("Find and review", "Save search work, link originals and record exemption decisions."),
            ("Approve and fulfill", "Review the response and selected files, then retain the release manifest."),
        ],
        "features": [
            ("Keep the case together", "Track clarification, deadlines, fees and correspondence in the request history."),
            ("Work from the source", "Use cited search and linked documents to assemble a response that another officer can review."),
            ("Control what leaves", "Keep private attachments separate from approved release files and verify the exported package."),
        ],
        "setup": "In Townlight for Windows, enable Records and configure named staff roles. Begin with a synthetic request, a local document, and a response approval.",
        "limits": "Staff decide what may be disclosed. Local model suggestions are drafts. Public status and approved staff export are separate parts of the workflow.",
        "short": "Request intake, cited search, review and fulfillment.",
        "diagram": "records",
    },
    "meetings": {
        "name": "Meetings", "repo": "meetings", "category": "Clerk operations",
        "headline": "Keep the meeting and its record together.",
        "intro": "Prepare the agenda, assemble the packet, record the decisions and keep the approved proceedings connected to their original material.",
        "release": "Historical Windows release 1.9.2.1: lets named staff share council packet revisions between a city host and workstation, reject stale approvals, and send only the reviewed public revision to the portal after explicit approval.",
        "workflow": "From agenda to public archive",
        "steps": [
            ("Build the packet", "Attach source documents and organize items for review."),
            ("Record the decision", "Capture motions, votes and actions against the agenda item."),
            ("Publish proceedings", "Review and adopt minutes, then retain the agenda, packet and minutes in the archive."),
        ],
        "features": [
            ("Prepare for the dais", "Assemble packet documents, create notice workpapers and retain posting proof."),
            ("Record what happened", "Keep motion and vote corrections, action items, and adopted minutes with the meeting."),
            ("Carry decisions forward", "Link a Code proposal to its adopted decision or pass meeting context to Station, which you can set up during Townlight first run."),
        ],
        "setup": "Enable Meetings in the Windows suite. Create a test meeting and walk one agenda item through packet preparation, vote, minutes and archive.",
        "limits": "Clerks review and adopt proceedings. Resident website deployment and Station media configuration each have their own setup.",
        "short": "Agendas, packets, motions, votes and public proceedings.",
        "diagram": "meetings",
    },
    "code": {
        "name": "Code", "repo": "ordinances", "category": "Municipal code",
        "headline": "Know which ordinance applied, and when.",
        "intro": "Give clerks and researchers a source-backed way to search municipal code, compare effective versions, and follow an ordinance from proposal to codification.",
        "workflow": "An ordinance through adoption",
        "steps": [
            ("Import the source", "Keep source metadata alongside the code tree and section history."),
            ("Review the proposal", "Hand off the proposed change to a Meetings agenda item."),
            ("Record adoption", "Link the meeting decision and finish codification under staff authority."),
        ],
        "features": [
            ("Look up the effective text", "Search and cite a section by date, with source and version history available for review."),
            ("Keep the adoption trail", "Connect a proposed change to the recorded meeting decision before updating the code record."),
            ("Share structured references", "Use section citations and structured section data in related staff workpapers."),
        ],
        "setup": "Enable Code and import a supported municipal code source. Use Meetings for the proposal and adoption handoff.",
        "limits": "The municipality supplies the authoritative code and records the adopted decision. Cited answers support staff research.",
        "short": "Dated section lookup and ordinance adoption history.",
        "diagram": "code",
    },
    "core": {
        "name": "Core", "repo": "core", "category": "Shared platform",
        "headline": "One foundation for municipal workflows.",
        "intro": "Core gives Townlight components common services for staff identity, audit events, source ingestion and document discovery.",
        "release": "Historical Windows release 1.9.2.1: can share named staff sessions over a private HTTPS gateway between a host and workstation. The host remains the authority for accounts and durable data.",
        "workflow": "How a shared source becomes usable",
        "steps": [
            ("Identify the actor", "Named staff and module permissions give actions context."),
            ("Ingest the source", "Parse supported files and retain the source record for retrieval."),
            ("Record the action", "Modules use shared audit and catalog services to support review."),
        ],
        "features": [
            ("Shared staff authority", "Use the same identity and authorization foundation across connected workspaces."),
            ("Reusable ingestion", "Parse supported office, web and text formats for downstream citation and search."),
            ("Audit and catalog primitives", "Record attributable actions and discover supported sources through shared services."),
        ],
        "setup": "Core ships with the Windows suite. Use the technical guide for service configuration, schema migrations and module integration.",
        "limits": "Core is a platform component. Staff use the product workspaces for case handling and official decisions.",
        "short": "Shared identity, audit, ingestion and catalog services.",
        "diagram": "core",
    },
    "notice": {
        "name": "Notice", "repo": "notice", "category": "Publication records",
        "headline": "Keep proof of what was posted.",
        "intro": "Prepare a notice, record the posting evidence and retain an archive that connects the approved text to the actual proof.",
        "workflow": "From notice draft to evidence package",
        "steps": [
            ("Prepare the draft", "Record the proposed notice, rule reference and deadline."),
            ("Review and approve", "Use mechanical checks and capture the staff decision."),
            ("Attach proof and archive", "Retain the original proof file and build a verified package for Records."),
        ],
        "features": [
            ("Start with a workpaper", "Keep the notice text, checklist and deadline in a durable case history."),
            ("Require staff review", "Record approval separately from mechanical checks. Edits invalidate earlier approval."),
            ("Retain original proof", "Attach posting evidence with a hash and hand the reviewed archive to Records."),
        ],
        "setup": "Enable Notice in the Windows suite. Start a test draft, review it, attach a synthetic posting proof file and inspect the archive.",
        "limits": "Staff confirm applicable rules and carry out the actual posting. Mechanical checks support that review.",
        "short": "Draft, approve and retain proof of public notices.",
    },
    "access": {
        "name": "Access", "repo": "access", "category": "Publication review",
        "headline": "Review for a clearer public document.",
        "intro": "Help staff find accessibility issues, prepare plain-language and multilingual drafts, and keep an accountable record of the review.",
        "workflow": "A document before publication",
        "steps": [
            ("Bring the original", "Retain the source and run the accessibility checks."),
            ("Review the advice", "Use publishing and form checklists, plus optional local model drafts."),
            ("Keep the provenance", "Export the reviewed source, advice and draft history for staff records."),
        ],
        "features": [
            ("Make review repeatable", "Use deterministic checks and publishing checklists to flag items for staff attention."),
            ("Draft with context", "When a local model is configured, retain rewrite or translation output with its source and model details."),
            ("Preserve the review", "Export a review record for filing and keep the named staff action in the audit history."),
        ],
        "setup": "Enable Access in the Windows suite. Start with an example document and use the publishing checklist. Configure a local model for generated drafts.",
        "limits": "Staff verify accessibility, readability and translation quality before publication.",
        "short": "Accessibility checks, draft support and review records.",
    },
    "zoning": {
        "name": "Zoning", "repo": "zone", "category": "Land use",
        "headline": "Start with the parcel. Cite the rule.",
        "intro": "Give planning staff a parcel-aware workspace for checking district rules and assembling the source context behind an answer.",
        "workflow": "A parcel inquiry",
        "steps": [
            ("Find the parcel", "Use imported parcel and zoning data to locate the property."),
            ("Check cited rules", "Review use and dimensional standards with Code context."),
            ("Save the workpaper", "Record staff review and link meeting or Records context where applicable."),
        ],
        "features": [
            ("Use local parcel data", "Import the municipality’s supported GeoJSON sources and review the applicable district."),
            ("Surface the source", "Keep relevant use and dimensional citations with the inquiry."),
            ("Retain staff context", "Save the question and review history, and attach related Code or Meetings material."),
        ],
        "setup": "Enable Zoning and import supported parcel, district and rule data for the evaluation area. Test against a known parcel and authoritative source.",
        "limits": "Source coverage drives results. Staff confirm the applicable rules and determine discretionary or site-specific outcomes.",
        "short": "Parcel lookup, district rules and cited staff workpapers.",
        "diagram": "zoning",
    },
    "planning": {
        "name": "Planning", "repo": "plan", "category": "Plan implementation",
        "headline": "Bring the adopted plan into daily decisions.",
        "intro": "Find the policy behind a recommendation, record the analysis and keep implementation progress connected to the plan.",
        "workflow": "A policy analysis that can be reviewed",
        "steps": [
            ("Register the plan", "Retain imported policy text, original bytes and revision provenance."),
            ("Cite and analyze", "Connect the relevant policies and supported staff context to a review workpaper."),
            ("Track the follow-through", "Record initiatives, milestones and amendment history."),
        ],
        "features": [
            ("Search the adopted source", "Find policy text and confirm the underlying source or revision before using it."),
            ("Review and share deliberately", "Prepare a cited analysis, review it and produce the appropriate staff or public snapshot."),
            ("Follow implementation", "Track initiatives and retain status, measurement and amendment history."),
        ],
        "setup": "Enable Planning and import a supported plan bundle. Create a cited test analysis, review it and compare staff and public exports.",
        "limits": "Staff validate policy context and control publication. Adoption depends on an authorized source and recorded decision.",
        "short": "Adopted policy search, cited analysis and initiative tracking.",
        "diagram": "planning",
    },
    "permitting": {
        "name": "Permitting", "repo": "permit", "category": "Development review",
        "headline": "Give permit intake a clear paper trail.",
        "intro": "Prepare a cited pre-application workpaper so reviewers can see the requirements, relevant context and remaining questions.",
        "workflow": "A pre-application review",
        "steps": [
            ("Load the requirements", "Import supported local intake and review materials with provenance."),
            ("Build the case", "Capture project details and link relevant Code or Zoning context."),
            ("Review the packet", "Preserve the staff workpaper and produce a separately reviewed Records copy."),
        ],
        "features": [
            ("Explain the requirements", "Keep the source and citation next to each applicable intake requirement."),
            ("Connect staff context", "Attach the relevant ordinance or zoning material to the draft case."),
            ("Control the handoff", "Retain revision history, review the case, and separate the staff packet from the Records copy."),
        ],
        "setup": "Enable Permitting and import a supported local requirements bundle. Start with a synthetic intake, then review and export its packet.",
        "limits": "The released workflow supports intake and workpapers. The permitting authority issues permits and makes entitlement decisions.",
        "short": "Cited pre-application intake and review packets.",
        "diagram": "permitting",
    },
    "inspections": {
        "name": "Inspections", "repo": "inspect", "category": "Field evidence",
        "headline": "Keep each finding tied to the evidence.",
        "intro": "Preserve original inspection evidence, connect it to cited rules and prepare a draft workpaper for an inspector to review.",
        "workflow": "From observation to review packet",
        "steps": [
            ("Preserve the original", "Attach evidence and retain the original file hash."),
            ("Document the finding", "Record staff observations and link relevant Code sections."),
            ("Review and retain", "Save the reviewed workpaper and prepare the appropriate Records copy."),
        ],
        "features": [
            ("Keep the original bytes", "Retain evidence provenance even as staff revise the case or the report."),
            ("Cite the underlying rule", "Keep observations, Code sections and the draft analysis in one workpaper."),
            ("Separate staff and public copies", "Review the case and prepare a separately redacted copy for the Records workflow."),
        ],
        "setup": "Choose the profile labeled Townlight Inspections candidate (it installs all 23 modules) of the Windows beta. Start with synthetic evidence and a known Code citation.",
        "limits": "Current scope covers evidence and staff workpapers. The released Windows evaluation did not establish automatic photo or audio interpretation.",
        "short": "Evidence retention and cited inspection workpapers.",
        "diagram": "inspections",
    },
    "station": {
        "name": "Station", "repo": "station", "category": "Municipal media",
        "headline": "Keep the recording with the meeting.",
        "intro": "Give municipal media operators a local service for processing meeting recordings and handing the original to the city’s Records workflow.",
        "release": "Historical Windows release 1.9.2.1: connects the host's Station recording to the shared meeting and Records request. Portal release still requires Records approval and explicit publication approval.",
        "workflow": "A meeting recording handoff",
        "steps": [
            ("Set up Station", "Use Townlight first run with Meetings and Records selected. Choose a camera and microphone, then record and play the ten-second test clip."),
            ("Record the meeting", "Select the meeting and start recording. Reconnect from Townlight if you close the operator tab."),
            ("Hand off and review", "Preserve the original for Records and review any separate delivery copy."),
        ],
        "features": [
            ("Connect the meeting context", "Use the Meetings catalog to associate proceedings with their recording."),
            ("Preserve the canonical media", "Hand a private recording to Records with a verifiable identity."),
            ("Configure delivery separately", "Station includes paths for configured CivicCast (a separate meeting-broadcast product) SRT coverage and staff-approved completed YouTube uploads."),
        ],
        "setup": "Follow Townlight first run to provision Station. On an existing installation, use Settings → Modules → Townlight Station → Set up meeting recording.",
        "limits": "Station needs a fast PC: it records 1080p at 30 frames per second on the processor only (no graphics-card encoder). Make a test recording of a few minutes before relying on it. External delivery requires separate configuration.",
        "short": "Recording processing, media provenance and Records handoff.",
        "status": "Integrated setup", "diagram": "station",
    },
    'data': {'name': 'Data',
     'repo': 'data',
     'category': 'Data and analytics',
     'headline': 'City data work with a clear lineage.',
     'intro': 'A public beta workspace for cleaning, joining and publishing municipal data with '
              'reviewable transformations.',
     'features': [('Source inventory',
                   'Record source files, owners and refresh expectations before a dataset is used.'),
                  ('Reviewable transforms',
                   'Keep transformation steps and validation checks with the published dataset.'),
                  ('Synthetic-first evaluation',
                   'Exercise the workflow with synthetic data before connecting city sources.')],
     'limits': 'It does not replace a data warehouse, approve open-data publication, or ingest '
               'confidential data. City data owners review every release.',
     'setup': 'Begin with a synthetic extract, confirm column meanings and run the validation '
              'checklist in the operating guide.',
     'workflow': 'From source extract to reviewed dataset',
     'steps': [('Inventory sources',
                'List source files, owners and known limits before transformation.'),
               ('Transform with review',
                'Keep each cleaning and join step with the reviewer who accepted it.'),
               ('Validate and publish',
                'Run the validation checklist and record the approved dataset release.')],
     'guide': '/manuals/data.html',
     'owner_manual': 'https://github.com/townlight/data/blob/main/USER-MANUAL.md',
     'api': 'https://github.com/townlight/data/tree/main/docs',
     'diagram': 'data',
     'status': 'Windows public beta',
     'release': 'Historical Windows release 1.9.3.1: documents the approved clean hosted Windows synthetic Data workflow. '
                'See the release acceptance for exact evidence and limits.'},
    'budget': {'name': 'Budget',
     'repo': 'budget',
     'category': 'Finance',
     'headline': 'Budget review that keeps its supporting record.',
     'intro': 'A public beta workspace for department requests, scenario review and approved budget '
              'records with named staff review.',
     'features': [('Request collection',
                   'Gather department requests with the assumptions and source worksheets attached.'),
                  ('Scenario review',
                   'Compare proposed and current figures with reviewer notes kept beside the numbers.'),
                  ('Approved record',
                   'Link the approved budget record to its supporting worksheets and review trail.')],
     'limits': 'It does not replace the finance system of record, adopt a budget, or make '
               'appropriation decisions. Finance staff approve every record.',
     'setup': 'Start with synthetic department requests, enter the current baseline, and follow the '
              'review checklist in the operating guide.',
     'workflow': 'From department request to approved budget record',
     'steps': [('Collect requests', 'Gather department requests with supporting assumptions.'),
               ('Review scenarios', 'Compare proposed and current figures with named reviewer notes.'),
               ('Approve the record', 'Link the approved budget record to its source worksheets.')],
     'guide': '/manuals/budget.html',
     'owner_manual': 'https://github.com/townlight/budget/blob/main/USER-MANUAL.md',
     'api': 'https://github.com/townlight/budget/tree/main/docs',
     'diagram': 'budget',
     'status': 'Windows public beta',
     'release': 'Historical Windows release 1.9.3.1: documents the approved clean hosted Windows synthetic Budget '
                'workflow. See the release acceptance for exact evidence and limits.'},
    'grants': {'name': 'Grants',
     'repo': 'grants',
     'category': 'Finance',
     'headline': 'Grant files that survive review.',
     'intro': 'A public beta workspace for grant opportunity triage, application outlines and '
              'compliance calendars with staff review.',
     'features': [('Opportunity triage',
                   'Match a sample opportunity against eligibility factors for staff review.'),
                  ('Application outline',
                   'Draft an application outline and attach the source material staff approved.'),
                  ('Compliance calendar',
                   'Build a compliance calendar and an audit-ready export checklist.')],
     'limits': 'It does not determine official eligibility, submit applications, accept awards, '
               'provide legal advice, or replace the grant system of record.',
     'setup': 'Use a synthetic opportunity, record eligibility factors and walk through the '
              'application and compliance review in the operating guide.',
     'workflow': 'From opportunity triage to compliance review',
     'steps': [('Triage opportunity', 'Match a sample opportunity against eligibility factors.'),
               ('Outline application', 'Draft an application outline for staff review.'),
               ('Track compliance', 'Build a compliance calendar and export checklist.')],
     'guide': '/manuals/grants.html',
     'owner_manual': 'https://github.com/townlight/grants/blob/main/USER-MANUAL.md',
     'api': 'https://github.com/townlight/grants/tree/main/docs',
     'diagram': 'grants',
     'status': 'Windows public beta',
     'release': 'Historical Windows release 1.9.3.1: documents the approved clean hosted Windows synthetic Grants '
                'workflow. See the release acceptance for exact evidence and limits.'},
}

STAFF_GUIDE = "/manuals/windows-staff-workflows.html"
STAFF_API = "/reference/native.html#municipal-staff"
PRODUCTS.update({
    "boards": {
        "name": "Boards & Commissions", "repo": "boards", "category": "Clerk operations",
        "headline": "Keep a current roster and attendance record.",
        "intro": "Track seats, vacancies and terms, then link attendance to an existing Townlight meeting.",
        "workflow": "A board roster through attendance",
        "steps": [
            ("Create the board", "Record its name and staff liaison."),
            ("Record the seats", "Enter an appointment and term dates, or record a vacancy."),
            ("Link attendance", "Select the member and meeting, then open the linked Meetings record."),
        ],
        "features": [
            ("Roster and vacancies", "Keep occupied and vacant seats visible together."),
            ("Term visibility", "Review expired terms and those ending within 90 days."),
            ("Meeting link", "Open the original meeting from the attendance history."),
        ],
        "setup": "Choose the profile labeled Townlight Inspections candidate (it installs all 23 modules) in Townlight for Windows and sign in as a clerk, city staff member, or Townlight administrator.",
        "limits": "Staff enter appointments and attendance. The workspace preserves the linked meeting without changing it.",
        "short": "Rosters, vacancies, terms and meeting-linked attendance.",
        "guide": "/manuals/boards.html", "staff_guide": STAFF_GUIDE + "#boards", "api": STAFF_API,
    },
    "contracts": {
        "name": "Contracts", "repo": "contracts", "category": "City administration",
        "headline": "Find the agreement and its next renewal.",
        "intro": "Keep signed PDFs, vendor details, staff ownership and renewal dates in one local register.",
        "workflow": "An agreement from registration to renewal review",
        "steps": [
            ("Register the agreement", "Enter its vendor, owner and dates."),
            ("Save the signed PDF", "Attach the executed agreement or finalize a linked Procurement draft."),
            ("Review the renewal queue", "Search by agreement, vendor, owner or status."),
        ],
        "features": [
            ("Signed file retrieval", "Download the original PDF stored with the register entry."),
            ("Deadline tracking", "Use renewal dates supplied by staff."),
            ("Source procurement", "Open the solicitation linked to a draft agreement."),
        ],
        "setup": "Choose the profile labeled Townlight Inspections candidate (it installs all 23 modules) in Townlight for Windows and sign in as city staff or a Townlight administrator.",
        "limits": "Staff sign and approve agreements outside Townlight. The register stores executed PDFs up to 8 MiB.",
        "short": "Signed agreements, renewals and linked procurement records.",
        "guide": "/manuals/contracts.html", "staff_guide": STAFF_GUIDE + "#contracts", "api": STAFF_API,
    },
    "procurement": {
        "name": "Procurement", "repo": "procure", "category": "City administration",
        "headline": "Keep proposals and the recorded award together.",
        "intro": "Draft RFP workpapers, compare staff-entered scores and exceptions, and connect the recorded award to a contract draft.",
        "workflow": "From RFP workpaper to contract draft",
        "steps": [
            ("Draft the RFP", "Describe the purchase and the city need."),
            ("Compare proposals", "Record proposal summaries, staff scores and exceptions."),
            ("Record the city's award", "An administrator records the decision and creates a linked contract draft."),
        ],
        "features": [
            ("Staff workpapers", "Keep solicitation details and proposals together."),
            ("Decision reference", "Record where the city made the award decision."),
            ("Linked contract", "Open the same contract draft even if the handoff is retried."),
        ],
        "setup": "Choose the profile labeled Townlight Inspections candidate (it installs all 23 modules). City staff prepare workpapers. The Townlight administrator records awards and creates linked drafts.",
        "limits": "The city makes award decisions and manages submissions through its own process.",
        "short": "RFP drafts, proposal comparison and award-to-contract handoff.",
        "guide": "/manuals/procurement.html", "staff_guide": STAFF_GUIDE + "#procurement", "api": STAFF_API,
    },
})

GROUPS = [
    ("Clerk and records", ("records", "meetings", "code", "notice")),
    ("Planning and development", ("zoning", "planning", "permitting", "inspections")),
    ("Publication and media", ("access", "station")),
    ("City administration", ("boards", "contracts", "procurement")),
    ("Platform", ("core",)),
    ('Data, Budget and Grants', ['data', 'budget', 'grants']),
]

# Parked foundations. These repositories are outside the released Windows suite.
# Copy is grounded in each repository's README notice and docs/index.html.
PARKED = {
    "311": {
        "name": "311", "repo": "311", "category": "Resident services",
        "headline": "Resident requests routed without black-box dispatch.",
        "intro": "A parked foundation for service request intake, triage suggestions, duplicate checks and department routing checklists.",
        "features": [
            ("Sample request intake", "Take a sample resident request and return deterministic triage suggestions."),
            ("Duplicate and routing review", "Check for duplicate candidates and prepare a department routing checklist."),
            ("Open311-compatible export", "Use the export helper and the optional database-backed request records."),
        ],
        "limits": "It does not dispatch crews, create official work orders, handle emergencies, provide legal advice, call live language models, write back to 311 systems, or replace a 311 system of record.",
    },
    "budget": {
        "name": "Budget", "repo": "budget", "category": "Finance",
        "headline": "Budget narrative support without replacing the ERP.",
        "intro": "A parked foundation that helps finance staff draft variance notes, department narratives, memos and resident summaries.",
        "features": [
            ("Drafting helpers", "Prepare line-item variance notes, department narratives and council-facing memos."),
            ("Hearing and resident material", "Build hearing packet checklists and plain-English resident summaries."),
            ("Optional workpapers", "Save workpaper records in an optional local database, with role-protected retrieval."),
        ],
        "limits": "Finance staff approve every number, narrative, public summary and packet item. It provides no ERP, accounting, payroll, budget adoption, official approvals, live language model calls or live finance connector.",
    },
    "comms": {
        "name": "Communications", "repo": "comms", "category": "Public communications",
        "headline": "Explain city work without losing the source trail.",
        "intro": "A parked foundation for source-readiness review and draft outlines for meeting summaries, ordinance explainers and newsletters.",
        "features": [
            ("Source-readiness checks", "Review whether the source material supports a draft before writing begins."),
            ("Draft outlines", "Prepare meeting summary outlines, ordinance explainers, and newsletter and FAQ scaffolds."),
            ("Audience variants", "Draft variants for different audiences and keep optional draft records."),
        ],
        "limits": "It does not publish autonomously, create campaign or advocacy content, provide legal advice, certify translations, call live language models, post to social media, or replace a communications system of record.",
    },
    "court": {
        "name": "Courts", "repo": "court", "category": "Municipal court",
        "headline": "Court clerk support that respects sealed-record boundaries.",
        "intro": "A parked foundation that helps municipal court clerks draft cited procedure answers, forms and hearing checklists.",
        "features": [
            ("Clerk drafts", "Draft procedure answers, forms and hearing preparation checklists that a clerk verifies before use."),
            ("Restricted-record boundary", "Restricted records are hidden in the sample search, and sealed or juvenile matters are not exposed."),
            ("Optional workpapers", "Save local workpapers in an optional database. Retrieval requires an allowed role."),
        ],
        "limits": "It does not replace court case management, issue warrants, file documents, decide cases, provide legal advice, call live language models, or integrate with court case management systems.",
    },
    "data": {
        "name": "Data", "repo": "data", "category": "Open data",
        "headline": "Prepare a dataset before the city publishes it.",
        "intro": "A parked foundation for open-data preparation: field normalization, draft data dictionaries, CKAN metadata and review checklists.",
        "features": [
            ("Dataset preparation", "Normalize fields and draft a data dictionary for staff review."),
            ("Publication metadata", "Prepare CKAN metadata and keep optional publication workpapers."),
            ("Review flags", "Flag redaction review and assemble a retention-aware archive checklist."),
        ],
        "limits": "Every dataset still needs human review, license confirmation, redaction or exemption clearance, and retention checks. It provides no live CKAN publication, dashboard, data warehouse, autonomous redaction or connector.",
    },
    "elections": {
        "name": "Elections", "repo": "elections", "category": "Clerk operations",
        "headline": "Election support without touching voting systems.",
        "intro": "A parked foundation that helps clerks prepare voter guidance, filing checklists, training answers and canvass checklists.",
        "features": [
            ("Clerk preparation", "Prepare voter guidance, filing checklists and training answers."),
            ("Draft summaries", "Draft ballot summaries and campaign-finance summaries for official review."),
            ("Canvass and accessibility", "Use canvass checklists, accessibility reviews and optional saved workpapers."),
        ],
        "limits": "Election officials approve all public election information. It provides no voter registration, ballot marking, tabulation, election conduct automation, official certification, live language model calls or election-system connector.",
    },
    "grants": {
        "name": "Grants", "repo": "grants", "category": "Finance",
        "headline": "Grant files that survive the audit.",
        "intro": "A parked foundation for grant opportunity triage, eligibility factors, application outlines and compliance calendars.",
        "features": [
            ("Opportunity triage", "Triage a sample opportunity and match eligibility factors."),
            ("Application and compliance", "Outline an application and build a compliance calendar."),
            ("Staff review and export", "Use protected staff review queues, optional grant records and an audit-ready export checklist."),
        ],
        "limits": "It does not determine official eligibility, submit applications, accept awards, provide legal advice, call live language models, use live funder feeds, or replace the grant system of record.",
    },
    "hr": {
        "name": "HR", "repo": "hr", "category": "Human resources",
        "headline": "HR policy drafts from sources HR approved.",
        "intro": "A parked foundation for policy lookup outlines, handbook summaries, job-description drafts and onboarding checklists.",
        "features": [
            ("Policy and handbook", "Prepare policy lookup outlines and handbook summaries from HR-approved sources."),
            ("Job and onboarding drafts", "Draft job descriptions, and onboarding and training checklists."),
            ("Sensitive-topic preflight", "Check a request for sensitive topics before drafting, and keep optional workpapers."),
        ],
        "limits": "HR and counsel decide and approve. It provides no HRIS, payroll, benefits administration, personnel records management, employment-law advice, personnel-file ingestion or live language model calls.",
    },
    "legal": {
        "name": "Legal", "repo": "legal", "category": "City attorney",
        "headline": "Legal record support without automating legal judgment.",
        "intro": "A parked foundation that helps authorized legal staff search city records with citations and prepare attorney-reviewed drafts.",
        "features": [
            ("Cited record search", "Search city records with citations and look up prior actions, with privilege-aware filtering."),
            ("Attorney-reviewed drafts", "Draft memo scaffolds and compare ordinance drafts."),
            ("Hold candidates", "Flag litigation-hold candidates and keep optional memo and hold workpapers."),
        ],
        "limits": "City attorneys control the source tiers, review drafts and make every legal judgment. It provides no legal advice, legal research service replacement, autonomous legal conclusions, court filing, live language model calls or legal-system connector.",
    },
    "library": {
        "name": "Library", "repo": "library", "category": "Public library",
        "headline": "Library support that protects patron privacy.",
        "intro": "A parked foundation that helps library staff draft cited policy answers, program replies and collection guidance.",
        "features": [
            ("Staff drafts", "Draft policy answers, program replies and reference suggestions that librarians verify before use."),
            ("Collection metadata", "Search collection metadata and prepare collection-development guidance without patron records."),
            ("Optional workpapers", "Save program and collection workpapers in an optional local database."),
        ],
        "limits": "Patron records are out of scope. It does not integrate with a library system, replace professional reference service, provide legal advice or call live language models.",
    },
    "parks": {
        "name": "Parks", "repo": "parks", "category": "Parks and recreation",
        "headline": "Parks help that keeps registration systems authoritative.",
        "intro": "A parked foundation that helps staff draft cited park-rule answers, explain programs and triage maintenance requests.",
        "features": [
            ("Staff drafts", "Draft park-rule answers and program and facility explanations that staff verify before use."),
            ("Registration guidance", "Link residents to the city's existing registration system."),
            ("Maintenance triage", "Sort maintenance requests into categories for staff review, with optional workpapers."),
        ],
        "limits": "It does not process payments, enroll participants, manage participant records, reserve facilities, dispatch crews or call live language models.",
    },
    "safety": {
        "name": "Safety", "repo": "safety", "category": "Public safety administration",
        "headline": "Public-safety admin support that stays outside criminal justice information (CJI).",
        "intro": "A parked foundation that helps administrative staff answer procedure questions with citations and prepare training checklists.",
        "features": [
            ("Administrative drafts", "Draft cited procedure answers, training checklists and public information updates for supervisor review."),
            ("Aggregate statistics", "Summarize aggregate public statistics."),
            ("Criminal justice information blocked", "Inputs marked as criminal justice information (CJI) are blocked."),
        ],
        "limits": "It does not ingest criminal justice information, integrate with dispatch or records management systems, support dispatch, drive enforcement, investigate cases, manage evidence, provide legal advice or call live language models.",
    },
    "utility": {
        "name": "Utilities", "repo": "utility", "category": "Utility customer service",
        "headline": "Utility customer service, kept safely above the billing system.",
        "intro": "A parked foundation that helps customer service staff answer cited billing-policy questions and prepare service-request handoffs.",
        "features": [
            ("Policy answers", "Draft cited billing-policy answers and payment-arrangement language that a person reviews before use."),
            ("Resident explanations", "Explain policy, payment options, conservation guidance and next steps for a service request."),
            ("Handoffs and workpapers", "Prepare service-request handoffs and keep optional workpapers for review."),
        ],
        "limits": "It does not process payments, approve arrangements, modify accounts, decide shutoffs or reconnects, dispatch crews, call live language models, or write back to billing systems.",
    },
}

# Authoritative product overrides
_PRODUCT_OVERRIDES = {
    "data": {
        "short": "Signed Contracts datasets reviewed before release.",
        "headline": "City data work with a clear lineage.",
        "intro": "Data drafts the signed Contracts dataset, rejects private fields, reviews the draft, then sends approved CSV, JSON and a data dictionary. Corrections and withdrawals are recorded.",
        "workflow": "From signed contract to reviewed data release",
        "steps": [("Draft from Contracts", "Draft the signed Contracts dataset and reject private fields."), ("Review the draft", "Review the dataset and approve its CSV, JSON and data dictionary release."), ("Record correction or withdrawal", "Keep correction and withdrawal records with the released dataset.")],
        "features": [("Contracts-backed intake", "Start with the signed Contracts dataset and reject private fields."), ("Reviewed release", "Send approved CSV, JSON and data dictionary only after review."), ("Correction and withdrawal", "Record corrections and withdrawals against the released dataset.")],
        "setup": "Open the signed Contracts dataset, confirm the private-field rejection list, and follow the review checklist in the user manual.",
        "limits": "Data does not replace the system of record or accept private fields. Releases require review; corrections and withdrawals are recorded.",
        "release": "Historical Windows release 1.9.3.1: documents the approved hosted Windows Data workflow. See the release acceptance for exact evidence and limits.",
        "diagram": None,
        "guide": "/manuals/data.html",
        "owner_manual": "https://github.com/townlight/data/blob/main/USER-MANUAL.md",
        "api": "https://github.com/townlight/data/tree/main/docs",
    },
    "budget": {
        "short": "Budget review with a sealed hearing record.",
        "headline": "Budget review that keeps its supporting record.",
        "intro": "Budget imports figures, finance reviews them, seals the public hearing packet and records vote and adoption. Approved data goes through Data.",
        "workflow": "From imported figures to adopted budget",
        "steps": [("Import figures", "Import departmental figures for finance review."), ("Seal the public hearing packet", "Finance reviews the packet, seals it, and records the vote and adoption."), ("Send approved data through Data", "Pass approved budget data through Data for reviewed release.")],
        "features": [("Figure import", "Import figures with their source worksheets."), ("Finance review", "Finance reviews and seals the public hearing packet."), ("Vote and adoption record", "Record the vote and adoption, then send approved data through Data.")],
        "setup": "Import figures, have finance review the packet, and follow the review checklist in the user manual.",
        "limits": "Budget does not replace the finance system of record or make appropriation decisions. Finance staff review and seal every record.",
        "release": "Historical Windows release 1.9.3.1: documents the approved hosted Windows Budget workflow. See the release acceptance for exact evidence and limits.",
        "diagram": None,
        "guide": "/manuals/budget.html",
        "owner_manual": "https://github.com/townlight/budget/blob/main/USER-MANUAL.md",
        "api": "https://github.com/townlight/budget/tree/main/docs",
    },
    "grants": {
        "short": "Award records linked to budget, contract and Records.",
        "headline": "Grant files that survive review.",
        "intro": "Grants uses existing staff roles to link the adopted budget, signed contract and Records, assign and review work, record awards and reports, then close with a SHA-256 archive. It does not submit applications or make payments.",
        "workflow": "From assignment to SHA-256 archive",
        "steps": [("Link records", "Link the adopted budget, signed contract and Records."), ("Assign, review and record", "Assign work with existing staff roles, review it, and record the award and reports."), ("Close and archive", "Close the grant file and produce a SHA-256 archive.")],
        "features": [("Existing staff roles", "Use existing staff roles to assign and review grant work."), ("Linked records", "Link the adopted budget, signed contract and Records."), ("Award, report and archive", "Record the award and reports, close the file, and produce a SHA-256 archive.")],
        "setup": "Use an existing grant file, link the adopted budget, signed contract and Records, and follow the review checklist in the user manual.",
        "limits": "Grants does not submit applications, accept awards, or make payments. Staff review and record every award, report and closeout.",
        "release": "Historical Windows release 1.9.3.1: documents the approved hosted Windows Grants workflow. See the release acceptance for exact evidence and limits.",
        "diagram": None,
        "guide": "/manuals/grants.html",
        "owner_manual": "https://github.com/townlight/grants/blob/main/USER-MANUAL.md",
        "api": "https://github.com/townlight/grants/tree/main/docs",
    },
}
for _slug, _overrides in _PRODUCT_OVERRIDES.items():
    PRODUCTS[_slug].update(_overrides)
PRODUCTS.update({'utility': {'name': 'Utilities',
             'repo': 'utility',
             'category': 'Utility customer service',
             'headline': 'Reply to the original 311 request with approved policy',
             'intro': 'Staff answer utility policy and payment-option questions from the original '
                      'Townlight 311 request. Residents receive the approved reply and citation '
                      'through their tracker and a matching notification.',
             'short': 'Choose the city policy version from the original 311 payment-options case.',
             'setup': 'Open an original 311 request, select the approved municipal policy version, '
                      'and save the draft and private notes before approval.',
             'limits': 'Utility billing, bill changes, payment processing and account decisions '
                       'remain with the city’s existing systems.',
             'workflow': 'From original 311 case to approved resident reply',
             'steps': [('Select the approved policy version',
                        'Choose the city policy version from the original 311 payment-options case.'),
                       ('Approve the cited answer',
                        'Save and review the draft before sending the reply through the original '
                        'resident tracker. A matching notification identifies the reply.'),
                       ('Keep the case and its history together',
                        'Private notes stay in the staff workpaper. Retry a pending approval using '
                        'the existing case and its durable key.')],
             'features': [('Select the approved policy version',
                           'Choose the city policy version from the original 311 payment-options '
                           'case.'),
                          ('Approve the cited answer',
                           'Save and review the draft before sending the reply through the original '
                           'resident tracker. A matching notification identifies the reply.'),
                          ('Keep the case and its history together',
                           'Private notes stay in the staff workpaper. Retry a pending approval '
                           'using the existing case and its durable key.')],
             'api': '/reference/index.html#release-11303',
             'owner_manual': 'https://github.com/townlight/utility/blob/main/USER-MANUAL.md',
             'staff_guide': '/manuals/windows-utilities-library-elections.html',
             'downloads': ('/pdf/Townlight-Utilities-Manual-Beta-1.pdf',
                           '/docx/Townlight-Utilities-Manual-Beta-1.docx')},
 'library': {'name': 'Library',
             'repo': 'library',
             'category': 'Public library',
             'headline': 'Publish approved library programs through Communications',
             'intro': 'Library staff draft dated public program details and route the exact approved '
                      'revision through Communications for publication, email and Records archiving.',
             'short': 'Save the title, date, time, location, and public description. Keep staff notes private.',
             'setup': 'Enter the program title, date, time, location and public description, then '
                      'ask an authorized administrator to approve that revision.',
             'limits': 'Patron accounts, registrations, circulation and integrated library system '
                       'connectors are outside this workflow.',
             'workflow': 'From program draft to archived publication',
             'steps': [('Draft dated program details',
                        'Save the title, date, time, location, and public description. Keep staff '
                        'notes private.'),
                       ('Approve the exact revision',
                        'An authorized local administrator approves the saved revision. The handoff '
                        'prepares a Communications draft for separate review.'),
                       ('Schedule and archive',
                        'Communications staff schedule the public article and email, then verify the '
                        'published revision and Records archive.')],
             'features': [('Draft dated program details',
                           'Save the title, date, time, location, and public description. Keep staff '
                           'notes private.'),
                          ('Approve the exact revision',
                           'An authorized local administrator approves the saved revision. The '
                           'handoff prepares a Communications draft for separate review.'),
                          ('Schedule and archive',
                           'Communications staff schedule the public article and email, then verify '
                           'the published revision and Records archive.')],
             'api': '/reference/index.html#release-11303',
             'owner_manual': 'https://github.com/townlight/library/blob/main/USER-MANUAL.md',
             'staff_guide': '/manuals/windows-utilities-library-elections.html',
             'downloads': ('/pdf/Townlight-Library-Manual-Beta-1.pdf',
                           '/docx/Townlight-Library-Manual-Beta-1.docx')},
 'elections': {'name': 'Elections',
               'repo': 'elections',
               'category': 'Election information',
               'headline': 'Publish cited election guidance with separate official approval',
               'intro': 'A clerk drafts a checklist and cites an official HTTPS source and version. '
                        'A separate designated official approves the exact revision before '
                        'Communications publishes it.',
               'short': 'The Elections clerk enters the jurisdiction, election, approved public text, official HTTPS citation and source version.',
               'setup': 'Designate an eligible official, save the cited checklist, and send the '
                        'exact approved revision to Communications. For a correction, keep the '
                        'article URL and archive each revision.',
               'limits': 'Voting, voter registration, tabulation, certification and connectors to '
                         'election systems are outside this workflow.',
               'workflow': 'From cited checklist to corrected public guidance',
               'steps': [('Draft citation and version',
                          'The Elections clerk enters the jurisdiction, election, approved public '
                          'text, official HTTPS citation and source version.'),
                         ('Require separate official approval',
                          'A designated official other than the author approves the exact revision. '
                          'Edits require another approval.'),
                         ('Publish, correct and archive',
                          'Communications publishes the approved text. Corrections reuse the article '
                          'URL, and Records preserves both published revisions.')],
               'features': [('Draft citation and version',
                             'The Elections clerk enters the jurisdiction, election, approved public '
                             'text, official HTTPS citation and source version.'),
                            ('Require separate official approval',
                             'A designated official other than the author approves the exact '
                             'revision. Edits require another approval.'),
                            ('Publish, correct and archive',
                             'Communications publishes the approved text. Corrections reuse the '
                             'article URL, and Records preserves both published revisions.')],
               'api': '/reference/index.html#release-11303',
               'owner_manual': 'https://github.com/townlight/elections/blob/main/USER-MANUAL.md',
               'staff_guide': '/manuals/windows-utilities-library-elections.html',
               'downloads': ('/pdf/Townlight-Elections-Manual-Beta-1.pdf',
                             '/docx/Townlight-Elections-Manual-Beta-1.docx')}})
PRODUCTS.update({
    "safety": {
        "name": "Safety", "repo": "safety", "category": "Public safety administration",
        "headline": "Public-safety administration that stays outside criminal justice information.",
        "intro": "Townlight Safety 0.1.1 is an unpublished inspections-preview candidate in the Windows beta. It stores approved public information, training records and aggregate statistics, excludes criminal-justice information, and is not police records.",
        "workflow": "From draft workpaper to approved public snapshot",
        "steps": [
            ("Save a workpaper", "Record approved public information, a training record or aggregate statistics, keeping internal notes private."),
            ("Approve the exact revision", "A different named approver confirms the revision and its SHA-256 digest."),
            ("Publish or retract", "Publish the approved snapshot inside the Safety store, or retract it with a reason."),
        ],
        "features": [
            ("Public information", "Keep a topic and plain facts with a generated draft sentence, citation and public-information-officer review flag."),
            ("Training records", "Record staff identifiers, training topics and supervisor review flags without exposing them in the public projection."),
            ("Aggregate statistics", "Store reviewed label-and-count aggregate statistics marked aggregate-only and CJI-excluded."),
        ],
        "setup": "Choose the profile labeled Townlight Inspections candidate (it installs all 23 modules) in Townlight for Windows, prepare Records, and open Safety as an authorized staff member. Use made-up, non-CJI data only.",
        "limits": "It is not a police records system: it excludes CJI, CAD/RMS, dispatch, case management and Maps, and makes no live AI or LLM calls. It has no standalone release, and Safety backup and restore proof on the installed product is pending.",
        "short": "Unpublished inspections-preview candidate for approved public information, training records and aggregate statistics.",
        "guide": "https://github.com/townlight/townlight/blob/main/docs/windows-safety.md",
        "guide_label": "Read the candidate guide",
        "guide_link_label": "Candidate guide",
        "owner_manual": "https://github.com/townlight/safety/blob/main/USER-MANUAL.md",
        "source_label": "Pinned candidate source",
        "status": "Unpublished candidate",
    },
})
GROUPS.append(("Department workflows", ("utility", "library", "elections")))
GROUPS.append(("Public safety", ("safety",)))
GROUPS.append(("Community modules", ("311", "comms", "parks")))
# Community modules publish their own product pages and manuals outside landing/build.py.
# Only their home page directory entries are rendered here.
COMMUNITY = {
    "311": {"name": "311", "repo": "311", "short": "Intake, status tracking and resident comments."},
    "comms": {"name": "Communications", "repo": "comms", "short": "Scheduled public articles, email and Records archives."},
    "parks": {"name": "Parks", "repo": "parks", "short": "Reservations, enrollment and maintenance."},
}
PARKED = {slug: p for slug, p in PARKED.items() if slug not in PRODUCTS and slug not in COMMUNITY}
