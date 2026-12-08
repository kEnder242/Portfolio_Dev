# Copyright 2025-2026 Jason Allred
# SPDX-License-Identifier: Apache-2.0
import json
import logging
import os
import random
import sys
import time

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from ai_engine_v2 import get_engine_v2
from utils import update_status

# Config
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")


def cosine_similarity(a, b):
    import numpy as np

    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


import re


def _has_technical_evidence(text: str) -> bool:
    """Detect hard technical evidence in a gem's evidence string.

    Returns True if the text contains any of:
      - Memory/register hex addresses  (0x..., hex with 0x prefix, 4+ digits)
      - CLI flags                     (--foo, -v, --force)
      - Script/code file extensions   (.py, .sh, .js, .ts, .c, .cpp, .rb, .pl, .go, .rs, .java, .ipynb)
      - Hardware / firmware acronyms  (RAPL, PECI, MSR, PCIe, I2C, IPMI, BMC,
                                       OpenBMC, BIOS, PythonSV, ITP, JTAG)
    """
    if not isinstance(text, str) or not text:
        return False

    # 1. Hex register / address patterns (0x + 2+ hex digits)
    if re.search(r"0x[0-9a-fA-F]{2,}", text):
        return True

    # 2. CLI flags (--long-flag or -single-char, not at line-start)
    if re.search(r"(?<!\S)--[a-zA-Z][\w-]+", text):
        return True
    if re.search(r"(?<!\S)-[a-zA-Z](?=\s|$|[,:;])", text):
        return True

    # 3. Script / code file extensions
    tech_exts = (
        r"\.(py|sh|bash|js|ts|c|cpp|h|hpp|rb|pl|pm|go|rs|java|ipynb|json|yaml|yml|toml|ini|cfg|conf|xml|csv)\b"
    )
    if re.search(tech_exts, text):
        return True

    # 4. Hardware / firmware acronyms (word-boundary match, case-sensitive for most)
    hw_acronyms = (
        r"\bRAPL\b",
        r"\bPECI\b",
        r"\bMSR\b",
        r"\bPCIe\b",
        r"\bI2C\b",
        r"\bIPMI\b",
        r"\bBMC\b",
        r"\bOpenBMC\b",
        r"\bBIOS\b",
        r"\bPythonSV\b",
        r"\bITP\b",
        r"\bJTAG\b",
    )
    for pattern in hw_acronyms:
        if re.search(pattern, text):
            return True

    return False


# [FEAT-067 / Story 106.8] Platform Release & Active Debug Windows
PLATFORM_ERA_MAP = {
    r"\bGrantley\b": (2014, "2014-Q2"),
    r"\bHaswell\b": (2013, "2013-Q3"),
    r"\bBroadwell\b": (2015, "2015-Q1"),
    r"\bPurley\b|\bSkylake[- ]SP\b": (2017, "2017-Q3"),
    r"\bCascade Lake\b": (2019, "2019-Q2"),
    r"\bWhitley\b|\bIce Lake[- ]SP\b|\bICX\b": (2020, "2020-Q4"),
    r"\bEagle Stream\b|\bSapphire Rapids\b|\bSPR\b": (2023, "2023-Q1"),
    r"\bBirch Stream\b|\bGranite Rapids\b|\bGNR\b": (2024, "2024-Q3"),
    r"\bSierra Forest\b|\bSRF\b": (2024, "2024-Q2"),
    r"\bKayak\b|\bMontana\b": (2023, "2023-Q4"),
    r"\bOakstream\b": (2020, "2020-Q3"),
}


_MAP_CACHE = {}


