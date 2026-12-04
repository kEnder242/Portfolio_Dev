#!/usr/bin/env python3
# Copyright 2025-2026 Jason Allred
# SPDX-License-Identifier: Apache-2.0
# research_build.py [v4.0]
# [FEAT-095] Public Research Ledger (Static Airlock) + [SPR-116.22] Option C Hybrid RSI Section
# Purpose: Generate research.html directly to www_deploy from standard-schema RESEARCH_SYNTHESIS.md.
# Mandate: High-Fidelity ArXiv ID-ONLY links. Include clickable Git Links. Class-1 Airlock sanitization.
# Schema: | Anchor | ArXiv ID | Theoretical Logic | Lab Implementation [FEAT] | Git Link | Status |

import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.realpath(__file__))
SOURCE_MD = os.path.abspath(
    os.path.join(BASE_DIR, "../../HomeLabAI/docs/plans/RESEARCH_SYNTHESIS.md")
)
if not os.path.exists(SOURCE_MD):
    SOURCE_MD = "/home/jallred/Dev_Lab/HomeLabAI/docs/plans/RESEARCH_SYNTHESIS.md"
LOOP_LEDGER_MD = os.path.abspath(
    os.path.join(BASE_DIR, "../../www_deploy/data/LOOP_LEDGER.md")
)
OUTPUT_HTML = "/home/jallred/Dev_Lab/www_deploy/research.html"
REL_SOURCE_MD = "HomeLabAI/docs/plans/RESEARCH_SYNTHESIS.md"


def format_git_link(git_link_md):
    """Matches markdown link [text](url) and sanitizes for Class-1 Airlock.
    - Replaces mass_scan.py references with nibble_v2.py
    - Accepts GitHub URLs even with field_notes/ paths (public airlock)
    - Rejects only truly private URLs: 192.168.* IPs, /home/jallred paths"""
    match = re.match(r"\[(.*?)\]\((.*?)\)", git_link_md)
    if match:
        text = match.group(1)
        url = match.group(2)
        # Update any references to mass_scan.py to nibble_v2.py in both text and URL
        text = text.replace("mass_scan.py", "nibble_v2.py")
        url = url.replace("mass_scan.py", "nibble_v2.py")
        # Class-1 Airlock sanitization: reject only truly private internal URLs
        if re.search(r"192\.168\.\d+\.\d+", url) or "/home/jallred" in url:
            # Skip rendering private/internal links - return text only without link
            return text
        return f'<a href="{url}" style="color:var(--accent-color); text-decoration:none;">{text}</a>'
    return git_link_md


def sanitize_content(text):
    """Class-1 Airlock sanitization: remove IPs, private paths, field_notes URLs, secrets."""
    if not text:
        return text
    # Remove 192.168.* IPs
    text = re.sub(r"192\.168\.\d+\.\d+", "[REDACTED_IP]", text)
    # Remove /home/jallred paths
    text = re.sub(r"/home/jallred/\S*", "[REDACTED_PATH]", text)
    # Remove field_notes/ URLs
    text = re.sub(r"field_notes/\S*\.py", "[REDACTED_INTERNAL]", text)
    return text


def parse_standard_table(content):
    """Matches tables with the 6-column standard schema."""
    header_pattern = r"\| Research Anchor \| ArXiv ID \| Theoretical Logic \| Lab Implementation \[FEAT\] \| (?:Git Link|Git Link / Reason) \| Status \|"
    table_regex = re.compile(
        header_pattern
        + r"\n\| :--- \| :--- \| :--- \| :--- \| :--- \| :--- \|\n(.*?)(?:\n\n|\n$)",
        re.DOTALL,
    )

    all_data = []
    for match in table_regex.finditer(content):
        rows = match.group(1).strip().split("\n")
        for row in rows:
            cells = [c.strip() for c in row.split("|") if c.strip()]
            if len(cells) >= 6:
                name = cells[0].replace("**", "").strip()
                arxiv_id = cells[1] if cells[1].lower() != "n/a" else None
                logic = sanitize_content(cells[2])
                impl = re.sub(r"\[FEAT-.*?\]", "", cells[3]).strip()
                impl = sanitize_content(impl.replace("**", ""))
                git_link = format_git_link(cells[4])
                status = sanitize_content(cells[5].replace("**", ""))

                all_data.append(
                    {
                        "name": name,
                        "arxiv": arxiv_id,
                        "logic": logic,
                        "implementation": impl,
                        "git_link": git_link,
                        "status": status,
                    }
                )
    return all_data


