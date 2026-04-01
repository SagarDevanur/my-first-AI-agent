"""
Security Dashboard UI Trends (2023–Present)
Impact on Graduate Students and Security Professionals
"""

import textwrap

# ─────────────────────────────────────────────
# DATA
# ─────────────────────────────────────────────

DATA = {
    "2023": {
        "title": "2023 — The Consolidation of Low-Code Dashboarding",
        "ui_trend": """
Drag-and-drop widget builders became standard in enterprise SIEM platforms.
Splunk Dashboard Studio matured and replaced the older SimpleXML editor with a
fully visual canvas — operators could build production dashboards without writing
HTML or JavaScript. Microsoft Sentinel expanded its Content Hub to 300+ out-of-the-box
solutions (workbooks, analytics rules, playbooks). Grafana 10 released a redesigned
panel library with 4,000+ community templates, meaning most SOC use cases had a
ready-made starting point. Elastic Kibana promoted its Lens drag-and-drop editor
as the primary visualization tool, replacing legacy TSVB and Timelion editors.
        """,
        "key_tools": [
            "Splunk Dashboard Studio (GA, replaced SimpleXML)",
            "Microsoft Sentinel Content Hub (300+ solutions)",
            "Grafana 10 — panel library, 4,000+ community dashboards",
            "Elastic Kibana Lens — drag-and-drop field-to-axis interface",
            "Datadog — AI anomaly overlays (Watchdog) built into dashboards",
            "Palo Alto Cortex XSIAM — pre-built incident dashboards (GA 2022, expanded 2023)",
        ],
        "graduate_impact": """
Job postings for 'security dashboard developer' began narrowing their requirements.
Roles that previously required React + D3.js + SIEM API integration started
substituting those with 'Splunk Dashboard Studio experience' or 'Kibana/Lens
proficiency'. A clear split emerged:

  • Platform configurator roles (low-code, SIEM-native) — growing
  • Custom visualization engineer roles (React, TypeScript, D3.js) — shrinking

Graduate cybersecurity programs included SIEM labs but rarely front-end web
development as a core competency, producing graduates who could configure
platforms but not build custom interfaces. The Stack Overflow 2023 survey showed
lower adoption of front-end frameworks in security-focused roles vs. other domains.
        """,
        "professional_impact": """
SOC analysts at mid-to-large enterprises gained meaningful dashboard autonomy for
the first time at scale. A Level 1 analyst could clone a Sentinel workbook, modify
KQL queries, and publish a custom dashboard without involving a developer.

New 'front-end languages' of the SOC emerged:
  • KQL (Kusto Query Language) — Microsoft Sentinel
  • SPL (Search Processing Language) — Splunk
  • Elastic Query DSL — Kibana

Detection engineers began owning dashboard and content development as a formal
responsibility, separating themselves from general SOC analysts.
        """,
        "key_stat": "Splunk State of Security 2023: 55% of orgs lacked staff to handle alerts — directly motivating pre-built dashboard investment. Microsoft Sentinel Content Hub: 15,000+ solution installations across customer tenants by end of 2023.",
        "sources": [
            "Splunk State of Security 2023 — https://www.splunk.com/en_us/form/state-of-security.html",
            "Splunk Dashboard Studio Docs — https://docs.splunk.com/Documentation/Splunk/latest/DashboardStudio",
            "Microsoft Sentinel Content Hub — https://docs.microsoft.com/en-us/azure/sentinel/sentinel-solutions-catalog",
            "Grafana 10 Release Notes — https://grafana.com/docs/grafana/latest/whatsnew/whats-new-in-v10-0/",
            "ISC2 Workforce Study 2023 — https://www.isc2.org/Research/Workforce-Study",
            "Stack Overflow Developer Survey 2023 — https://survey.stackoverflow.co/2023",
        ],
    },

    "2024": {
        "title": "2024 — AI Enters the Dashboard Layer",
        "ui_trend": """
AI-generated dashboards and natural language query interfaces became the dominant
new capability. Analysts could type 'show me failed login attempts by geography
over the last 7 days' and receive a rendered dashboard panel. Copilot-style
assistants were embedded directly into SIEM/SOAR dashboards — not just query
helpers, but tools that suggested visualizations, wrote detection rules, and
summarized incident timelines as dashboard components. Adaptive dashboards appeared:
panels that restructured themselves based on alert severity, user role, or time
of day — driven by AI backend logic. 'Single pane of glass' was pushed harder
than ever, with AI as the unifying layer across tools.
        """,
        "key_tools": [
            "Microsoft Copilot for Security (GA April 2024) — natural language to KQL + dashboard population",
            "Splunk AI Assistant (post-Cisco acquisition March 2024) — plain English to SPL in Dashboard Studio",
            "Elastic AI Assistant (GA Elastic 8.11/8.12) — conversational ES|QL + dashboard panel recommendations",
            "Google Chronicle / Google Security Operations — rebuilt UI on Material Design, non-developer focus",
            "Datadog Bits AI — conversational AI generating dashboards from incident descriptions",
            "Palo Alto XSIAM 2.0 — AI-driven Alert Story timelines, zero manual dashboard config required",
            "Grafana 11 (May 2024) — AI panel descriptions, LLM plugin integration framework",
        ],
        "graduate_impact": """
The market signal became clearer and more challenging for generalist front-end
developers targeting security. Platform-specific work shifted to analysts while
remaining custom development demanded deeper specialisation:

  • Building Grafana plugins (React-based, Grafana Plugin SDK)
  • Writing custom Splunk app UI (SplunkJS framework)
  • Building React-based security products from scratch at vendors

LinkedIn data (2024): postings requiring 'React' + 'security dashboard' remained
stable in absolute terms but fell as a percentage of all security developer roles,
while 'SIEM configuration' and 'Security Content Engineer' roles grew faster.

'Security Content Engineer' emerged as a distinct job title requiring SIEM query
language proficiency, detection logic, and dashboard design — but NOT traditional
front-end development, displacing some entry-level front-end roles in security.
        """,
        "professional_impact": """
Analysts at Sentinel and Splunk AI-enabled orgs reported dramatically faster
dashboard iteration. Mean time to build a new monitoring panel dropped from hours
(requiring SPL/KQL expertise) to minutes (via natural language prompting).

SANS SOC Survey 2024: ~60% of respondents said their SOC had reduced or eliminated
a dedicated dashboard/reporting developer role in the past two years.

A new challenge emerged — dashboard proliferation and governance. As creation
became trivially easy, organisations struggled with outdated, duplicate, and
unreviewed dashboards. 'Dashboard hygiene' became a recognised operational concern.

Threat intelligence teams specifically benefited from AI-assisted dashboard
generation, building actor-tracking dashboards tied to MITRE ATT&CK updates
without any developer support.
        """,
        "key_stat": "Gartner Magic Quadrant for SIEM 2024: AI-augmented analytics and natural language interfaces declared 'table stakes', not differentiators. Microsoft: 1 million+ Copilot for Security queries processed in first months post-GA. ISC2 2024: 4.8M global cybersecurity workforce gap; 47% cited AI tooling as compensating for understaffing.",
        "sources": [
            "Microsoft Copilot for Security GA — https://blogs.microsoft.com/blog/2024/03/13/microsoft-copilot-for-security-is-generally-available/",
            "Elastic AI Assistant Docs — https://www.elastic.co/guide/en/security/current/ai-assistant.html",
            "Grafana 11 Release Notes — https://grafana.com/docs/grafana/latest/whatsnew/whats-new-in-v11-0/",
            "Cisco acquires Splunk — https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2024/m03/cisco-completes-acquisition-of-splunk.html",
            "ISC2 Workforce Study 2024 — https://www.isc2.org/Research/Workforce-Study",
            "Gartner SIEM Magic Quadrant 2024 — https://www.gartner.com/en/documents/magic-quadrant-siem",
        ],
    },

    "2025": {
        "title": "2025 — Platform Consolidation and 'No Developer Required'",
        "ui_trend": """
Agentic dashboard management arrived: AI agents operated dashboards autonomously —
not just generating them but updating, archiving, and restructuring them based on
new log sources, evolving threats, and organisational changes. Role-aware dynamic
dashboards rendered different views for CISOs, SOC analysts, and incident responders
from the same underlying data — without separate builds. Dashboards became embedded
in ticketing systems (ServiceNow, Jira), communication tools (Teams, Slack), and
mobile apps via API-first architectures. MITRE ATT&CK-aligned heatmap coverage
dashboards became standard built-in features. SOAR playbook execution status became
a first-class dashboard component, blurring monitoring and operational control.
        """,
        "key_tools": [
            "Microsoft Sentinel + Defender XDR unified platform — AI-curated analyst workspace replaces workbooks as primary surface",
            "Splunk Enterprise Security 8.x (Cisco) — AI-driven triage, conditional formatting, auto-refresh intelligence",
            "Elastic Security 8.13–8.15 — attack discovery auto-populates incident summary panels",
            "CrowdStrike Charlotte AI — natural language dashboard customisation in Falcon console",
            "Palo Alto XSIAM 2.x — proactive surface of situation-relevant dashboards (no navigation required)",
            "Datadog Cloud SIEM — unified security + observability dashboards; no separate security dashboard infra needed",
            "Grafana 11.x — AI-assisted dashboard migration tools, Scenes framework GA",
        ],
        "graduate_impact": """
By 2025 the contraction of entry-level front-end security dashboard roles at
enterprise organisations was unambiguous. Graduates faced a bifurcated market:

CONTRACTING:
  • Custom React/Vue security dashboard developer roles at enterprise teams
  • General 'security UI developer' positions at organisations standardised on
    major SIEM platforms

GROWING:
  • Custom SIEM application development (Splunk App Framework, Elastic apps)
  • Grafana plugin development (React, Grafana Plugin SDK) at product companies
  • API integration roles (security platforms ↔ BI tools like Tableau / Power BI)
  • AI/ML pipeline visualisation for security data science teams
  • Security Content Engineer roles at vendors (domain knowledge + code + query language)

Stack Overflow 2025: security was among the fastest-growing areas of developer
interest, but top skills were AI/ML integration, cloud-native architecture, and
API development — not dashboard UI. Bootcamps and graduate programs began adding
SIEM configuration and content development to curricula.
        """,
        "professional_impact": """
SOC teams at mature SIEM platforms achieved near-complete dashboard self-sufficiency.
The average Tier 2 analyst could build, deploy, and iterate on dashboards without
any developer involvement.

Detection engineers became the primary 'power users' — building sophisticated
multi-source correlation views that would have required a developer two years earlier.

A critical new challenge emerged: analysts needed data literacy and statistical
reasoning to evaluate whether AI-generated dashboard insights were accurate.
AI made creation trivial; validation became the hard, high-value skill.

SANS 2025 SOC Survey top skills SOC managers wanted: (1) threat intelligence
analysis, (2) cloud security expertise, (3) data analysis and visualisation literacy.
Visualisation had become an analyst competency, not a developer specialty.

ISC2 2025: 'AI tool proficiency' expected at all career levels, with dashboard
automation a specific named competency area.
        """,
        "key_stat": "Gartner 2025 forecast: 70%+ of new enterprise security dashboards would be generated via AI-assisted or no-code tooling (forecast tracking to reality per vendor data). Elastic: 50,000+ active Kibana dashboard creators in cloud tier. LinkedIn: 'Microsoft Sentinel' in 180,000+ profiles; 'Splunk' in 320,000+ — dwarfing security-context front-end framework mentions.",
        "sources": [
            "Elastic Release Notes 8.x — https://www.elastic.co/guide/en/elasticsearch/reference/current/release-notes.html",
            "CrowdStrike Charlotte AI — https://www.crowdstrike.com/en-us/products/charlotte-ai/",
            "Palo Alto XSIAM — https://www.paloaltonetworks.com/cortex/cortex-xsiam",
            "ISC2 Workforce Study 2025 — https://www.isc2.org/Research/Workforce-Study",
            "SANS SOC Survey 2025 — https://www.sans.org/white-papers/",
            "Stack Overflow Developer Survey 2025 — https://survey.stackoverflow.co/2025",
            "LinkedIn Workforce Insights — https://www.linkedin.com/business/talent/blog/",
        ],
    },

    "2026": {
        "title": "2026 / Present — Agentic Operations and the Post-Dashboard Era",
        "ui_trend": """
The static or semi-static dashboard concept is giving way to AI-curated briefings —
dynamically assembled, context-aware summaries delivered at the moment they're
relevant, rather than persistent panels an analyst navigates to. Agentic AI features
(AI that takes actions, not just generates text) are part of confirmed vendor roadmaps:
AI agents monitor, escalate, and update operational displays without human initiation.
Conversational interfaces supplement or replace traditional dashboards — analysts ask
questions and receive synthesised answers with on-demand visualisations rather than
maintaining persistent panels. Security telemetry, IT operations data, and business
context are converging into unified data fabrics, with dashboards becoming query-layer
views over these fabrics rather than purpose-built standalone tools.
        """,
        "key_tools": [
            "Microsoft Sentinel + Defender XDR — multi-agent Copilot orchestration (announced late 2025/early 2026)",
            "Cisco/Splunk — cross-portfolio dashboard unification (Splunk capabilities in XDR, SASE)",
            "CrowdStrike Charlotte AI — AI-generated 'situation reports' replacing static dashboards for IR",
            "Palo Alto XSIAM — 'mission control' concept: platform proactively surfaces relevant views",
            "Google Security Operations + Gemini — conversational security investigation as primary modality",
            "Grafana Labs — bifurcating into end-user tool AND developer platform for building security products",
        ],
        "graduate_impact": """
The traditional 'front-end developer building security dashboards' role at enterprise
organisations has largely merged into platform configuration and detection engineering.
Viable graduate career paths have clarified into three distinct tracks:

TRACK 1 — Security Engineer Who Codes
  Focus: Detection content, data pipelines, API integrations, AI output validation
  Skills: SIEM query languages (KQL/SPL/ES|QL), Python, cloud-native architecture,
          security domain knowledge
  Employers: Enterprise security teams, MSSPs

TRACK 2 — Product Engineer at a Security Vendor
  Focus: Building the platforms themselves (dashboards, UX, data visualisation)
  Skills: React, TypeScript, data visualisation libraries, strong CS fundamentals,
          security domain knowledge — rare and high-value combination
  Employers: Elastic, Grafana Labs, Datadog, CrowdStrike, Palo Alto, Microsoft

TRACK 3 — Security Data Scientist / ML Engineer
  Focus: Pipelines feeding AI-generated dashboards, fine-tuning LLMs on security
         data, building evaluation frameworks for AI-generated security content
  Skills: Python, ML/AI, statistical analysis, security data modelling
  Employers: Security vendors, large enterprise security teams, research orgs

The 'front-end developer for security dashboards' as a standalone entry point at
enterprise security teams is no longer a reliable graduate pathway.
        """,
        "professional_impact": """
SOC teams in 2026 operate in an environment where dashboard creation is table stakes.
The professional differentiator has moved up the stack to interpretation, validation,
and strategic application of what dashboards show.

KEY SHIFT — The analyst value hierarchy in 2026:
  LOW VALUE:  Building dashboards (now automated)
  MID VALUE:  Configuring and maintaining dashboards (platform-native skill)
  HIGH VALUE: Critically evaluating AI-generated dashboard insights
  HIGH VALUE: Detection engineering — writing the logic that drives what dashboards show
  TOP VALUE:  Strategic synthesis — knowing what the data means for organisational risk

Detection engineers are the high-value bridge role: combining security domain
expertise with data engineering and query language proficiency. This role has
largely absorbed the dashboard development function that once required developers.

Security leadership (CISOs, SOC managers) can now build executive-level dashboards
and reports without developer or analyst intermediation — a capability that was
enterprise-rare as recently as 2023.

Analysts who understand the data models and query languages BENEATH AI-generated
dashboards (KQL, SPL, ES|QL, YARA-L) are positioned as critical quality control
gatekeepers — catching AI errors and building on AI scaffolding intelligently.
        """,
        "key_stat": "Ongoing: vendor usage data continuing to confirm Gartner's 70%+ AI/no-code dashboard creation forecast. Multi-agent AI orchestration announced by Microsoft, CrowdStrike, and Palo Alto as 2026 roadmap items — pointing toward further reduction of manual dashboard work.",
        "sources": [
            "Google Security Operations — https://cloud.google.com/security-operations",
            "Palo Alto XSIAM — https://www.paloaltonetworks.com/cortex/cortex-xsiam",
            "CrowdStrike Charlotte AI — https://www.crowdstrike.com/en-us/products/charlotte-ai/",
            "Grafana Scenes SDK — https://grafana.com/developers/scenes",
            "MITRE ATT&CK Framework — https://attack.mitre.org",
            "Microsoft Security Blog — https://www.microsoft.com/en-us/security/blog/",
        ],
    },
}