def get_companion_map(source_file: str) -> dict | None:
    """Load navigational companion map (.map.json) if available for a source notes file."""
    if not source_file:
        return None
    from pathlib import Path
    stem = Path(source_file).stem
    if stem in _MAP_CACHE:
        return _MAP_CACHE[stem]
    map_path = os.path.join(DATA_DIR, f"{stem}.map.json")
    if os.path.exists(map_path):
        try:
            with open(map_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                _MAP_CACHE[stem] = data
                return data
        except Exception:
            pass
    _MAP_CACHE[stem] = None
    return None


def resolve_gem_anchors(gem: dict, file_name: str = "") -> dict:
    """
    [FEAT-683 / Story 109.10] Resolves spatial and temporal anchors for a gem
    without date-guessing defaults (06-01 or 2024).
    """
    src_file = gem.get("source_file") or file_name or ""
    line_start = gem.get("line_start", 1)
    line_end = gem.get("line_end", line_start)

    spatial_anchor = {
        "source_file": os.path.basename(src_file) if src_file else "unknown",
        "line_start": line_start,
        "line_end": line_end,
    }

    # Check companion map
    comp_map = get_companion_map(src_file)
    implied_era = None
    if comp_map:
        for sec in comp_map.get("sections", []):
            if sec.get("line_start", 0) <= line_start <= sec.get("line_end", 0):
                implied_era = sec.get("implied_era")
                break

    doc_date = gem.get("date") or gem.get("document_date") or ""

    # Extract true year from doc_date or filename
    year_match = re.search(r"(?<!\d)(20\d{2})(?!\d)", (str(doc_date) + " " + str(src_file)))
    inferred_year = int(year_match.group(1)) if year_match else None

    # Exact document date takes precedence over coarse companion map implied_era
    if doc_date and len(str(doc_date)) >= 7 and "-" in str(doc_date):
        doc_date_str = str(doc_date)
        event_era = doc_date_str
        event_year = inferred_year or (int(doc_date_str[:4]) if doc_date_str[:4].isdigit() else None)
        try:
            m = int(doc_date_str[5:7])
            quarter = f"{event_year}-Q{(m - 1) // 3 + 1}"
        except Exception:
            quarter = f"{event_year}-Q1" if event_year else "Unknown"
        precision = "EXACT" if len(doc_date_str) >= 10 else "MONTH"
    elif implied_era:
        event_era = implied_era
        event_year = int(implied_era.split("-")[0]) if implied_era[:4].isdigit() else inferred_year
        quarter = implied_era if "-Q" in implied_era else (f"{event_year}-Q1" if event_year else "Unknown")
        precision = "QUARTER"
    elif inferred_year:
        event_era = f"{inferred_year}"
        event_year = inferred_year
        quarter = f"{inferred_year}-Q1"
        precision = "YEAR"
    else:
        event_era = "Unknown"
        event_year = None
        quarter = "Unknown"
        precision = "UNKNOWN"

    temporal_anchor = {
        "era": event_era,
        "year": event_year,
        "quarter": quarter,
        "precision": precision,
    }

    return {
        "spatial_anchor": spatial_anchor,
        "temporal_anchor": temporal_anchor,
        "event_era": event_era,
        "event_year": event_year,
        "event_quarter": quarter,
        "document_date": doc_date,
        "temporal_confidence": 0.90 if precision in ("EXACT", "QUARTER") else 0.60,
        "temporal_provenance": "companion_map" if implied_era else "document_date",
    }


def disentangle_chronology(raw_text: str = "", document_date_str: str = "") -> dict:
    """
    [FEAT-067 / FEAT-683] Disentangles event chronology from raw text and document date.
    Maintains backwards compatibility for explicit dates, years, and platform heuristics
    while eliminating arbitrary 2024 and 06-01 guessing defaults.
    """
    raw_text = raw_text or ""
    document_date_str = str(document_date_str or "")

    # Stage 1: Explicit Date (e.g. 8/29/2019 or 2019-08-29)
    m_us = re.search(r"\b(\d{1,2})[/-](\d{1,2})[/-](20\d{2})\b", raw_text)
    if m_us:
        month, day, year = int(m_us.group(1)), int(m_us.group(2)), int(m_us.group(3))
        if 2005 <= year <= 2026 and 1 <= month <= 12 and 1 <= day <= 31:
            q = f"{year}-Q{(month - 1) // 3 + 1}"
            return {
                "document_date": document_date_str,
                "event_era": f"{year:04d}-{month:02d}-{day:02d}",
                "event_year": year,
                "event_quarter": q,
                "temporal_confidence": 0.95,
                "temporal_provenance": "explicit_incident_date",
            }

    m_iso = re.search(r"\b(20\d{2})[-/](\d{1,2})[-/](\d{1,2})\b", raw_text)
    if m_iso:
        year, month, day = int(m_iso.group(1)), int(m_iso.group(2)), int(m_iso.group(3))
        if 2005 <= year <= 2026 and 1 <= month <= 12 and 1 <= day <= 31:
            q = f"{year}-Q{(month - 1) // 3 + 1}"
            return {
                "document_date": document_date_str,
                "event_era": f"{year:04d}-{month:02d}-{day:02d}",
                "event_year": year,
                "event_quarter": q,
                "temporal_confidence": 0.95,
                "temporal_provenance": "explicit_incident_date",
            }

    # Stage 2: Explicit Year Mention (e.g. "in 2014", "back in 2019", "late 2019")
    m_year = re.search(
        r"\b(?:in|during|back in|around|circa|late|early|mid|h1|h2)\s+(20\d{2})\b",
        raw_text,
        re.IGNORECASE,
    )
    if m_year:
        year = int(m_year.group(1))
        if 2005 <= year <= 2026:
            return {
                "document_date": document_date_str,
                "event_era": f"{year:04d}-01-01",
                "event_year": year,
                "event_quarter": f"{year}-Q1",
                "temporal_confidence": 0.85,
                "temporal_provenance": "explicit_incident_year",
            }

    # Stage 3: Platform Generation Anchor Map
    for pattern, (era_year, era_q) in PLATFORM_ERA_MAP.items():
        if re.search(pattern, raw_text, re.IGNORECASE):
            return {
                "document_date": document_date_str,
                "event_era": f"{era_year:04d}",
                "event_year": era_year,
                "event_quarter": era_q,
                "temporal_confidence": 0.70,
                "temporal_provenance": f"platform_heuristic_{pattern.strip(r'\\b')}",
            }

    # Stage 4: Retrospective Shift Detection (e.g. "10 years ago")
    m_rel = re.search(r"\b(\d{1,2})\s+years?\s+ago\b", raw_text, re.IGNORECASE)
    doc_year_m = re.search(r"(?<!\d)(20\d{2})(?!\d)", document_date_str)
    if m_rel and doc_year_m:
        offset = int(m_rel.group(1))
        doc_year = int(doc_year_m.group(1))
        calc_year = doc_year - offset
        if 2005 <= calc_year <= 2026:
            return {
                "document_date": document_date_str,
                "event_era": f"{calc_year:04d}-01-01",
                "event_year": calc_year,
                "event_quarter": f"{calc_year}-Q1",
                "temporal_confidence": 0.75,
                "temporal_provenance": "relative_offset",
            }

    # Stage 5: Fallback to Document Date (only if date is validly present, no 2024 hallucination)
    if doc_year_m:
        fallback_year = int(doc_year_m.group(1))
        q_str = f"{fallback_year}-Q1"
        if len(document_date_str) >= 7 and "-" in document_date_str:
            try:
                m = int(document_date_str[5:7])
                if 1 <= m <= 12:
                    q_str = f"{fallback_year}-Q{(m - 1) // 3 + 1}"
            except Exception:
                pass
        return {
            "document_date": document_date_str,
            "event_era": document_date_str,
            "event_year": fallback_year,
            "event_quarter": q_str,
            "temporal_confidence": 0.50,
            "temporal_provenance": "document_date_fallback",
        }

    # Stage 6: Forward to spatial/temporal anchor resolver
    return resolve_gem_anchors({"evidence": raw_text, "date": document_date_str})


_COMPASS_CACHE = None


def _get_compass_keywords() -> set:
    global _COMPASS_CACHE
    if _COMPASS_CACHE is not None:
        return _COMPASS_CACHE
    keywords = set()
    compass_file = os.path.join(DATA_DIR, "career_compass.json")
    if os.path.exists(compass_file):
        try:
            with open(compass_file, "r") as f:
                cdata = json.load(f)
                mesh = cdata.get("tier_2_keyword_mesh", {}).get("keywords", [])
                keywords.update([k.lower() for k in mesh if isinstance(k, str)])
                anchors = cdata.get("tier_1_anchor_map", {})
                for era, lines in anchors.items():
                    for line in lines:
                        for word in re.findall(r"\b[A-Za-z0-9_-]{3,}\b", line):
                            if word.isupper() or any(c.isdigit() for c in word):
                                keywords.add(word.lower())
        except Exception as e:
            logging.warning(f"Failed to load career_compass.json for keywords: {e}")
    _COMPASS_CACHE = keywords
    return keywords


_COMPASS_ANCHORS_CACHE = None


def _get_career_bedrock_anchor(gem: dict) -> str:
    """[Story 112.110] Correlate gem with Tier 1 Bedrock anchor from career_compass.json based on event year/era."""
    global _COMPASS_ANCHORS_CACHE
    if _COMPASS_ANCHORS_CACHE is None:
        compass_file = os.path.join(DATA_DIR, "career_compass.json")
        if os.path.exists(compass_file):
            try:
                with open(compass_file, "r") as f:
                    cdata = json.load(f)
                    _COMPASS_ANCHORS_CACHE = cdata.get("tier_1_anchor_map", {})
            except Exception:
                _COMPASS_ANCHORS_CACHE = {}
        else:
            _COMPASS_ANCHORS_CACHE = {}

    if not _COMPASS_ANCHORS_CACHE:
        return ""

    # Determine year
    year = gem.get("event_year")
    if not year:
        date_str = str(gem.get("date", "") or gem.get("event_era", ""))
        m = re.search(r"\b(19\d\d|20\d\d)\b", date_str)
        if m:
            try:
                year = int(m.group(1))
            except ValueError:
                year = None

    if not year:
        return ""

    target_era = None
    if 2005 <= year <= 2008:
        target_era = "era_2005_2008"
    elif 2009 <= year <= 2010:
        target_era = "era_2008_2010"
    elif 2011 <= year <= 2015:
        target_era = "era_2011_2015"
    elif year == 2016:
        target_era = "era_2016_2016"
    elif 2017 <= year <= 2019:
        target_era = "era_2016_2019"
    elif 2020 <= year <= 2024:
        target_era = "era_2019_2024"
    elif year >= 2025:
        target_era = "era_2024_2026"

    if not target_era or target_era not in _COMPASS_ANCHORS_CACHE:
        return ""

    anchors = _COMPASS_ANCHORS_CACHE[target_era]
    if not anchors:
        return ""

    # Match best anchor by keyword overlap (excluding common English stopwords)
    STOPWORDS = {"and", "the", "for", "with", "using", "from", "that", "this", "are", "was", "were", "into", "over"}
    text = (str(gem.get("summary", "")) + " " + str(gem.get("evidence", ""))).lower()
    best_anchor = anchors[0]
    best_score = 0
    for a in anchors:
        words = set(re.findall(r"\b\w{3,}\b", a.lower())) - STOPWORDS
        score = sum(1 for w in words if w in text)
        if score > best_score:
            best_score = score
            best_anchor = a

    return best_anchor


def classify_impact_level(gem: dict, graph_data: list = None) -> int:
    """[FEAT-454 / Story 106.6] Classify gem into discrete impact levels (1 to 4):

    1: Leaf (atomic operational exhaust, raw logs, shipping, routine)
    2: Subsystem Branch (localized component debug, workarounds)
    3: Cross-Platform Branch (cross-subsystem architecture, multi-team enablement)
    4: Strategic Trunk (direct tie to career_compass or resume_data)
    """
    if not isinstance(gem, dict):
        return 1

    summary = (gem.get("summary") or "").lower()
    evidence = gem.get("evidence") or ""
    tags = [str(t).lower() for t in gem.get("tags", [])]

    # 1. Platform Trunk Check (Impact 4)
    if gem.get("rank") == 5 or "[strategic_anchor]" in summary:
        return 4

    compass_kw = _get_compass_keywords()
    strong_hits = 0
    for kw in compass_kw:
        if kw in tags or re.search(r"\b" + re.escape(kw) + r"\b", summary):
            strong_hits += 1

    if strong_hits >= 2:
        return 4

    # 2. Graph Relations Centrality / Spanning check
    if graph_data:
        gem_id = gem.get("id") or gem.get("summary", "")[:50]
        edges = [
            r
            for r in graph_data
            if r.get("source") == gem_id or r.get("target") == gem_id
        ]
        if len(edges) >= 4:
            return 3
        elif len(edges) >= 2:
            return 2

    # 3. Technical Evidence Check (Impact 2 or 3)
    has_tech = _has_technical_evidence(evidence) or _has_technical_evidence(summary)
    if has_tech:
        if strong_hits >= 1 or len(gem.get("anchors", [])) >= 3 or gem.get("rank") == 4:
            return 3
        return 2

    # 4. Fallback: Leaf (Impact 1)
    return 1


def get_embedding_function():
    """Get an embedding function with ChromaDB HttpClient fallback.

    Attempts to connect to a ChromaDB server at 127.0.0.1:8000 and use its
    SentenceTransformer embedding function.  Falls back to local
    SentenceTransformer initialization if the server is unreachable.

    Returns:
        An object with an ``encode(texts)`` method that returns a NumPy array
        of embeddings, or ``None`` if both paths fail.
    """
    # Attempt 1: ChromaDB HttpClient -> SentenceTransformerEmbeddingFunction
    try:
        import chromadb
        from chromadb.utils import embedding_functions

        logging.info(
            "Attempting HttpClient connection for embeddings at " "127.0.0.1:8001..."
        )
        client = chromadb.HttpClient(host="127.0.0.1", port=8001)
        heartbeat = client.heartbeat()

        logging.info(
            f"HttpClient heartbeat successful (tick: {heartbeat}). "
            "Offloading embeddings to ChromaDB server."
        )

        ef = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )
        logging.info(
            "Final embedding method: ChromaDB "
            "SentenceTransformerEmbeddingFunction (server-side)."
        )

        # SentenceTransformerEmbeddingFunction is callable but does not expose
        # an ``.encode()`` method; wrap it so the downstream code can call
        # ``.encode(texts)`` unchanged.
        class _ChromaDBEmbedder:
            def encode(self, texts):
                import numpy as np

                return np.array(ef(texts))

        return _ChromaDBEmbedder()

    except ImportError:
        logging.warning(
            "chromadb package not installed. "
            "Falling back to local SentenceTransformer."
        )
    except Exception as e:
        logging.warning(
            f"HttpClient connection failed: {e}. "
            "Falling back to local SentenceTransformer."
        )

    # Attempt 2: Local SentenceTransformer
    try:
        from sentence_transformers import SentenceTransformer

        model = SentenceTransformer("all-MiniLM-L6-v2")
        logging.info(
            "Final embedding method: local SentenceTransformer " "(all-MiniLM-L6-v2)."
        )
        return model
    except Exception as e:
        logging.error(f"Failed to load SentenceTransformer: {e}")
        return None


