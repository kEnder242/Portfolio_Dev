#!/usr/bin/env python3
# Copyright 2025-2026 Jason Allred
# SPDX-License-Identifier: Apache-2.0
# research_build.py [v5.0]
# [FEAT-095] Public Research Ledger (Static Airlock) + [SPR-116.22] Continuous-Flow RSI & Research Ledger
# Purpose: Generate www_deploy/research.html directly from RESEARCH_SYNTHESIS.md + LOOP_LEDGER.md.
# Mandate: Continuous vertical flow (stories.html sidebar + smooth anchors; no hiding tabs),
#          ledger-aligned RSI Loops table (Loop ID | Name | Overview | Status), Class-1 Airlock sanitization.
# Schema: | Research Anchor | ArXiv ID | Theoretical Logic | Lab Implementation [FEAT] | Git Link | Status |

import html
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.realpath(__file__))
SOURCE_MD = os.path.abspath(
    os.path.join(BASE_DIR, "../../HomeLabAI/docs/plans/RESEARCH_SYNTHESIS.md")
)
if not os.path.exists(SOURCE_MD):
    SOURCE_MD = "/home/jallred/Dev_Lab/HomeLabAI/docs/plans/RESEARCH_SYNTHESIS.md"

LOOP_LEDGER_MD = os.path.abspath(os.path.join(BASE_DIR, "data/LOOP_LEDGER.md"))
if not os.path.exists(LOOP_LEDGER_MD):
    LOOP_LEDGER_MD = os.path.abspath(
        os.path.join(BASE_DIR, "../../www_deploy/data/LOOP_LEDGER.md")
    )

OUTPUT_HTML = "/home/jallred/Dev_Lab/www_deploy/research.html"
REL_SOURCE_MD = "HomeLabAI/docs/plans/RESEARCH_SYNTHESIS.md + Portfolio_Dev/field_notes/data/LOOP_LEDGER.md"


def slugify(text, prefix=""):
    """Create a deterministic, HTML-safe anchor slug."""
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return f"{prefix}{slug}" if prefix else slug


def clean_inline_markdown(text):
    """Convert light inline markdown/LaTeX from DNA docs into clean sanitized HTML."""
    if not text:
        return ""
    text = sanitize_content(text)
    # Clean known LaTeX expressions from LOOP_LEDGER.md before HTML-escaping
    text = text.replace(r"$\sim 1.5\text{s}$", "~1.5s")
    text = text.replace(r"$<10\text{ms}$", "<10ms")
    text = re.sub(r"\$([^$]+)\$", lambda m: m.group(1).replace(r"\rightarrow", "→").replace(r"\to", "→"), text)
    escaped = html.escape(text, quote=False)
    # Render inline `code` spans cleanly
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    return escaped


def format_git_link(git_link_md):
    """Matches markdown link [text](url) and sanitizes for Class-1 Airlock.
    - Replaces mass_scan.py references with nibble_v2.py
    - Accepts GitHub URLs even with field_notes/ paths (public airlock)
    - Rejects only truly private URLs: 192.168.* IPs, /home/jallred paths"""
    match = re.match(r"\[(.*?)\]\((.*?)\)", git_link_md)
    if match:
        text = match.group(1)
        url = match.group(2)
        text = text.replace("mass_scan.py", "nibble_v2.py")
        url = url.replace("mass_scan.py", "nibble_v2.py")
        if re.search(r"192\.168\.\d+\.\d+", url) or "/home/jallred" in url:
            return html.escape(text)
        return (
            f'<a href="{html.escape(url, quote=True)}" '
            f'style="color:var(--accent-color); text-decoration:none;">'
            f"{html.escape(text)}</a>"
        )
    return html.escape(sanitize_content(git_link_md))