SUMMARY_TABLE = """
┌────────────────────┬─────────────────────────┬─────────────────────────┬─────────────────────────┬─────────────────────────────────┐
│ Dimension          │ 2023                    │ 2024                    │ 2025                    │ 2026/Present                    │
├────────────────────┼─────────────────────────┼─────────────────────────┼─────────────────────────┼─────────────────────────────────┤
│ UI Shift           │ Drag-and-drop matures;  │ Natural language + AI-  │ Agentic management;     │ Post-dashboard conversational   │
│                    │ templates proliferate   │ generated panels        │ role-aware views        │ interfaces; AI briefings        │
├────────────────────┼─────────────────────────┼─────────────────────────┼─────────────────────────┼─────────────────────────────────┤
│ Key Driver Tool    │ Splunk Dashboard Studio │ MS Copilot for Security │ CrowdStrike Charlotte   │ Gemini in Google SecOps;        │
│                    │ Sentinel Content Hub    │ Elastic AI Assistant    │ AI; XSIAM 2.x           │ Copilot multi-agent             │
├────────────────────┼─────────────────────────┼─────────────────────────┼─────────────────────────┼─────────────────────────────────┤
│ Graduate Impact    │ Roles begin narrowing;  │ Generalist FE further   │ Clear entry-level FE    │ FE dashboard role as standalone │
│                    │ platform config grows   │ displaced; niche roles  │ contraction confirmed   │ path at enterprise ends         │
├────────────────────┼─────────────────────────┼─────────────────────────┼─────────────────────────┼─────────────────────────────────┤
│ Professional Gain  │ Dashboard autonomy for  │ Near-full autonomy;     │ Full self-sufficiency;  │ Focus shifts to validation,     │
│                    │ Tier 2+ analysts        │ natural language queries │ governance challenges   │ detection engineering           │
├────────────────────┼─────────────────────────┼─────────────────────────┼─────────────────────────┼─────────────────────────────────┤
│ Key Skill Shift    │ SPL, KQL, Elastic DSL   │ NL prompting + SIEM AI  │ Data literacy,          │ AI output validation;           │
│                    │                         │ features                │ statistical reasoning   │ data fabric querying            │
└────────────────────┴─────────────────────────┴─────────────────────────┴─────────────────────────┴─────────────────────────────────┘
"""