def deduplicate_gems():
    import glob

    logging.info("Running Semantic De-duplication check [Goal 6]...")

    model = get_embedding_function()
    if model is None:
        return

    json_files = glob.glob(os.path.join(DATA_DIR, "*.json"))
    ignore = [
        "themes.json",
        "status.json",
        "queue.json",
        "state.json",
        "search_index.json",
        "pager_activity.json",
        "file_manifest.json",
        "overrides.json",
    ]

    events_by_date = {}
    for jf in json_files:
        if os.path.basename(jf) in ignore:
            continue
        try:
            with open(jf, "r") as f:
                data = json.load(f)
                if not isinstance(data, list):
                    continue
                for i, event in enumerate(data):
                    date = event.get("date")
                    if not date:
                        continue
                    if date not in events_by_date:
                        events_by_date[date] = []
                    events_by_date[date].append(
                        {"file_path": jf, "index": i, "event": event}
                    )
        except:
            pass

    modified_files = set()
    file_contents = {}

    def get_content(path):
        if path not in file_contents:
            with open(path, "r") as f:
                file_contents[path] = json.load(f)
        return file_contents[path]

    for date, items in events_by_date.items():
        if len(items) < 2:
            continue

        summaries = [it["event"].get("summary", "") for it in items]
        embeddings = model.encode(summaries)

        merged_indices = set()
        for i in range(len(items)):
            if i in merged_indices:
                continue
            for j in range(i + 1, len(items)):
                if j in merged_indices:
                    continue

                sim = cosine_similarity(embeddings[i], embeddings[j])
                if sim > 0.85:
                    logging.info(
                        f"   [MERGE] Found duplicates on {date} (similarity: {sim:.2f})"
                    )
                    logging.info(f"     1: {summaries[i][:50]}...")
                    logging.info(f"     2: {summaries[j][:50]}...")

                    event_i = items[i]["event"]
                    event_j = items[j]["event"]

                    if len(event_j.get("summary", "")) > len(
                        event_i.get("summary", "")
                    ):
                        event_i["summary"] = event_j["summary"]

                    ev_i = event_i.get("evidence", "")
                    ev_j = event_j.get("evidence", "")
                    if ev_j and ev_j not in ev_i:
                        event_i["evidence"] = f"{ev_i}\n\nEvidence 2: {ev_j}".strip()

                    tags_i = set(event_i.get("tags", []))
                    tags_j = set(event_j.get("tags", []))
                    event_i["tags"] = list(tags_i.union(tags_j))

                    # STORY 105.13: Conditional rank promotion based on technical evidence
                    rank_i = event_i.get("rank", 2)
                    rank_j = event_j.get("rank", 2)
                    base_rank = max(rank_i, rank_j)
                    if _has_technical_evidence(event_i.get("evidence", "")):
                        event_i["rank"] = max(4, base_rank)
                    else:
                        event_i["rank"] = base_rank

                    merged_indices.add(j)

                    content_i = get_content(items[i]["file_path"])
                    content_j = get_content(items[j]["file_path"])

                    content_i[items[i]["index"]] = event_i
                    modified_files.add(items[i]["file_path"])
                    content_j[items[j]["index"]] = None
                    modified_files.add(items[j]["file_path"])

    for path in modified_files:
        content = file_contents[path]
        cleaned_content = [item for item in content if item is not None]
        try:
            with open(path, "w") as f:
                json.dump(cleaned_content, f, indent=2)
            logging.info(f"💾 Saved merged changes to {os.path.basename(path)}")
        except Exception as e:
            logging.error(f"Failed to save {path}: {e}")