def sanitize_content(text):
    """Class-1 Airlock sanitization: remove IPs, private paths, internal script paths."""
    if not text:
        return text
    text = re.sub(r"192\.168\.\d+\.\d+", "[REDACTED_IP]", text)
    text = re.sub(r"/home/jallred/\S*", "[REDACTED_PATH]", text)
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
    used_slugs = set()
    for match in table_regex.finditer(content):
        rows = match.group(1).strip().split("\n")
        for row in rows:
            cells = [c.strip() for c in row.split("|") if c.strip()]
            if len(cells) >= 6:
                name = cells[0].replace("**", "").strip()
                arxiv_id = cells[1] if cells[1].lower() != "n/a" else None
                logic = clean_inline_markdown(cells[2])
                impl = re.sub(r"\[FEAT-.*?\]", "", cells[3]).strip()
                impl = clean_inline_markdown(impl.replace("**", ""))
                git_link = format_git_link(cells[4])
                status = html.escape(sanitize_content(cells[5].replace("**", "")))

                base_slug = slugify(name, prefix="anchor-")
                anchor_id = base_slug
                suffix = 2
                while anchor_id in used_slugs:
                    anchor_id = f"{base_slug}-{suffix}"
                    suffix += 1
                used_slugs.add(anchor_id)

                all_data.append(
                    {
                        "id": anchor_id,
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
    """Parse LOOP_LEDGER.md for canonical Loop ID, Name, Overview, and Lifecycle State."""
    if not os.path.exists(ledger_path):
        return []
    with open(ledger_path, "r") as f:
        content = f.read()

    # Split on ### `[LOOP-xxx]` or ### [LOOP-xxx] headings
    entry_pattern = re.compile(
        r"^###\s+`?\[(LOOP-\d+)\]`?\s+(.+?)\s*$(.*?)(?=^###\s+`?\[LOOP-\d+\]`?|^---\s*$|\Z)",
        re.MULTILINE | re.DOTALL,
    )

    loops = []
    for match in entry_pattern.finditer(content):
        loop_id = match.group(1).strip()
        name = match.group(2).strip()
        body = match.group(3)

        state_match = re.search(r"\*\*Lifecycle State:\*\*\s*`([^`]+)`", body)
        status = state_match.group(1).strip() if state_match else "UNKNOWN"

        desc_match = re.search(r"\*\*Description:\*\*\s*(.+)", body)
        overview = desc_match.group(1).strip() if desc_match else ""

        # Concise sidebar label (strip trailing " Loop" and secondary clause after "&" if long)
        short_name = re.sub(r"\s+Loop$", "", name)
        if len(short_name) > 30 and " & " in short_name:
            short_name = short_name.split(" & ", 1)[0].strip()

        loops.append(
            {
                "id": loop_id.lower(),
                "loop_id": loop_id,
                "name": name,
                "short_name": short_name,
                "overview": clean_inline_markdown(overview),
                "status": status,
            }
        )
    return loops


def get_loop_badge_class(state):
    """Map lifecycle state to badge CSS class."""
    state_lower = state.lower()
    if "active" in state_lower:
        return "impact-live"
    if "staged" in state_lower:
        return "impact-design"
    if "stalled" in state_lower:
        return "impact-stalled"
    return "impact-stable"


def generate_rsi_section(loops):
    """Generate the RSI Feedback Loops section as a ledger-aligned 4-column table."""
    rows = ""
    for loop in loops:
        badge_class = get_loop_badge_class(loop["status"])
        rows += f"""                    <tr id="{loop['id']}">
                        <td><code>{html.escape(loop['loop_id'])}</code></td>
                        <td><strong>{html.escape(loop['name'])}</strong></td>
                        <td>{loop['overview']}</td>
                        <td><span class="impact-badge {badge_class}">{html.escape(loop['status'])}</span></td>
                    </tr>\n"""

    return f"""        <section id="rsi" class="research-section">
            <h2 class="section-title">RSI Feedback Loops</h2>
            <p class="lead">Recursive Self-Improvement closed loops tracked in the Lab Loop Ledger (<code>BKM-069</code> / <code>VIBE-009</code>).</p>

            <table class="ledger-table rsi-loop-table">
                <thead>
                    <tr>
                        <th style="width: 12%;">Loop ID</th>
                        <th style="width: 24%;">Name</th>
                        <th style="width: 52%;">Overview</th>
                        <th style="width: 12%;">Status</th>
                    </tr>
                </thead>
                <tbody>
{rows}                </tbody>
            </table>
        </section>"""


def generate_html_rows(research_data):
    html_rows = ""
    for item in research_data:
        anchor_display = f"<strong>{html.escape(item['name'])}</strong>"
        if item["arxiv"]:
            arxiv_val = item["arxiv"].strip()
            if re.match(r"^\d{4}\.\d{4,5}(?:v\d+)?$", arxiv_val):
                anchor_display += (
                    f' <a href="https://arxiv.org/abs/{html.escape(arxiv_val, quote=True)}" '
                    f'target="_blank" rel="noopener noreferrer" class="anchor-link" '
                    f'style="font-size: 0.75rem; border-bottom: none; font-weight: normal;">'
                    f"({html.escape(arxiv_val)})</a>"
                )
            else:
                anchor_display += (
                    f' <span style="font-size: 0.75rem; color: var(--sub-color);">'
                    f"({html.escape(arxiv_val)})</span>"
                )

        status_class = "impact-stable"
        if any(x in item["status"] for x in ["Live", "100%", "Active"]):
            status_class = "impact-live"
        elif any(x in item["status"] for x in ["Design", "Sprint", "Planned"]):
            status_class = "impact-design"

        row = f"""                    <tr id="{item['id']}">
                        <td>{anchor_display}</td>
                        <td>{item['logic']}</td>
                        <td>{item['implementation']}</td>
                        <td>{item['git_link']}</td>
                        <td><span class="impact-badge {status_class}">{item['status']}</span></td>
                    </tr>"""
        html_rows += row + "\n"
    return html_rows


def generate_ledger_section(research_data):
    """Generate The Researcher's Ledger section."""
    rows = generate_html_rows(research_data)
    return f"""        <section id="ledger" class="research-section">
            <h2 class="section-title">The Researcher's Ledger</h2>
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


def generate_sidebar_loop_links(loops):
    items = ""
    for loop in loops:
        items += (
            f'                    <li><a href="#{loop["id"]}" '
            f'title="{html.escape(loop["name"], quote=True)}">'
            f'{html.escape(loop["loop_id"])}: {html.escape(loop["short_name"])}</a></li>\n'
        )
    return items


def generate_sidebar_anchor_links(research_data):
    items = ""
    for item in research_data:
        label = item["name"]
        if item["arxiv"]:
            label += f" ({item['arxiv']})"
        items += f'                <li><a href="#{item["id"]}">{html.escape(label)}</a></li>\n'
    return items


def generate_full_html(research_data, loops):
    """Generate the complete self-contained continuous-scroll HTML with sidebar navigation."""
    rsi_section = generate_rsi_section(loops)
    ledger_section = generate_ledger_section(research_data)
    loop_links = generate_sidebar_loop_links(loops)
    anchor_links = generate_sidebar_anchor_links(research_data)

    html_doc = f"""<!DOCTYPE html>
<!-- Copyright 2025-2026 Jason Allred | SPDX-License-Identifier: Apache-2.0 -->
<!-- [SOURCE_OF_TRUTH] Compiled from: {REL_SOURCE_MD}. Do NOT edit research.html directly! -->
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Research Pipeline | Jason Allred</title>
    <link rel="stylesheet" href="style.css?v=eee4fd93">
    <style>
        main {{
            scroll-behavior: smooth;
        }}

        /* Section Flow (Continuous vertical scroll modeled on stories.html) */
        .research-section {{
            scroll-margin-top: 24px;
            margin-bottom: 48px;
        }}
        .research-section + .research-section {{
            padding-top: 32px;
            border-top: 1px solid var(--border-color);
        }}
        .section-title {{
            color: var(--heading-color);
            font-size: 1.35rem;
            margin: 0 0 8px 0;
            padding-bottom: 8px;
            border-bottom: 1px solid var(--border-color);
        }}

        /* High-Density Table Styling */
        .ledger-table {{
            width: 100%;
            border-collapse: collapse;
            font-family: var(--font-stack);
            font-size: 0.85rem;
            margin-top: 16px;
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
            line-height: 1.45;
        }}
        .ledger-table tbody tr {{
            scroll-margin-top: 24px;
            transition: background-color 0.2s ease;
        }}
        .ledger-table tr:hover {{ background: rgba(255, 255, 255, 0.025); }}
        .ledger-table tbody tr:target {{
            background: rgba(77, 170, 252, 0.10);
            outline: 1px solid rgba(77, 170, 252, 0.45);
        }}

        .anchor-link {{ color: #fff; text-decoration: none; font-weight: bold; border-bottom: 1px dashed #444; }}
        .anchor-link:hover {{ color: var(--accent-color); border-bottom-color: var(--accent-color); }}

        .impact-badge {{
            display: inline-block;
            padding: 2px 8px;
            border-radius: 3px;
            font-size: 0.7rem;
            font-weight: bold;
            text-transform: uppercase;
            white-space: nowrap;
        }}
        .impact-live {{ background: #238636; color: #fff; }}
        .impact-design {{ background: #1f6feb; color: #fff; }}
        .impact-stalled {{ background: #9e6a03; color: #fff; }}
        .impact-stable {{ background: #6e7681; color: #fff; }}

        /* Sidebar Navigation Anchors (Preserved clean styling) */
        #sidebar .loop-anchors {{
            margin-top: 20px;
            padding-top: 14px;
            border-top: 1px solid var(--border-color);
        }}
        #sidebar .loop-anchors h2 {{
            font-size: 0.7rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: var(--sub-color);
            margin: 0 0 10px 0;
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
            background: rgba(255, 255, 255, 0.05);
        }}

        .lead {{
            color: #8b949e;
            font-size: 0.9rem;
            margin: 6px 0 18px 0;
        }}

        .rsi-loop-table td:first-child {{
            font-family: var(--font-stack);
            font-size: 0.8rem;
            white-space: nowrap;
        }}
    </style>
</head>
<body>
    <button id="menu-toggle">☰ MENU</button>

    <nav id="sidebar">
        <mission-control></mission-control>

        <input type="text" id="nav-filter" placeholder="Filter..." aria-label="Filter navigation">

        <div id="searchable-content">
            <h2>Research Sections</h2>
            <ul>
                <li><a href="#ledger">The Researcher's Ledger</a></li>
                <li><a href="#rsi">RSI Feedback Loops</a></li>
            </ul>

            <div class="loop-anchors">
                <h2>Feedback Loops</h2>
                <ul>
{loop_links}                </ul>
            </div>

            <h2>Research Anchors</h2>
            <ul>
{anchor_links}            </ul>
        </div>
    </nav>

    <main>
        <div class="console-header">
            <h1 class="console-title">Research Pipeline</h1>
            <p class="console-subtitle">Canonical theoretical-to-implementation ledger and closed-loop RSI architecture</p>
        </div>

{ledger_section}

{rsi_section}

        <footer class="apache-copyright-footer" style="text-align:center; padding:20px 16px; margin-top:28px; border-top:1px solid rgba(255,255,255,0.12); color:#8b949e; font-size:0.78rem; font-family:monospace;">
            Copyright 2025&ndash;2026 Jason Allred
        </footer>
    </main>

    <script src="mission-control.js?v=e5b66a86"></script>
    <script src="script.js?v=8652d164"></script>
</body>
</html>
"""
    return html_doc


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

    loops = parse_loop_ledger(LOOP_LEDGER_MD)
    if not loops:
        print(f"Error: No feedback loops parsed from {LOOP_LEDGER_MD}.", file=sys.stderr)
        return 1

    html_content = generate_full_html(research_data, loops)

    os.makedirs(os.path.dirname(OUTPUT_HTML), exist_ok=True)
    with open(OUTPUT_HTML, "w") as f:
        f.write(html_content)

    print(
        f"✅ Successfully generated {OUTPUT_HTML} ({len(loops)} RSI loops, {len(research_data)} research anchors)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