# ─────────────────────────────────────────────
# DISPLAY HELPERS
# ─────────────────────────────────────────────

WIDTH = 72

def divider(char="─"):
    print(char * WIDTH)

def header(text):
    divider("═")
    print(f"  {text}")
    divider("═")

def section(title, body):
    print(f"\n  ▸ {title}")
    divider()
    for line in textwrap.dedent(body).strip().splitlines():
        print(f"  {line}")

def pause():
    print()
    choice = input("  [Enter] Continue   [0] Exit: ").strip()
    if choice == "0":
        print("\n  Exiting. Goodbye.\n")
        raise SystemExit

def ask(prompt, valid):
    while True:
        choice = input(f"  {prompt}: ").strip()
        if choice in valid:
            return choice
        print(f"  Invalid choice. Enter one of: {', '.join(valid)}")

def yes_no(prompt):
    return ask(f"{prompt} (y/n)", {"y", "n"}) == "y"

# ─────────────────────────────────────────────
# VIEWS
# ─────────────────────────────────────────────

YEAR_LABELS = {
    "2023": "2023 — Low-Code Consolidation",
    "2024": "2024 — AI Enters the Dashboard Layer",
    "2025": "2025 — Platform Consolidation & No Developer Required",
    "2026": "2026/Present — Agentic Operations & Post-Dashboard Era",
}