QUEUE_FILE = os.path.join(DATA_DIR, "refinement_rotation_queue.json")
GRAPH_FILE = os.path.join(DATA_DIR, "graph_relations.json")
LOOP_LEDGER_FILE = os.path.join(DATA_DIR, "loop_ledger.jsonl")


class RotationalRefinementEngine:
    """[FEAT-067 / Story 106.5 / LOOP-004] Multi-Pass Epistemic Refinement Engine & Active Rotation Queue."""

    MAX_ROTATION_PASSES = 6

    def __init__(self, epoch: int = 106):
        self.queue_data = self._load_queue()
        self.epoch = self.queue_data.get("epoch", epoch)
        self.graph_data = self._load_graph()
        # [Story 116.20 / LOOP-004] Tracks consecutive epochs with zero
        # graduations and zero total delta, to emit an honest 'STALLED' status.
        self._consecutive_zero_epochs = 0

    def _load_queue(self) -> dict:
        if os.path.exists(QUEUE_FILE):
            try:
                with open(QUEUE_FILE, "r") as f:
                    data = json.load(f)
                    # Filter out dead pointers and saturated items
                    data["queue"] = [
                        it for it in data.get("queue", [])
                        if os.path.exists(os.path.join(DATA_DIR, it.get("file_path", "")))
                        and it.get("refinement_level", 0) < 3
                    ]
                    return data
            except Exception as e:
                logging.warning(f"Could not load {QUEUE_FILE}: {e}")
        return {
            "version": "1.0.0",
            "last_updated": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "epoch": self.epoch,
            "queue": [],
        }

    def _save_queue(self):
        self.queue_data["last_updated"] = time.strftime("%Y-%m-%dT%H:%M:%SZ")
        self.queue_data["epoch"] = self.epoch
        # Retain only un-saturated gems (refinement_level < 3) in the active queue
        self.queue_data["queue"] = [
            it
            for it in self.queue_data.get("queue", [])
            if it.get("refinement_level", 0) < 3
        ]
        with open(QUEUE_FILE, "w") as f:
            json.dump(self.queue_data, f, indent=2)

    def _load_graph(self) -> list:
        if os.path.exists(GRAPH_FILE):
            try:
                with open(GRAPH_FILE, "r") as f:
                    data = json.load(f)
                    if isinstance(data, list):
                        return data
            except Exception as e:
                logging.warning(f"Could not load {GRAPH_FILE}: {e}")
        return []

    def _save_graph(self):
        with open(GRAPH_FILE, "w") as f:
            json.dump(self.graph_data, f, indent=2)

    def populate_queue_from_archive(self, max_items: int = 50, persist_updates: bool = True):
        """Scan monthly JSON tables, stamp unassigned levels on disk, and enqueue candidate gems."""
        existing_ids = {it["gem_id"] for it in self.queue_data.get("queue", [])}
        import glob

        json_files = sorted(glob.glob(os.path.join(DATA_DIR, "20*.json")), reverse=True)
        ignore = [
            "status.json",
            "queue.json",
            "state.json",
            "search_index.json",
            "pager_activity.json",
            "refinement_rotation_queue.json",
            "file_manifest.json",
        ]

        candidate_entries = []
        total_stamped = 0

        for jf in json_files:
            fname = os.path.basename(jf)
            if fname in ignore:
                continue
            try:
                with open(jf, "r") as f:
                    items = json.load(f)
                if not isinstance(items, list):
                    continue

                file_modified = False
                for idx, gem in enumerate(items):
                    if not isinstance(gem, dict):
                        continue
                    # Ensure spatial and temporal anchors stamped [FEAT-683 / Story 109.10]
                    if "event_era" not in gem or not gem.get("event_era") or "spatial_anchor" not in gem:
                        anchors_meta = resolve_gem_anchors(gem, fname)
                        gem.update(anchors_meta)
                        file_modified = True
                    if "impact_level" not in gem or gem.get("impact_level") in ("unassigned", None):
                        gem["impact_level"] = classify_impact_level(
                            gem, self.graph_data
                        )
                        file_modified = True
                        total_stamped += 1
                    if "refinement_level" not in gem or gem.get("refinement_level") is None:
                        gem["refinement_level"] = (
                            3
                            if gem.get("rank", 0) >= 4 and gem.get("trigger_context")
                            else (1 if gem.get("rank", 0) >= 3 else 0)
                        )
                        file_modified = True

                    gem_id = gem.get("id") or f"{fname}::{idx}"
                    if gem["refinement_level"] < 3 and gem_id not in existing_ids:
                        anchors = gem.get("anchors") or gem.get("tags", [])
                        entry = {
                            "gem_id": gem_id,
                            "file_path": fname,
                            "index": idx,
                            "refinement_level": gem["refinement_level"],
                            "impact_level": gem["impact_level"],
                            "passes": gem.get("passes", 0),
                            "consecutive_zero_deltas": gem.get(
                                "consecutive_zero_deltas", 0
                            ),
                            "last_touch_epoch": self.epoch - 1,
                            "priority": 1.0,
                            "anchors": (
                                anchors[:4]
                                if isinstance(anchors, list)
                                else [str(anchors)]
                            ),
                        }
                        entry["priority"] = self.compute_priority(entry)
                        candidate_entries.append(entry)

                if file_modified and persist_updates:
                    try:
                        with open(jf, "w") as f:
                            json.dump(items, f, indent=2)
                        logging.info(f"Persisted epistemic stamps to {fname}")
                    except Exception as fe:
                        logging.warning(f"Could not write epistemic stamps to {fname}: {fe}")

            except Exception as e:
                logging.debug(f"Error scanning {fname}: {e}")

        # Prioritize candidates by calculated priority (higher impact, higher refinement deficit)
        candidate_entries.sort(key=lambda x: x["priority"], reverse=True)
        to_enqueue = candidate_entries[:max_items]

        for entry in to_enqueue:
            self.queue_data["queue"].append(entry)
            existing_ids.add(entry["gem_id"])

        enqueued = len(to_enqueue)
        if enqueued > 0 or total_stamped > 0:
            logging.info(
                f"Enqueued {enqueued} unrefined candidate gems into active rotation (stamped {total_stamped} gems on disk)."
            )
            self._save_queue()

    def compute_priority(self, item: dict) -> float:
        """W_i = Impact * (3 - RefinementLevel) * log2(2 + Age) * Damping."""
        import math

        impact = item.get("impact_level", 1)
        ref_deficit = max(0, 3 - item.get("refinement_level", 0))
        age = self.epoch - item.get("last_touch_epoch", self.epoch - 1)
        damping = 0.5 if age <= 0 else 1.0
        return round(
            impact * ref_deficit * math.log2(2 + max(0, age)) * damping, 3
        )

    def pick_batch(self, batch_size: int = 5) -> list:
        for item in self.queue_data.get("queue", []):
            item["priority"] = self.compute_priority(item)
        self.queue_data["queue"].sort(key=lambda x: x["priority"], reverse=True)
        return self.queue_data["queue"][:batch_size]

    def advance_gem_pass(self, item: dict, engine=None) -> dict:
        target_path = os.path.join(DATA_DIR, item["file_path"])
        if not os.path.exists(target_path):
            logging.warning(f"Purging orphan queue item: target file {target_path} does not exist.")
            item["refinement_level"] = 3
            item["status"] = "ORPHAN_PURGED"
            return {"gem_id": item["gem_id"], "delta": 0, "is_saturated": True}

        with open(target_path, "r") as f:
            file_data = json.load(f)

        idx = item["index"]
        if idx >= len(file_data) or not isinstance(file_data[idx], dict):
            logging.warning(f"Purging orphan queue item: index {idx} out of range in {target_path}.")
            item["refinement_level"] = 3
            item["status"] = "ORPHAN_PURGED"
            return {"gem_id": item["gem_id"], "delta": 0, "is_saturated": True}

        gem = file_data[idx]
        anchors = gem.get("anchors") or item.get("anchors") or []
        if isinstance(anchors, str):
            anchors = [anchors]

        new_edges = 0
        gem_node_label = (
            f"{gem.get('date', 'UNKNOWN')}: {gem.get('summary', '')[:60]}"
        )

        # Link discovered anchors in graph relations
        for anchor in anchors:
            if not anchor or len(str(anchor)) < 3:
                continue
            anchor_str = str(anchor).lower()
            already_linked = any(
                (
                    anchor_str in r.get("source", "").lower()
                    and gem_node_label.lower() in r.get("target", "").lower()
                )
                or (
                    gem_node_label.lower() in r.get("source", "").lower()
                    and anchor_str in r.get("target", "").lower()
                )
                for r in self.graph_data
            )
            if not already_linked:
                self.graph_data.append(
                    {
                        "source": gem_node_label,
                        "target": str(anchor),
                        "type": "anchored_to",
                        "epoch": self.epoch,
                    }
                )
                new_edges += 1

        # Check field completeness & generate minimal trigger context if missing
        updated_fields = 0

        # [Story 109.11] Detect FOCAL_DRAFT candidates & prompt labeling
        combined_text = (gem.get("summary", "") + " " + gem.get("evidence", "")).lower()
        is_focal_candidate = any(
            k in combined_text for k in ("performance review", "focal", "annual review", "self-assessment", "accomplishments", "delivered the", "career deliverable")
        )
        if is_focal_candidate and gem.get("chunk_type") != "FOCAL_DRAFT":
            gem["chunk_type"] = "FOCAL_DRAFT"
            updated_fields += 1

        # [Story 109.7] Inject context_envelope if present in item or gem
        envelope = gem.get("context_envelope") or item.get("context_envelope")
        if envelope and isinstance(envelope, dict):
            before_text = "\n".join(envelope.get("before", []))
            after_text = "\n".join(envelope.get("after", []))
            gem["envelope_context"] = f"\n[ENVELOPE_BEFORE]\n{before_text}\n[/ENVELOPE_BEFORE]\n[ENVELOPE_AFTER]\n{after_text}\n[/ENVELOPE_AFTER]"

        # [Story 112.110] Stamp Tier 1 Bedrock anchor if missing
        if not gem.get("career_bedrock_anchor"):
            bedrock_anchor = _get_career_bedrock_anchor(gem)
            if bedrock_anchor:
                gem["career_bedrock_anchor"] = bedrock_anchor
                updated_fields += 1

        if not gem.get("trigger_context"):
            if engine:
                try:
                    focal_instruction = " If the text represents a retrospective career summary, self-assessment, or focal draft, label its type as FOCAL_DRAFT and identify the corresponding Tier 2 milestone."
                    bedrock_hint = f" Career Bedrock Anchor: '{gem.get('career_bedrock_anchor')}'." if gem.get('career_bedrock_anchor') else ""
                    prompt = (
                        f"Given event summary: '{gem.get('summary')}' and evidence: '{gem.get('evidence', '')[:200]}'.{bedrock_hint} "
                        f"provide a concise 1-sentence engineering trigger context: what debug condition or inquiry activates this knowledge?{focal_instruction} Output plain text only."
                    )
                    resp = engine.generate(prompt)
                    if resp and len(resp.strip()) > 10:
                        gem["trigger_context"] = resp.strip()
                        updated_fields += 1
                except Exception:
                    pass
            if not gem.get("trigger_context"):
                bedrock_suffix = f" ({gem.get('career_bedrock_anchor')})" if gem.get('career_bedrock_anchor') else ""
                gem["trigger_context"] = (
                    f"Triggered during platform validation of {', '.join(anchors[:3]) if anchors else 'subsystem'}{bedrock_suffix}."
                )
                updated_fields += 1

        # Stamp spatial and temporal anchors if missing [FEAT-683 / Story 109.10]
        if "event_era" not in gem or not gem.get("event_era") or "spatial_anchor" not in gem:
            anchors_meta = resolve_gem_anchors(gem, item.get("file_path", ""))
            gem.update(anchors_meta)
            updated_fields += 1

        # Stamp impact_level if missing or unassigned
        if "impact_level" not in gem or gem.get("impact_level") in ("unassigned", None):
            gem["impact_level"] = item.get("impact_level") or classify_impact_level(gem, self.graph_data)
            updated_fields += 1

        delta = new_edges + updated_fields
        item["passes"] = item.get("passes", 0) + 1
        item["last_touch_epoch"] = self.epoch
        gem["passes"] = item["passes"]

        zero_streak_before = item.get("consecutive_zero_deltas", 0)
        if delta > 0:
            item["consecutive_zero_deltas"] = 0
            item["refinement_level"] = min(2, item.get("refinement_level", 0) + 1)
        else:
            item["consecutive_zero_deltas"] = zero_streak_before + 1

        # Effective streak preserves a pre-existing zero-delta streak so a gem
        # already at the threshold graduates now instead of being reset by
        # incidental field-stamping delta on this pass [Story 116.20].
        effective_zero_deltas = max(
            zero_streak_before, item["consecutive_zero_deltas"]
        )

        gem["consecutive_zero_deltas"] = item["consecutive_zero_deltas"]
        gem["refinement_level"] = item["refinement_level"]

        # [Story 116.20 / LOOP-004] Multi-condition graduation logic
        saturation_reason = None
        if item["refinement_level"] >= 2 and effective_zero_deltas >= 2:
            saturation_reason = "mastery_convergence"
        elif effective_zero_deltas >= 3 and item["refinement_level"] < 2:
            saturation_reason = "diminishing_returns_l0"
        elif item["passes"] >= self.MAX_ROTATION_PASSES:
            saturation_reason = "rotation_pass_cap"

        is_saturated = saturation_reason is not None

        if is_saturated:
            item["refinement_level"] = 3
            item["status"] = "SATURATED"
            item["saturation_reason"] = saturation_reason
            item["is_saturated"] = True
            gem["refinement_level"] = 3
            gem["status"] = "SATURATED"
            gem["saturation_reason"] = saturation_reason
            gem["is_saturated"] = True
            # Vacate graduated item from active rotation queue immediately
            self.queue_data["queue"] = [
                q for q in self.queue_data.get("queue", [])
                if q.get("gem_id") != item.get("gem_id")
            ]

            # [LOOP-003 / SPR-117.8] Promote mastery_convergence (>=3 edges) gems into RDNA flywheel
            if saturation_reason == "mastery_convergence":
                try:
                    _hl_src = os.path.abspath(
                        os.path.join(os.path.dirname(__file__), "../../HomeLabAI/src")
                    )
                    if _hl_src not in sys.path:
                        sys.path.insert(0, _hl_src)
                    from logic.rdna_flywheel import promote_graduated_gem_to_rdna

                    fw_res = promote_graduated_gem_to_rdna(
                        gem=gem,
                        saturation_reason=saturation_reason,
                        graph_data=self.graph_data,
                    )
                    logging.info(
                        f"[LOOP-003] Gem {gem.get('id') or item.get('gem_id')} RDNA hook -> {fw_res.get('action')}"
                    )
                except Exception as _fw_err:
                    logging.debug(f"[LOOP-003] Gem RDNA promotion skipped: {_fw_err}")

        file_data[idx] = gem
        try:
            with open(target_path, "w") as f:
                json.dump(file_data, f, indent=2)
        except Exception as e:
            logging.warning(f"Failed to write updated gem back to {target_path}: {e}")

        return {
            "gem_id": item["gem_id"],
            "delta": delta,
            "is_saturated": is_saturated,
        }

    def run_rotation_epoch(self, batch_size: int = 5, engine=None) -> dict:
        if len(self.queue_data.get("queue", [])) < 15:
            self.populate_queue_from_archive()

        batch = self.pick_batch(batch_size=batch_size)
        if not batch:
            logging.info("Rotation queue is currently empty or quiescently saturated.")
            return {
                "epoch": self.epoch,
                "processed": 0,
                "new_edges": 0,
                "graduations": 0,
                "status": "QUIESCENT",
            }

        total_delta = 0
        graduations = 0
        results = []
        for item in batch:
            res = self.advance_gem_pass(item, engine=engine)
            results.append(res)
            total_delta += res["delta"]
            if res["is_saturated"]:
                graduations += 1

        self._save_graph()
        self._save_queue()

        # [Story 116.20 / LOOP-004] Track consecutive zero-progress epochs
        if graduations == 0 and total_delta == 0:
            self._consecutive_zero_epochs += 1
        else:
            self._consecutive_zero_epochs = 0

        if self._consecutive_zero_epochs >= 2:
            epoch_status = "STALLED"
        elif total_delta > 0:
            epoch_status = "CONVERGING"
        elif graduations > 0:
            epoch_status = "ACTIVE"
        else:
            epoch_status = "QUIESCENT"

        # Telemetry into loop_ledger.jsonl
        telemetry = {
            "loop_id": "LOOP-004",
            "epoch": self.epoch,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "batch_size": len(batch),
            "processed_gems": len(results),
            "total_delta": total_delta,
            "graduations": graduations,
            "active_queue_remaining": len(self.queue_data.get("queue", [])),
            "status": epoch_status,
        }
        try:
            with open(LOOP_LEDGER_FILE, "a") as lf:
                lf.write(json.dumps(telemetry) + "\n")
        except Exception as e:
            logging.warning(f"Could not append to loop_ledger.jsonl: {e}")

        logging.info(
            f"Completed Epoch {self.epoch}: processed {len(results)} gems, delta={total_delta}, graduations={graduations}"
        )
        return telemetry