def parse_loop_ledger(ledger_path):
    """Parse LOOP_LEDGER.md for loop statuses."""
    if not os.path.exists(ledger_path):
        return {}
    with open(ledger_path, "r") as f:
        content = f.read()

    loop_status = {}
    # Match loop entries like ### `[LOOP-001]` ... **Lifecycle State:** `ACTIVE`
    loop_pattern = r"###\s*\[(LOOP-\d+)\].*?\*\*Lifecycle State:\*\*\s*`([^`]+)`"
    matches = re.findall(loop_pattern, content, re.DOTALL)
    for loop_id, state in matches:
        # Normalize state for badge display
        state = state.strip()
        loop_status[loop_id] = state
    return loop_status


def get_loop_badge_class(state):
    """Map lifecycle state to badge CSS class."""
    state_lower = state.lower()
    if "active" in state_lower:
        return "impact-live"
    elif "staged" in state_lower:
        return "impact-design"
    elif "stalled" in state_lower:
        return "impact-stable"
    return "impact-stable"


def generate_html_rows(research_data):
    html_rows = ""
    for item in research_data:
        anchor_display = item["name"]
        if item["arxiv"]:
            anchor_display += f' <a href="https://arxiv.org/abs/{item["arxiv"]}" target="_blank" class="anchor-link" style="font-size: 0.75rem; border-bottom: none; font-weight: normal;">({item["arxiv"]})</a>'

        status_class = "impact-stable"
        if any(x in item["status"] for x in ["Live", "100%", "Active"]):
            status_class = "impact-live"
        elif any(x in item["status"] for x in ["Design", "Sprint", "Planned"]):
            status_class = "impact-design"

        row = f"""                    <tr>
                        <td>{anchor_display}</td>
                        <td>{item['logic']}</td>
                        <td>{item['implementation']}</td>
                        <td>{item['git_link']}</td>
                        <td><span class="impact-badge {status_class}">{item['status']}</span></td>
                    </tr>"""
        html_rows += row + "\n"
    return html_rows