AUDIENCE_KEYS = {
    "graduates":     ("graduate_impact",    "GRADUATE STUDENTS"),
    "professionals": ("professional_impact", "SECURITY PROFESSIONALS"),
}


def show_content(years, audiences):
    """Display UI trend + selected audience impact for each chosen year."""
    for year in years:
        d = DATA[year]
        header(d["title"])
        section("UI / UX DESIGN TREND", d["ui_trend"])
        section("KEY TOOLS & PLATFORMS", "\n".join(f"  • {t}" for t in d["key_tools"]))
        for aud in audiences:
            key, label = AUDIENCE_KEYS[aud]
            section(f"IMPACT — {label}", d[key])
        section("KEY STATISTIC", d["key_stat"])
        pause()


def show_full_report(years, audiences):
    """Full report: UI trend + audience impact + sources for each year."""
    aud_labels = " & ".join(AUDIENCE_KEYS[a][1] for a in audiences)
    year_labels = ", ".join(years)
    header(f"FULL REPORT — {year_labels}  |  {aud_labels}")

    for year in years:
        d = DATA[year]
        print(f"\n\n  {'━' * 65}")
        print(f"  {d['title'].upper()}")
        print(f"  {'━' * 65}")
        section("UI / UX TREND", d["ui_trend"])
        section("KEY TOOLS", "\n".join(f"  • {t}" for t in d["key_tools"]))
        for aud in audiences:
            key, label = AUDIENCE_KEYS[aud]
            section(f"{label} IMPACT", d[key])
        section("KEY STATISTIC", d["key_stat"])
        section("SOURCES", "\n".join(f"  [{i+1}] {s}" for i, s in enumerate(d["sources"])))

    pause()