def main():
    logging.basicConfig(level=logging.INFO, format="[REFINE] %(message)s")
    import argparse

    parser = argparse.ArgumentParser(
        description="[LOOP-004] Epistemic Gem Refinement Rotation Loop"
    )
    parser.add_argument(
        "--epochs",
        type=int,
        default=5,
        help="Number of refinement rotation epochs to run (default: 5)",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=5,
        help="Batch size per epoch (default: 5)",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=1.0,
        help="Polite delay between epochs in seconds (default: 1.0)",
    )
    parser.add_argument(
        "--stamp-all",
        action="store_true",
        help="Pre-emptively scan and stamp all archive tables on disk",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Override daytime suppression and force execution outside nightly window",
    )
    args = parser.parse_args()

    # [FEAT-416 / Story 110.3] Strict Nightly Window Isolation (02:00 - 05:00 AM)
    import datetime
    now = datetime.datetime.now()
    if not args.force and not (2 <= now.hour < 5):
        logging.info(
            f"[FEAT-416] Daytime suppression active ({now.strftime('%H:%M:%S')}). "
            "Deep gem refinement is strictly quarantined to nightly window (02:00-05:00 AM). "
            "Use --force to override."
        )
        return {
            "status": "QUIESCENT",
            "reason": "DAYTIME_SUPPRESSED",
            "nightly_window": "02:00-05:00",
            "epochs_run": 0,
            "processed_gems": 0,
        }

    logging.info(
        f"--- [LOOP-004] Epistemic Gem Refinement Rotation Loop (epochs={args.epochs}, batch_size={args.batch_size}) ---"
    )

    # 1. Run Semantic Deduplication (Goal 6)
    try:
        deduplicate_gems()
    except Exception as e:
        logging.error(f"Deduplication check failed: {e}")

    # 2. Rotational Multi-Pass Connection Loop
    engine_client = None
    try:
        engine_client = get_engine_v2(mode="HYBRID")
    except Exception as e:
        logging.warning(
            f"Optional AI Engine not available ({e}); using topological link engine."
        )

    rot_engine = RotationalRefinementEngine(epoch=106)
    if args.stamp_all:
        rot_engine.populate_queue_from_archive(max_items=1000, persist_updates=True)

    total_processed = 0
    total_graduations = 0
    total_delta = 0
    epochs_run = 0

    for ep in range(args.epochs):
        telemetry = rot_engine.run_rotation_epoch(
            batch_size=args.batch_size, engine=engine_client
        )
        epochs_run += 1
        total_processed += telemetry.get("processed_gems", 0)
        total_graduations += telemetry.get("graduations", 0)
        total_delta += telemetry.get("total_delta", 0)

        # Increment epoch for monotonic progression
        rot_engine.epoch += 1

        if ep < args.epochs - 1 and args.delay > 0:
            time.sleep(args.delay)

    summary = {
        "status": "PASS" if total_processed > 0 or not rot_engine.queue_data.get("queue") else "QUIESCENT",
        "epochs_run": epochs_run,
        "processed_gems": total_processed,
        "total_delta": total_delta,
        "graduations": total_graduations,
        "active_queue_remaining": len(rot_engine.queue_data.get("queue", [])),
    }

    update_status(
        "REFINE",
        f"{epochs_run} Epochs: {total_processed} gems, {total_graduations} saturated",
        total_processed,
    )

    # Structured telemetry JSON printed on stdout for pipeline consumption
    print(json.dumps(summary))
    return summary


if __name__ == "__main__":
    main()