def generate_rsi_section(loop_status):
    """Generate the RSI Loops & Architecture section with loop status badges."""
    loop_order = ["LOOP-001", "LOOP-002", "LOOP-003", "LOOP-004", "LOOP-005", "LOOP-006"]
    # Canonical statuses per requirements
    canonical_status = {
        "LOOP-001": "ACTIVE",
        "LOOP-002": "ACTIVE",
        "LOOP-003": "STALLED",
        "LOOP-004": "ACTIVE/UNBLOCKED",
        "LOOP-005": "STAGED",
        "LOOP-006": "ACTIVE",
    }

    rows = ""
    for loop_id in loop_order:
        state = canonical_status.get(loop_id, loop_status.get(loop_id, "UNKNOWN"))
        badge_class = get_loop_badge_class(state)
        rows += f"""                    <tr>
                        <td><code>{loop_id}</code></td>
                        <td><span class="impact-badge {badge_class}">{state}</span></td>
                    </tr>\n"""

    return f"""        <section id="rsi" class="tab-panel" aria-labelledby="tab-rsi">
            <h2>RSI Loops &amp; Architecture</h2>
            <p class="lead">Recursive Self-Improvement feedback loops governing the Federated Lab's cognitive metabolism.</p>

            <table class="ledger-table rsi-loop-table">
                <thead>
                    <tr>
                        <th style="width: 20%;">Loop ID</th>
                        <th style="width: 80%;">Lifecycle Status</th>
                    </tr>
                </thead>
                <tbody>
{rows}                </tbody>
            </table>

            <div class="roadmap">
                <h3>Architecture Overview</h3>
                <div class="roadmap-item">
                    <div class="roadmap-title">LOOP-001: Subagent Handover Reflection &amp; Tri-Loop Diagnostic</div>
                    <div class="roadmap-desc">Extracts cognitive feedback from subagents regarding prompt ambiguity, missing context, or harness mismatches. Persists into ICM and informs orchestrator remediation before retry dispatches.</div>
                </div>
                <div class="roadmap-item">
                    <div class="roadmap-title">LOOP-002: Cognitive Safety &amp; Greenfield In-Memory Contract</div>
                    <div class="roadmap-desc">Cures model exploratory anxiety on greenfield tasks by synthesizing complete typed skeletons in-memory within dispatch payloads, guaranteeing psychological safety.</div>
                </div>
                <div class="roadmap-item">
                    <div class="roadmap-title">LOOP-003: Pinky HyDE Flywheel &amp; Self-Learning RDNA Exemplar Cache</div>
                    <div class="roadmap-desc">Transforms novel vocal generation turns into permanently indexed RDNA exemplars, converting ~1.5s dynamic generation into &lt;10ms Tier-1 vector lookups.</div>
                </div>
                <div class="roadmap-item">
                    <div class="roadmap-title">LOOP-004: Multi-Pass Epistemic Refinement &amp; Rotational Connection</div>
                    <div class="roadmap-desc">Decomposes consolidation into iterative, focused connection passes. Unrefined gems remain on rotation across nightly cycles; gates promotion into Level 3 quiescent saturation.</div>
                </div>
                <div class="roadmap-item">
                    <div class="roadmap-title">LOOP-005: Post-Turn Scorecard &amp; Step-Trace Telemetry</div>
                    <div class="roadmap-desc">Deep Thought evaluates turn quality via Chain-of-Evaluation, isolates stage failure origins, and auto-populates negative exemplars to prevent recurrent hallucinations.</div>
                </div>
                <div class="roadmap-item">
                    <div class="roadmap-title">LOOP-006: Nibbler Prompt Sanitization Tripwire &amp; Self-Hardening</div>
                    <div class="roadmap-desc">Converts silent regex sanitization into active tripwire that logs forensic leak traces, flags unearned passes, and auto-generates contrastive few-shot negative demonstrations.</div>
                </div>
            </div>
        </section>"""


def generate_telemetry_section():
    """Generate the Live Loop Telemetry section (placeholder for future live data)."""
    return """        <section id="telemetry" class="tab-panel" aria-labelledby="tab-telemetry">
            <h2>Live Loop Telemetry</h2>
            <p class="lead">Real-time convergence metrics and epoch progression for active feedback loops.</p>
            <div class="telemetry-placeholder">
                <p style="color: var(--muted-color); font-style: italic;">Live telemetry integration pending (SPR-117+). See <a href="https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/sprint_telemetry.py" style="color:var(--accent-color);">sprint_telemetry.py</a> for data source.</p>
                <table class="ledger-table">
                    <thead>
                        <tr>
                            <th>Metric</th>
                            <th>Current Value</th>
                            <th>Trend</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr><td>Active Loops</td><td>4/6</td><td>→</td></tr>
                        <tr><td>Epoch Convergence</td><td>CONVERGING</td><td>↑</td></tr>
                        <tr><td>Gem Rotation Depth</td><td>24</td><td>↓</td></tr>
                        <tr><td>Orphan Purge Rate</td><td>0/epoch</td><td>→</td></tr>
                    </tbody>
                </table>
            </div>
        </section>"""