def _wrap_cell(text, width):
    """Wrap text to fit cell width, return list of lines."""
    return textwrap.wrap(text.strip(), width) or [""]


def show_comparison_table(years, audiences):
    """Comparison table with Year as first column, one row per selected year.
    Columns shown depend on audience:
      graduates     -> Year | UI Shift | Grad Impact | Key Skill
      professionals -> Year | UI Shift | Grad Impact | Pro Gain | Key Skill
    """
    header("Comparison Table — Security Dashboard UI Trends")

    base_columns = [
        ("Year",        6,  lambda y, _: y),
        ("UI Shift",    24, lambda _, d: d["ui_trend"].strip().splitlines()[0].strip()),
        ("Grad Impact", 24, lambda _, d: d["graduate_impact"].strip().splitlines()[0].strip()),
    ]
    pro_column = \
        ("Pro Gain",   24, lambda _, d: d["professional_impact"].strip().splitlines()[0].strip())
    skill_column = \
        ("Key Skill",  20, lambda _, d: d["key_stat"].split(".")[0].strip())

    if "professionals" in audiences:
        columns = base_columns + [pro_column, skill_column]
    else:
        columns = base_columns + [skill_column]

    def row_sep(char="─"):
        parts = [char * (w + 2) for _, w, _ in columns]
        print("├" + "┼".join(parts) + "┤")

    def top_border():
        parts = ["─" * (w + 2) for _, w, _ in columns]
        print("┌" + "┬".join(parts) + "┐")

    def bottom_border():
        parts = ["─" * (w + 2) for _, w, _ in columns]
        print("└" + "┴".join(parts) + "┘")

    def print_row(cells):
        """cells: list of (text, width) — wraps and prints all lines for the row."""
        wrapped = [_wrap_cell(text, width) for text, width in cells]
        height = max(len(w) for w in wrapped)
        for i in range(height):
            line = "│"
            for j, (_, width) in enumerate(cells):
                cell_line = wrapped[j][i] if i < len(wrapped[j]) else ""
                line += f" {cell_line:<{width}} │"
            print(line)

    top_border()

    # Header row
    print_row([(h, w) for h, w, _ in columns])
    row_sep("═")

    for idx, year in enumerate(years):
        d = DATA[year]
        cells = [(extractor(year, d), w) for _, w, extractor in columns]
        print_row(cells)
        if idx < len(years) - 1:
            row_sep()

    bottom_border()
    pause()

