# Security Dashboard UI Trends (2023–Present)

A Python CLI research tool that presents the evolution of built-in UI design in security dashboards from 2023 to the present, and its workforce impact on graduate students and security professionals.

---

## Scope

This tool covers:

- **UI/UX design shifts** in enterprise SIEM and security dashboard platforms year by year (2023, 2024, 2025, 2026/present)
- **Key tools and platforms** that drove each transition (Splunk, Microsoft Sentinel, Elastic/Kibana, Grafana, Datadog, Palo Alto XSIAM, CrowdStrike, Google Security Operations)
- **Graduate student impact** — how the shift from custom front-end development to no-code/AI-generated dashboards has affected entry-level front-end developer roles in the security sector
- **Security professional impact** — how SOC analysts, detection engineers, and security leadership gained dashboard autonomy and what new skills this transition demands

Research period: **2023 – April 2026**  
Primary sources: Splunk, ISC2, Gartner, SANS, Stack Overflow, LinkedIn, vendor documentation and release notes.

---

## Requirements

- Python 3.7+
- No external dependencies — standard library only (`textwrap`)

---

## Usage

```bash
python security_dashboard_trends.py
```

---

## Program Flow

The program is a guided 3-step CLI loop:

```
STEP 1 — Select Audience
  [1] Graduate Students         (table shows grad impact columns only)
  [2] Security Professionals    (table shows both grad and professional columns)
  [0] Exit

STEP 2 — Select Year
  [1] 2023    [2] 2024    [3] 2025    [4] 2026/Present    [5] All Years
  [0] Exit

STEP 3 — Comparison Table rendered based on selections
  [Enter] Continue    [0] Exit

  → Option to start a new query or exit
```

Every prompt exposes `[0] Exit` so the user can leave at any stage without completing the full flow.

---

## Architecture

```
security_dashboard_trends.py
│
├── DATA                        # Dict keyed by year ("2023"–"2026")
│   └── Each entry contains:
│       ├── title               # Year heading string
│       ├── ui_trend            # Narrative of UI/UX shift that year
│       ├── key_tools           # List of platform/tool names
│       ├── graduate_impact     # Narrative of effect on grad job market
│       ├── professional_impact # Narrative of effect on SOC/security roles
│       ├── key_stat            # Supporting statistic string
│       └── sources             # List of "Title — URL" citation strings
│
├── SUMMARY_TABLE               # Pre-formatted Unicode box-draw table (all years)
│
├── Display helpers
│   ├── divider(char)           # Prints a full-width separator line
│   ├── header(text)            # Double-line bordered section header
│   ├── section(title, body)    # Named content block with separator
│   ├── pause()                 # Waits for Enter; [0] exits immediately
│   ├── ask(prompt, valid)      # Validated single-character input loop
│   └── yes_no(prompt)          # Boolean prompt wrapper over ask()
│
├── View functions
│   ├── show_content(years, audiences)       # UI trend + audience impact narrative per year
│   ├── show_full_report(years, audiences)   # Full narrative + sources per year
│   ├── _wrap_cell(text, width)              # Wraps text to fit a table cell
│   └── show_comparison_table(years, audiences)
│       # Renders a Unicode box-draw table:
│       #   Columns built dynamically based on audience selection:
│       #     graduates     → Year | UI Shift | Grad Impact | Key Skill
│       #     professionals → Year | UI Shift | Grad Impact | Pro Gain | Key Skill
│       #   Rows scoped to selected years (1 row or all 4)
│       #   Cell content wraps within fixed column widths
│
└── run()                       # Main loop — drives STEP 1 → 2 → 3 flow
```

---

## Table Rendering

`show_comparison_table` builds the table programmatically at runtime rather than using a static string:

1. **Column schema** is defined as a list of `(header, width, extractor_fn)` tuples where `extractor_fn(year, data_dict) -> str` pulls the relevant field.
2. The **Pro Gain column** is appended only when `"professionals"` is in the selected audiences list.
3. **Cell wrapping** is handled by `_wrap_cell`, which uses `textwrap.wrap` and returns a list of lines. `print_row` determines the tallest cell in the row and pads all others to match height.
4. **Border characters** use Unicode box-drawing (`┌ ┬ ┐ ├ ┼ ┤ └ ┴ ┘ │ ─ ═`) for a clean terminal appearance.

---

## Data Sources

| Source | URL |
|---|---|
| Splunk State of Security 2023 | https://www.splunk.com/en_us/form/state-of-security.html |
| Microsoft Copilot for Security GA | https://blogs.microsoft.com/blog/2024/03/13/microsoft-copilot-for-security-is-generally-available/ |
| Elastic AI Assistant | https://www.elastic.co/guide/en/security/current/ai-assistant.html |
| Grafana 10 Release Notes | https://grafana.com/docs/grafana/latest/whatsnew/whats-new-in-v10-0/ |
| Grafana 11 Release Notes | https://grafana.com/docs/grafana/latest/whatsnew/whats-new-in-v11-0/ |
| Cisco acquires Splunk | https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2024/m03/cisco-completes-acquisition-of-splunk.html |
| ISC2 Cybersecurity Workforce Study | https://www.isc2.org/Research/Workforce-Study |
| Gartner SIEM Magic Quadrant 2024 | https://www.gartner.com/en/documents/magic-quadrant-siem |
| SANS SOC Survey | https://www.sans.org/white-papers/ |
| Stack Overflow Developer Survey | https://survey.stackoverflow.co |
| CrowdStrike Charlotte AI | https://www.crowdstrike.com/en-us/products/charlotte-ai/ |
| Palo Alto XSIAM | https://www.paloaltonetworks.com/cortex/cortex-xsiam |
| Google Security Operations | https://cloud.google.com/security-operations |
| LinkedIn Workforce Insights | https://www.linkedin.com/business/talent/blog/ |
| MITRE ATT&CK Framework | https://attack.mitre.org |

---

## Extending the Tool

**Adding a new year:**
1. Add a new key to `DATA` (e.g. `"2027"`) with the same field structure as existing entries.
2. Add the new option to the year menu in `run()`.
3. Add the year to `year_map` in `run()`.

**Adding a new column to the table:**
1. Define a tuple `(header, width, lambda _, d: d["field"])` and insert it into the `columns` list inside `show_comparison_table`.

**Adding a new audience type:**
1. Add a key to `AUDIENCE_KEYS`.
2. Add the corresponding `_impact` field to each year entry in `DATA`.
3. Add the option to the audience menu in `run()` and update `aud_map`.

---

## License

MIT