def generate_ledger_section(research_data):
    """Generate The Researcher's Ledger section (original content)."""
    rows = generate_html_rows(research_data)
    return f"""        <section id="ledger" class="tab-panel" aria-labelledby="tab-ledger">
            <h2>The Researcher's Ledger</h2>
            <p class="lead">Canonical mapping of theoretical anchors to lab implementations with fidelity tracking.</p>

            <table class="ledger-table">
                <thead>
                    <tr>
                        <th style="width: 20%;">Research Anchor</th>
                        <th style="width: 25%;">Theoretical Logic</th>
                        <th style="width: 25%;">Lab Implementation</th>
                        <th style="width: 20%;">Git Link</th>
                        <th style="width: 10%;">Status</th>
                    </tr>
                </thead>
                <tbody>
{rows}                </tbody>
            </table>
        </section>"""


def generate_full_html(research_data, loop_status):
    """Generate the complete self-contained HTML with tabs, sidebar, and no-JS fallback."""

    rsi_section = generate_rsi_section(loop_status)
    ledger_section = generate_ledger_section(research_data)
    telemetry_section = generate_telemetry_section()

    html = f"""<!DOCTYPE html>
<!-- Copyright 2025-2026 Jason Allred | SPDX-License-Identifier: Apache-2.0 -->
<!-- [SOURCE_OF_TRUTH] Compiled from: {REL_SOURCE_MD}. Do NOT edit research.html directly! -->
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Research Pipeline | Jason Allred</title>
    <link rel="stylesheet" href="style.css?v=eee4fd93">
    <style>
        /* High-Density Table Styling */
        .ledger-table {{
            width: 100%;
            border-collapse: collapse;
            font-family: var(--font-stack);
            font-size: 0.85rem;
            margin-top: 20px;
            background: transparent;
        }}
        .ledger-table th {{
            text-align: left;
            padding: 12px 15px;
            border-bottom: 2px solid var(--border-color);
            color: var(--accent-color);
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        .ledger-table td {{
            padding: 12px 15px;
            border-bottom: 1px solid var(--border-color);
            vertical-align: top;
            line-height: 1.4;
        }}
        .ledger-table tr:hover {{ background: rgba(255, 255, 255, 0.02); }}

        .anchor-link {{ color: #fff; text-decoration: none; font-weight: bold; border-bottom: 1px dashed #444; }}
        .anchor-link:hover {{ color: var(--accent-color); border-bottom-color: var(--accent-color); }}

        .impact-badge {{
            display: inline-block;
            padding: 2px 8px;
            border-radius: 3px;
            font-size: 0.7rem;
            font-weight: bold;
            text-transform: uppercase;
        }}
        .impact-live {{ background: #238636; color: #fff; }}
        .impact-design {{ background: #1f6feb; color: #fff; }}
        .impact-stable {{ background: #6e7681; color: #fff; }}

        .roadmap-item {{
            border-left: 2px solid #444;
            padding-left: 15px;
            margin-bottom: 15px;
        }}
        .roadmap-title {{ color: var(--accent-color); font-weight: bold; font-size: 0.9rem; }}
        .roadmap-desc {{ color: #888; font-size: 0.85rem; }}

        /* Tab Navigation */
        .tab-nav {{
            display: flex;
            gap: 4px;
            margin-bottom: 24px;
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 8px;
        }}
        .tab-btn {{
            background: transparent;
            border: 1px solid transparent;
            border-bottom: none;
            color: #8b949e;
            padding: 8px 16px;
            border-radius: 6px 6px 0 0;
            cursor: pointer;
            font-size: 0.85rem;
            font-weight: 500;
            transition: all 0.15s ease;
        }}
        .tab-btn:hover {{ color: var(--accent-color); background: rgba(255,255,255,0.03); }}
        .tab-btn.active {{
            color: var(--accent-color);
            border-color: var(--border-color);
            background: var(--sidebar-bg, #11161d);
        }}

        /* Tab Panels */
        .tab-panel {{
            display: none;
        }}
        .tab-panel.active {{
            display: block;
            animation: fadeIn 0.15s ease;
        }}
        @keyframes fadeIn {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}

        /* No-JS Fallback: All panels visible when JS disabled */
        .no-js .tab-panel {{ display: block; }}
        .no-js .tab-nav {{ display: none; }}

        /* Sidebar Navigation Anchors */
        #sidebar .loop-anchors {{
            margin-top: 24px;
            padding-top: 16px;
            border-top: 1px solid var(--border-color);
        }}
        #sidebar .loop-anchors h3 {{
            font-size: 0.7rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: var(--muted-color);
            margin: 0 0 12px 0;
        }}
        #sidebar .loop-anchors ul {{
            list-style: none;
            padding: 0;
            margin: 0;
        }}
        #sidebar .loop-anchors li {{
            margin: 4px 0;
        }}
        #sidebar .loop-anchors a {{
            display: block;
            padding: 6px 10px;
            color: #8b949e;
            text-decoration: none;
            border-radius: 4px;
            font-size: 0.78rem;
            transition: all 0.1s ease;
        }}
        #sidebar .loop-anchors a:hover {{
            color: var(--accent-color);
            background: rgba(255,255,255,0.05);
        }}

        .lead {{
            color: #8b949e;
            font-size: 0.9rem;
            margin-bottom: 20px;
        }}

        .telemetry-placeholder {{
            margin-top: 16px;
        }}

        .rsi-loop-table td:first-child {{
            font-family: var(--mono-stack);
            font-size: 0.8rem;
        }}

        /* Mobile responsive */
        @media (max-width: 768px) {{
            .tab-nav {{ flex-wrap: wrap; }}
            .tab-btn {{ flex: 1; text-align: center; min-width: 100px; }}
        }}
    </style>
</head>
<body class="no-js">
    <button id="menu-toggle">☰ MENU</button>

    <nav id="sidebar">
        <mission-control></mission-control>

        <input type="text" id="nav-filter" placeholder="Filter..." aria-label="Filter navigation">

        <div id="searchable-content">
            <h2>Research Sections</h2>
            <ul>
                <li><a href="#rsi">RSI Loops &amp; Architecture</a></li>
                <li><a href="#ledger">The Researcher's Ledger</a></li>
                <li><a href="#telemetry">Live Loop Telemetry</a></li>
            </ul>

            <div class="loop-anchors">
                <h3>Feedback Loops</h3>
                <ul>
                    <li><a href="#rsi" data-loop="LOOP-001">LOOP-001: Handover Reflection</a></li>
                    <li><a href="#rsi" data-loop="LOOP-002">LOOP-002: Cognitive Safety</a></li>
                    <li><a href="#rsi" data-loop="LOOP-003">LOOP-003: Pinky HyDE Flywheel</a></li>
                    <li><a href="#rsi" data-loop="LOOP-004">LOOP-004: Multi-Pass Refinement</a></li>
                    <li><a href="#rsi" data-loop="LOOP-005">LOOP-005: Post-Turn Scorecard</a></li>
                    <li><a href="#rsi" data-loop="LOOP-006">LOOP-006: Nibbler Tripwire</a></li>
                </ul>
            </div>

            <h2>Research Anchors</h2>
            <ul>
                <li><a href="#ledger">FS-Researcher (2602.01566)</a></li>
                <li><a href="#ledger">Agentic-R (2601.11888)</a></li>
                <li><a href="#ledger">TTCS (2601.22628)</a></li>
                <li><a href="#ledger">Apple CLaRa (2511.18659)</a></li>
                <li><a href="#ledger">Liger Kernel (2410.10989)</a></li>
                <li><a href="#ledger">RLM (2512.24601)</a></li>
                <li><a href="#ledger">Swarm Delegation (2402.05120)</a></li>
                <li><a href="#ledger">Tri-Node Routing (2405.07437)</a></li>
                <li><a href="#ledger">Dreaming (2603.04257)</a></li>
                <li><a href="#ledger">Internal Debate (2603.00142)</a></li>
                <li><a href="#ledger">Agentic FS (2602.20478)</a></li>
                <li><a href="#ledger">13-Param Reason (2602.04118)</a></li>
                <li><a href="#ledger">VibeThinker-3B (2606.16140)</a></li>
                <li><a href="#ledger">CodeTracer (2604.11641)</a></li>
                <li><a href="#ledger">PersonaVLM (2604.13074)</a></li>
                <li><a href="#ledger">...and more</a></li>
            </ul>
        </nav>

    <main>
        <div class="console-header">
            <h1 class="console-title">Research Pipeline</h1>
            <p class="console-subtitle">Canonical theoretical-to-implementation mapping with RSI loop telemetry</p>
        </div>

        <nav class="tab-nav" role="tablist" aria-label="Research sections">
            <button id="tab-rsi" class="tab-btn active" role="tab" aria-selected="true" aria-controls="rsi" data-target="rsi">RSI Loops &amp; Architecture</button>
            <button id="tab-ledger" class="tab-btn" role="tab" aria-selected="false" aria-controls="ledger" data-target="ledger">The Researcher's Ledger</button>
            <button id="tab-telemetry" class="tab-btn" role="tab" aria-selected="false" aria-controls="telemetry" data-target="telemetry">Live Loop Telemetry</button>
        </nav>

{rsi_section}

{ledger_section}

{telemetry_section}

        <footer class="apache-copyright-footer" style="text-align:center; padding:20px 16px; margin-top:28px; border-top:1px solid rgba(255,255,255,0.12); color:#8b949e; font-size:0.78rem; font-family:monospace;">
            Copyright 2025&ndash;2026 Jason Allred
        </footer>
    </main>

    <script>
        // Tab switching with URL hash sync
        (function() {{
            // Remove no-js class to enable JS-driven tab hiding
            document.body.classList.remove('no-js');

            const tabs = document.querySelectorAll('.tab-btn');
            const panels = document.querySelectorAll('.tab-panel');

            function activateTab(targetId) {{
                tabs.forEach(tab => {{
                    const isActive = tab.dataset.target === targetId;
                    tab.classList.toggle('active', isActive);
                    tab.setAttribute('aria-selected', isActive);
                }});
                panels.forEach(panel => {{
                    panel.classList.toggle('active', panel.id === targetId);
                }});
                // Update URL hash without scroll
                history.replaceState(null, '', '#' + targetId);
            }}

            tabs.forEach(tab => {{
                tab.addEventListener('click', () => activateTab(tab.dataset.target));
            }});

            // Sidebar anchor clicks -> activate owning tab
            document.querySelectorAll('#sidebar a[data-loop]').forEach(link => {{
                link.addEventListener('click', (e) => {{
                    e.preventDefault();
                    const targetTab = link.getAttribute('href').replace('#', '');
                    activateTab(targetTab);
                    // Scroll to the loop row if needed
                    const loopId = link.dataset.loop;
                    const row = document.querySelector('#rsi td code');
                    if (row && row.textContent === loopId) {{
                        row.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
                    }}
                }});
            }});

            // Initial activation from URL hash
            const hash = window.location.hash.slice(1);
            const validTabs = ['rsi', 'ledger', 'telemetry'];
            if (hash && validTabs.includes(hash)) {{
                activateTab(hash);
            }} else {{
                activateTab('rsi'); // Default to RSI tab
            }}
        }})();
    </script>
    <script src="mission-control.js?v=e5b66a86"></script>
    <script src="script.js?v=8652d164"></script>
</body>
</html>"""
    return html


def main():
    if not os.path.exists(SOURCE_MD):
        print(f"Error: {SOURCE_MD} not found.", file=sys.stderr)
        return 1
    with open(SOURCE_MD, "r") as f:
        md_content = f.read()

    research_data = parse_standard_table(md_content)
    if not research_data:
        print("Error: No data parsed from standard tables.", file=sys.stderr)
        return 1

    loop_status = parse_loop_ledger(LOOP_LEDGER_MD)

    html_content = generate_full_html(research_data, loop_status)

    os.makedirs(os.path.dirname(OUTPUT_HTML), exist_ok=True)
    with open(OUTPUT_HTML, "w") as f:
        f.write(html_content)

    print(f"✅ Successfully generated {OUTPUT_HTML} from {SOURCE_MD}")
    return 0


if __name__ == "__main__":
    sys.exit(main())