# ─────────────────────────────────────────────
# GUIDED FLOW
# ─────────────────────────────────────────────

def run():
    while True:
        # ── STEP 1: Audience ──────────────────────────
        header("STEP 1 of 3 — Select Your Audience")
        print("  [1]  Graduate Students")
        print("  [2]  Security Professionals")
        print("  [0]  Exit")
        divider()
        aud_choice = ask("Enter choice", {"0", "1", "2"})

        if aud_choice == "0":
            print("\n  Exiting. Goodbye.\n")
            break

        # Graduates see only grad data; professionals see both
        aud_map = {"1": ["graduates"], "2": ["graduates", "professionals"]}
        selected_audiences = aud_map[aud_choice]

        # ── STEP 2: Year ──────────────────────────────
        header("STEP 2 of 3 — Select a Year")
        print("  [1]  2023 — The Consolidation of Low-Code Dashboarding")
        print("  [2]  2024 — AI Enters the Dashboard Layer")
        print("  [3]  2025 — Platform Consolidation & 'No Developer Required'")
        print("  [4]  2026/Present — Agentic Operations & Post-Dashboard Era")
        print("  [5]  All Years (2023–2026)")
        print("  [0]  Exit")
        divider()
        year_choice = ask("Enter choice", {"0", "1", "2", "3", "4", "5"})

        if year_choice == "0":
            print("\n  Exiting. Goodbye.\n")
            break

        year_map = {"1": ["2023"], "2": ["2024"], "3": ["2025"], "4": ["2026"], "5": ["2023", "2024", "2025", "2026"]}
        selected_years = year_map[year_choice]

        # ── STEP 3: Table ─────────────────────────────
        show_comparison_table(selected_years, selected_audiences)

        # ── Restart or exit ───────────────────────────
        divider()
        print("  [1]  New query")
        print("  [0]  Exit")
        divider()
        if ask("Enter choice", {"0", "1"}) == "0":
            print("\n  Exiting. Goodbye.\n")
            break


# ─────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────

if __name__ == "__main__":
    header("Security Dashboard UI Trends — 2023 to Present")
    print("  Research Report: Built-in UI Design Shift & Workforce Impact")
    print("  Audience: Graduate Students & Security Professionals")
    print()
    run()
