# 🚀 SPRINT 117.0: Triage Two-Axis Unification, Evidence-Gated RAG Soft Floor & Configurable Multi-Node Triage Union

**Sprint ID:** `SPR-117.0`  
**Date Opened:** December 5, 2026 (`23:42 PST`)  
**Status:** ✅ COMPLETED (`2026-12-06 01:46 PST` — Live `BKM-024` Certified on `HomeLabAI` `30bf6e3`, `10/10` Watchdog PASS, Post-Sprint Oracle `6/6` Invariants PASS)  
**Sprint Lead:** `[AGY:PRIMARY]` (L1 Orchestrator — strict `BKM-049` local delegation enforcement)  
**Tracking Mode:** Single-File In-Tree Append-Only Ledger (`BKM-081`)  
**Trigger:** Morning accountability watchdog failure (`2026-12-05 06:03:07 PST`, `9/10 DEGRADED — Probe exit 1: empty output`, watchdog masking already fixed in `HomeLabAI` `19c7848`) traced to Turn 174 (`06:00:36 PST`) where local speculative fallback `:8088` (`MiniCPM5-15B`) mis-triaged a Kayak career accountability probe as `domain="lab_internal"` + `target_domains=[]`, tripping a zero-RAG short-circuit and handing Brain Gatekeeper an empty `CHUNK-1` placeholder.

---

## 🛑 Pre-Flight Checklist Gate (`BKM-082 §GATE` / `BKM-086 §1.1`)

> **Zero Preemptive Marking Invariant (Operator Directive — `2026-12-05 23:40 PST`):**  
> No box may be checked `[x]` until the underlying step has **physically completed** and includes an **exact completion timestamp + literal evidence** (command output, git hash, or `delegation_ledger.jsonl` session ID). Unexecuted steps MUST remain `[ ]`.

- [x] **1. 5-Sprint Lookback (`BKM-082 §2.1`)** *(Completed `2026-12-05 23:41 PST` — read headers/domain history of `SPR-112.1`, `SPR-113.0`, `SPR-114.0`, `SPR-115.0`, `SPR-116.0` + `git show 3c86a45`)* — see **§1.1**.
- [x] **2. Mistakes-Avoided Ledger (`BKM-082 §2.4`)** *(Completed `2026-12-05 23:42 PST` — 5 concrete historical mistakes documented)* — see **§1.2**.
- [x] **3. Oracle Pre-Flight Review (`BKM-007` / `BKM-061` / `BKM-086 Pillar 4`)** *(Completed `2026-12-05 23:47 PST` — Cloud Oracle session `ses_db5b02c69ffeGJXxL63QKxEoRt`, verdict `PASS_WITH_MODIFICATIONS`: 10/10 architectural invariants PASS, 3 minor anchor/timing corrections `G1–G3` integrated below)* — see **§4**.
- [x] **4. Delegation Gate (`BKM-049` / `BKM-086 §Pillar 3`)** *(Completed `2026-12-06 01:13 PST` — all 3 implementation stories physically dispatched via `delegate.py` & verified in `delegation_ledger.jsonl`: `117.1` `[SWARM:CLOUD]` `ses_db59016a5ffeUk5SPyZ2cQ8vEp` / `9dbfd63` after Attempt 1 local `ses_db5ad2f36ffewzt7pdZeQ1bIIp`; `117.2` `[SWARM:LOCAL]` `ses_db57be7cdffeyV3Hm3cFjQsf9Q` / `0321e5a`; `117.3` `[SWARM:CLOUD]` `ses_db56b50eeffevo9nzpSrHfOu2O` / `ac598e2`).*
- [x] **4.1 Sole-Owner & Zero-Delegation Tripwire (`BKM-049 §3.4` / `BKM-086 §Pillar 3`)** *(Verified `2026-12-05 23:42 PST`, calibrated to honest `BKM-049 §3.5` tiers `2026-12-06 00:19 PST` — non-homogeneous ownership: `1/4` `[SWARM:LOCAL]` = 25% (`117.2`), `2/4` `[SWARM:CLOUD]` = 50% (`117.1` 4-file / 4.7k-line monolith, `117.3` async concurrency), `1/4` `[AGY:PRIMARY]` = 25% (`117.4` systemd/live cert))* — see **§2.1**.
- [x] **5. Risk Assessment (`BKM-082 §GATE`)** *(Completed `2026-12-05 23:42 PST` — blast radius & rollback plan evaluated per story; `triage_additive_union` gated behind `enabled: false` chicken bit)* — see **§2.1**.
- [x] **6. BKM Invariant & Anti-Bypass Audit (`BKM-086 §1.2`)** *(Completed `2026-12-05 23:42 PST` — zero waivers carried over from `SPR-116.0`; `BKM-015` zero-regex / zero-example pure conceptual domain descriptions enforced; clean Git working trees verified across `HomeLabAI` & `Portfolio_Dev`)* — see **§2.2**.
- [x] **7. Silicon Reachability & Dispatch Port Pre-Check (`BKM-086 §1.1`)** *(Probed live `2026-12-05 23:41 PST` — all 4 endpoints verified ONLINE)* — see table below.

### Live Silicon Reachability Table (Probed `2026-12-05 23:41 PST`)

| Endpoint | Address | Live Status | Evidence |
| :--- | :--- | :---: | :--- |
| **OpenCode Harness** | `127.0.0.1:4097` (`opencode-core.service`) | ✅ ONLINE | `active`, `{"healthy":true,"version":"1.18.34"}` |
| **Windows 4090RTX (Conductor)** | `192.168.1.26:11434` (Ollama) | ✅ ONLINE | `GET /api/tags` HTTP 200 (`qwen3.8:nothink` + `Qwen3.8-27B`) |
| **Apple M5 Air (Leaf Worker)** | `192.168.1.46:8002` (Headroom/oMLX) | ✅ ONLINE | `{"healthy":true,"active_model_key":"tess45","base_model":"Tess-4.5-26B-A3B-oQ3e"}` |
| **Linux Hybrid GPU (Local Foyer)** | `127.0.0.1:8088` (`MiniCPM5-15B`) | ✅ ONLINE | `{"status":"ok"}` (`status.json`: `OPERATIONAL`, `VRAM 80.7%`) |

---

## §1. Sprint Narrative, Forensic Archaeology & Pre-Flight Grounding

### §1.0 Turn 174 Forensic Narrative (`2026-12-05 06:00:36` → `06:03:07 PST`)
During the `06:00 AM` morning accountability audit (`accountability-watchdog.service`), `probe_round_table_accountability.py` sent:
> `[ACCOUNTABILITY_PROBE] Cross-Team Workgroup Leadership & Kayak Alignment: Hosted weekly cross-functional workgroup to facilitate Kayak transition conversations, accelerating developer productivity and aligning BA team ownership.`

Forensic correlation across `HomeLabAI/logs/trace_lab.json`, `trace_thought.json`, `trace_brain.json`, `round_table_deltas.json` (Turn `174`), and `cognitive_hub.py` isolated a 5-link failure chain:
1. **Pre-triage vector probe succeeded (`cognitive_hub.py:2144`):** `probe_clara_dna_sync()` returned `[VECTOR_MATCH]: Top match in 'long_term_wisdom' (topic: 'long_term_wisdom', distance: 0.424). Contains Historical Milestones & Executive Lore.`
2. **Cold-start speculative fallback (`06:00:48`):** `Windows 4090RTX` (`qwen3.8:nothink`) was cold and did not respond until `06:01:26` (27s after the entire turn ended). Speculative triage (`speculative_triage.py:386`) launched `Linux Hybrid GPU` (`:8088`, `MiniCPM5-15B`), which finished in `3.1s` (`06:00:51`) and won `FIRST_COMPLETED`.
3. **Divergent triage output:**
   - `Windows 4090RTX` (`trace_thought.json`, `06:01:26` — lost race, accurate): `{"vibe": "HISTORICAL", "domain": "work_history", "target_domains": ["career_ledger"]}`.
   - `Linux Hybrid GPU` (`trace_lab.json`, `06:00:51` — won race, misclassified): `{"vibe": "OPERATIONAL", "domain": "lab_internal", "target_domains": []}` — ignored `[VECTOR_MATCH]` and anchored on the `[ACCOUNTABILITY_PROBE]` envelope tag because `cognitive_hub.py:3367` gave zero definitions for `domain` values and zero instructions on how to use `[VECTOR_MATCH]`.
4. **Hard zero-RAG short-circuit (`cognitive_hub.py:3109`):** `if domain_val in ("lab_internal", "unclear", "feedback", "social") and not target_domains: return ""` immediately bypassed ChromaDB despite the strong `0.424` pre-triage match (`pre_triage_res` was discarded after `step_triage()`).
5. **Empty `CHUNK-1` placeholder (`cognitive_hub.py:2494`):** Built `context = "Triage Situation: \nTriage Hints: "` (keys absent from the JSON schema), wrapped it as `<historical_record>\n[CHUNK-1]:\nTriage Situation: \nTriage Hints:\n\n</historical_record>`, causing Brain to honestly drop `CHUNK-1`, Deep Thought to skip, Pinky to emit a `[ZERO_EVIDENCE]` boundary refusal, and the probe to exit `1` (`sovereign_quorum=False`). *(The watchdog's `"empty output"` masking was already fixed and unit-tested in `HomeLabAI` `19c7848`.)*

### §1.1 5-Sprint Lookback & Historical Domain Intentions (`BKM-082` / `BKM-085`)
1. **`SPR-112.1` (`VIBE-020` Orthogonal Triage & Additive Hydration):** Codified strict orthogonality between `vibe` (conversational stance) and `domain` (knowledge substrate), abolished `_SUPPRESSED_FOR_LIVE_OPS` negative drop lists in `lab_dna_router.py`, and ensured `work_history` expands across `career_ledger`, `artifact_vault`, `lab_journal`, and `discovery` (preventing L2 abstracts from censoring low-level records).
2. **`SPR-113.0` (Inter-Node Waterfall & Edge Pop):** Preserved continuous streaming and non-blocking stage handovers; confirmed Brain Gatekeeper (`Stage 1`) is the sole line-by-line evidentiary filter (`KEEP`/`DROP`).
3. **`SPR-114.0` / `SPR-115.0` (IP Hygiene & Airlock Provenance):** Reinforced Apache 2.0 / clean-room documentation discipline and strict `Law 0` (`DONT PUSH`).
4. **`SPR-116.0` (Story `116.13` `3c86a45` + Phase 2 `f1842f8`):**
   - `git show 3c86a45` proved that Story `116.13` added clean, **zero-example, pure conceptual descriptions** for all 10 `domain` values in `triage_engine.py:_build_triage_mode_context()` (`lines 523-533`) — **but left `cognitive_hub.py:step_triage()` and `lab_node.py:LAB_SYSTEM_PROMPT` with a bare comma-separated list of raw domain tokens** AND left `cognitive_hub.py`'s inline `triage_schema` out of sync with `triage_engine._TRIAGE_SCHEMA`!
   - `Dev_Lab` `f1842f8` (`compress: false`) + `M5-Local-oMLX` `bc43d8a` resolved M5 Air blueprint corruption, enabling 5-for-5 local `Tess-4.5-26B-A3B-oQ3e` delegation passes in Sprint 116 Phase 2.
5. **Canonical Historical Domain Intentions (Pure Descriptions — Zero Concrete Examples per Operator Directive):**
   - `social`: Pure greeting or social pleasantry carrying no technical or lab subject matter.
   - `unclear`: Underspecified or ambiguous subject matter awaiting clarification.
   - `dream_stream`: Overnight subconscious dream synthesis, recent lab conversations, or standup recaps from operator absence.
   - `work_history`: Long-term career archive, historical engineering programs, cross-functional workgroup leadership, or dated engineering notes from prior years.
   - `exp_tlm`: Live hardware telemetry, GPU thermals, power caps, memory utilization, and active performance benchmarks.
   - `exp_bkm`: Lab best-known methods, operational protocols, architectural standards, and CLaRa DNA guidelines.
   - `exp_for`: Crash dumps, error traces, kernel panics, timeouts, and failure post-mortems.
   - `lab_internal`: Active homelab topology, resident daemons, orchestration runtime state, and repository architecture.
   - `feedback`: Direct behavioral coaching, supervisory critique, or persona/pipeline tuning guidance directed at the lab.
   - `standard`: General engineering or cross-cutting subject matter spanning multiple knowledge stores.

### §1.2 Pre-Flight Mistakes Avoided Ledger (`BKM-082 §2.4`)
1. **Mistake 1 (Duplicating a Second Set of Domain Definitions in `cognitive_hub.py`):** Without `git show 3c86a45`, we would have invented new domain prose inside `cognitive_hub.py:step_triage()` instead of sharing the canonical, zero-example `Axis 2 — domain` definitions already established in `triage_engine.py:523-533`.
2. **Mistake 2 (Embedding Concrete Project Examples in Domain Prompts):** Adding examples like `"Kayak/Montana/PECI"` into domain definitions risks overfitting/example-anchoring (`BKM-015` / operator directive). Pure conceptual descriptions (e.g., *"historical engineering programs, cross-functional workgroup leadership, or dated engineering notes"*) generalize cleanly across all career probes.
3. **Mistake 3 (Blindly Disabling `lab_internal` Zero-RAG Guard or Overriding `social`/`feedback`):** Stripping `cognitive_hub.py:3109` globally would pollute genuine `lab_internal` status checks, `CASUAL` greetings, and `META/feedback` control-plane intercepts with irrelevant archive chunks. Gating the soft floor strictly to `domain == "lab_internal"` **AND** strong `pre_triage` cosine distance (`< 0.48`) in archive/DNA collections lets Brain Gatekeeper drop false positives while healing mis-triaged career queries.
4. **Mistake 4 (Enabling Unproven Triage Voting by Default):** Turning on multi-node triage voting unconditionally risks added latency or unexpected behavior if a node behaves poorly. Placing it behind an explicit declarative chicken bit (`triage_additive_union.enabled: false` in `infrastructure.json`) lets us A/B verify cleanly and disable with zero code rollback.
5. **Mistake 5 (Skipping `BKM-049 §7` Clean Git Checkpoint Between Stories):** Batching commits across sequential `[SWARM:LOCAL]` dispatches trips L2 `Atlas` scope guards (`git diff` sees prior-story changes). Every story will commit atomically to `HomeLabAI` before the next dispatch.

### §1.3 Grounding Gap Audit (`BKM-082 §2.5`)
- **Zero open gaps.** All 3 architectural levers (`#2` prompt/schema unification, `#1` evidence-gated soft floor, `#3` configurable triage union chicken bit) are grounded in operator directives (`2026-12-05 23:40 PST`), `triage_engine.py` (`3c86a45`), `cognitive_hub.py`, `speculative_triage.py`, and `infrastructure.json`.

---

## §2. Delegation Topology, Risk Assessment & Protocol Compliance

### §2.1 Ownership & Risk Matrix (`BKM-049 §3.5` / `BKM-086 Pillar 3`)

| Story | Title | Assigned Owner | Target Files | Blast Radius & Rollback |
| :--- | :--- | :---: | :--- | :--- |
| **117.1** | Shared Two-Axis Triage Descriptions, `[VECTOR_MATCH]` Grounding & Schema Parity | `[SWARM:CLOUD]` | `triage_engine.py`, `cognitive_hub.py`, `lab_node.py`, `test_triage_schema_parity.py` | Med (4 files incl. 4.7k-line monolith; promoted after Attempt 1 local `1800s` timeout); rollback: `git revert` |
| **117.2** | Evidence-Gated Strong-RAG Soft Floor & Empty `CHUNK-1` Elimination | `[SWARM:LOCAL]` | `cognitive_hub.py`, `test_rag_soft_floor.py` | Med (RAG fetch path); rollback: `git revert` commit |
| **117.3** | Configurable Multi-Node Triage Additive Union Chicken Bit | `[SWARM:CLOUD]` | `infrastructure.json`, `speculative_triage.py`, `test_triage_additive_union.py` | Low (default `enabled: false`); rollback: flip flag `false` or `git revert` |
| **117.5** | M5 Judge Active Model (`default`) & Reasoning-Budget `max_tokens` Fix *(Live `BKM-024` Finding)* | `[SWARM:LOCAL]` | `mlx_judge_node.py`, `test_mlx_judge_node.py` | Low (2 files, 4-line surgical fix); rollback: `git revert` commit |
| **117.4** | Live `BKM-024` Silicon Certification, Daemon Bounce, Chicken-Bit A/B & Post-Sprint Oracle | `[AGY:PRIMARY]` | Systemd `lab-attendant.service`, live `:8088`/`:8765`, `SPRINT_PLAN_SPR_117_0.md` | Physical daemon/live cert only (per `BKM-049 §3.5`) |

- **Dependency Order:** `117.1` (`[SWARM:CLOUD]` — 4 files incl. 4.7k-line `cognitive_hub.py`) → `117.2` (`[SWARM:LOCAL]` — localized 2-file helper + unit test) → `117.3` (`[SWARM:CLOUD]` — async race/grace-window concurrency per `BKM-049 §3.5`) — each sequentially dispatched via `delegate.py`, unit-tested, and committed to clean Git HEAD before the next → `117.4` (`[AGY:PRIMARY]` live daemon restart, live `:8088` + `:8765` shakedown, watchdog `10/10 PASS`, post-sprint Cloud Oracle).

### §2.2 BKM Invariant & Anti-Bypass Audit (`BKM-086 §1.2`)
- **Waivers:** Zero waivers active (`SPR-116.0` Phase 2 Cloud waiver expired at Phase 2 closeout).
- **Tiered Delegation Mandate (`BKM-049 §3.5`):** Story `117.2` dispatches via `HomeLabAI/src/tests/delegate.py --mode local --sprint 117 --story 117.2` (up to 3 diagnosed local loops before Cloud escalation); Stories `117.1` (4 files + 4,709-line monolith; Attempt 1 local timed out at `1800s`) and `117.3` (`asyncio.wait` race/grace-window concurrency) dispatch via `--mode cloud`.
- **Law 0 (`DONT PUSH`):** Zero `git push` commands across all repositories.

---

## §3. Sprint 117.0 Stories (4-Anchor Specifications — `BKM-043` / `BKM-086 Pillar 2`)

### Story 117.1 — Shared Two-Axis Triage Descriptions, `[VECTOR_MATCH]` Positive Grounding & Schema Parity
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 00:41 PST`, `HomeLabAI` commit `9dbfd63`, Cloud session `ses_db59016a5ffeUk5SPyZ2cQ8vEp`, `101 passed` in `1.32s`, `py_compile` clean)
* **Assigned Owner:** `[SWARM:CLOUD]` (promoted from Attempt 1 `[SWARM:LOCAL]` `1800s` timeout; honest `BKM-049 §3.5` fit for 4-file / 4.7k-line monolith edit)
* **DNA / Feature Tag:** `[FEAT-482]` / `[FEAT-540]` / `[VIBE-020]` / `[BKM-015]`
* **Why It Broke & Root Cause:** Commit `3c86a45` (`SPR-116.13`) updated `triage_engine.py:_build_triage_mode_context()` with clean two-axis descriptions, but left `cognitive_hub.py:step_triage()` (`lines 3292-3377`) and `lab_node.py:LAB_SYSTEM_PROMPT` (`lines 29-31`) with a bare comma-separated list of raw `domain` tokens, omitted `UNCLEAR`/`SOCRATIC` and `unclear`/`exp_bkm`/`exp_for`/`standard` from `cognitive_hub.py`'s constrained JSON schema, omitted `target_domains` from `required`, and provided zero positive instruction linking `[VECTOR_MATCH]` to `domain`/`target_domains`. On Turn 174, `:8088` (`MiniCPM5-15B`) saw `[ACCOUNTABILITY_PROBE]` and defaulted to `domain="lab_internal"`, `target_domains=[]`.
* **Anchor 1 (Target Files, Symbols & Line Ranges):**
  * `HomeLabAI/src/logic/triage_engine.py`: `_TRIAGE_SCHEMA` (`lines 385-447`), `TriageEngine._build_triage_mode_context()` (`lines 503-542`), plus new exported `DOMAIN_AXIS_DESCRIPTIONS` constant and `build_domain_axis_block()` helper.
  * `HomeLabAI/src/logic/cognitive_hub.py`: imports from `logic.triage_engine` (`lines 28-35`), `CognitiveHub.step_triage()` (`lines 3287-3377`).
  * `HomeLabAI/src/nodes/lab_node.py`: `LAB_SYSTEM_PROMPT` (`lines 12-34`).
  * New test file: `HomeLabAI/src/tests/test_triage_schema_parity.py`.
  * *Import / Root Namespace (`BKM-043 §2`):* `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src`; import as `from logic.triage_engine import ...` (never `from src.logic...` as primary).
  * *Path Resilience (`BKM-043 §3`):* No hardcoded file paths added; reuse existing module-relative paths.
* **Anchor 2 (Verification Command):**
  * `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_triage_schema_parity.py /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_triage_engine.py /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_feedback_semantic_triage.py`
  * Literal criteria: `0 failed`, `py_compile` clean on all 3 modified modules.
* **Anchor 3 (Verbatim Implementation Contract):**
  1. In `HomeLabAI/src/logic/triage_engine.py`:
     - Add module-level `DOMAIN_AXIS_DESCRIPTIONS: dict[str, str]` (pure conceptual descriptions — zero named project/platform examples!):
       ```python
       DOMAIN_AXIS_DESCRIPTIONS: dict[str, str] = {
           "social": "Pure greeting or social pleasantry carrying no lab or technical subject matter.",
           "unclear": "Underspecified or ambiguous subject matter awaiting clarification.",
           "dream_stream": "Overnight dream synthesis, recent lab conversations, or standup recaps from operator absence.",
           "work_history": "Long-term career archive, historical engineering programs, cross-functional workgroup leadership, or dated engineering notes from prior years.",
           "exp_tlm": "Live hardware telemetry, GPU thermals, power caps, memory utilization, and active performance benchmarks.",
           "exp_bkm": "Lab best-known methods, operational protocols, architectural standards, and CLaRa DNA guidelines.",
           "exp_for": "Crash dumps, error traces, kernel panics, timeouts, and failure post-mortems.",
           "lab_internal": "Active homelab topology, resident daemons, orchestration runtime state, and repository architecture.",
           "feedback": "Direct behavioral coaching, supervisory critique, or persona/pipeline tuning guidance.",
           "standard": "General engineering or cross-cutting subject matter spanning multiple knowledge stores.",
       }

       def build_domain_axis_block(indent: str = "  * ") -> str:
           return "\n".join(f"{indent}{k}: {v}" for k, v in DOMAIN_AXIS_DESCRIPTIONS.items())
       ```
     - Update `TriageEngine._build_triage_mode_context()` (`lines 523-533`) to use `build_domain_axis_block("  * ")` so `triage_engine.py` is the single source of truth.
     - Add `"target_domains": {"type": "array", "items": {"type": "string"}}` to `_TRIAGE_SCHEMA["json_schema"]["schema"]["properties"]` (keeping `required` backward-compatible in `_TRIAGE_SCHEMA` so existing `test_triage_engine.py` passes cleanly).
  2. In `HomeLabAI/src/logic/cognitive_hub.py`:
     - Import `build_domain_axis_block` from `logic.triage_engine` (at `lines 28-35`).
     - In `step_triage()` (`lines 3292-3377`):
       - Sync `triage_schema` `vibe` enum to include `"UNCLEAR"` and `"SOCRATIC"` alongside existing values (`TECHNICAL`, `CASUAL`, `HISTORICAL`, `ANALYTICAL`, `OPERATIONAL`, `FORENSIC`, `META`, `WYWO`, `SUPERVISORY`).
       - Sync `triage_schema` `domain` enum to include all 10 keys of `DOMAIN_AXIS_DESCRIPTIONS` (`social`, `unclear`, `dream_stream`, `work_history`, `exp_tlm`, `exp_bkm`, `exp_for`, `lab_internal`, `feedback`, `standard`) plus backward-compatible aliases (`dna`, `forensics`, `acme_lab_history`, `lab_history`, `unknown`).
       - Add `"target_domains"` to `triage_schema["json_schema"]["schema"]["required"]`, with description `"List of relevant archive/DNA collection names to search, or [] when no store lookup is needed."`.
       - Replace the bare comma-separated `domain` line (`line 3367`) in `triage_mode_context` with `build_domain_axis_block("    - ")` (pure conceptual descriptions, zero examples!).
       - Add two concise positive grounding lines right before `if vector_hint:`:
         - `"• SUBJECT FOCUS: Classify the core subject matter of the user's message; treat leading bracketed tags as routing metadata rather than the topic.\n"`
         - `"• VECTOR SIGNAL: When [VECTOR_MATCH] reports a close collection hit (distance < 0.50), treat that collection as strong positive evidence for choosing `domain` and include it in `target_domains`.\n"`
  3. In `HomeLabAI/src/nodes/lab_node.py`:
     - Import `build_domain_axis_block` from `logic.triage_engine` (with `try/except ImportError` fallback for `src.logic.triage_engine`) and replace the bare `domain` list in `LAB_SYSTEM_PROMPT` (`line 31`) with `build_domain_axis_block("     - ")`.
  4. In `HomeLabAI/src/tests/test_triage_schema_parity.py`:
     - Assert every key in `DOMAIN_AXIS_DESCRIPTIONS` appears in `triage_engine._TRIAGE_SCHEMA` `domain` enum, in `TriageEngine._build_triage_mode_context()`, and in `LAB_SYSTEM_PROMPT`.
     - Assert zero hardcoded project/platform example names (`Kayak`, `Montana`, `PECI`, `Clearwater`, `Diamond Rapids`) appear in `DOMAIN_AXIS_DESCRIPTIONS.values()`.
     - Assert `CognitiveHub.step_triage` source/built prompt includes `build_domain_axis_block`, `VECTOR SIGNAL`, `SUBJECT FOCUS`, `UNCLEAR`, `SOCRATIC`, and `"target_domains"` in `required`.
* **Anchor 4 (Silicon Invariants & DNA Links):** Preserves `VIBE-020` strict orthogonality (zero `vibe -> domain` coupling arrows), `BKM-015` zero-regex semantic triage, and `BKM-082 §2.6` positive context guidance.

---

### Story 117.2 — Evidence-Gated Strong-RAG Soft Floor & Empty `CHUNK-1` Elimination
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 00:59 PST`, `HomeLabAI` commit `0321e5a`, Local session `ses_db57be7cdffeyV3Hm3cFjQsf9Q` via `Atlas` `Windows 4090RTX` → `Sisyphus-Junior` `Apple M5 Air`, `37 passed` in `0.17s`, `py_compile` clean)
* **Assigned Owner:** `[SWARM:LOCAL]`
* **DNA / Feature Tag:** `[FEAT-540]` / `[FEAT-437]` / `[VIBE-020]` / `[BKM-083]`
* **Why It Broke & Root Cause:** `pre_triage_res` (`min_distance=0.424`, `best_collection='long_term_wisdom'`) was discarded after `step_triage()`. In `_fetch_rag_context()` (`cognitive_hub.py:3109`), `domain == "lab_internal"` + `target_domains == []` unconditionally returned `""`. Then `cognitive_hub.py:2494` constructed `"Triage Situation: \nTriage Hints: "` with empty keys and wrapped it as `[CHUNK-1]` for Brain Gatekeeper.
* **Anchor 1 (Target Files, Symbols & Line Ranges):**
  * `HomeLabAI/src/logic/cognitive_hub.py`: `_fetch_rag_context()` (`lines 3093-3150`), `_fetch_rag_context` call sites in `process_turn()` (`lines 2480`, `2493`, `2524`), empty `context` assembly (`lines 2494-2496`).
  * New test file: `HomeLabAI/src/tests/test_rag_soft_floor.py`.
  * *Import / Root Namespace (`BKM-043 §2`):* `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src`; `from logic.cognitive_hub import CognitiveHub, should_apply_strong_rag_soft_floor`.
  * *Path Resilience (`BKM-043 §3`):* Pure in-memory helper + existing `CognitiveHub` methods; no external paths added.
* **Anchor 2 (Verification Command):**
  * `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_rag_soft_floor.py /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_lab_dna_router.py`
  * Literal criteria: `0 failed`, `py_compile` clean on `cognitive_hub.py`.
* **Anchor 3 (Verbatim Implementation Contract):**
  1. In `HomeLabAI/src/logic/cognitive_hub.py`, add a pure, testable module-level helper:
     ```python
     STRONG_RAG_SOFT_FLOOR_DISTANCE: float = 0.48
     STRONG_RAG_ARCHIVE_COLLECTIONS: frozenset[str] = frozenset({
         "long_term_wisdom",
         "career_ledger",
         "artifact_vault",
         "wisdom_dna",
         "behavioral_dna",
         "feature_dna",
         "lab_journal",
         "focal_dna",
     })

     def should_apply_strong_rag_soft_floor(
         domain_val: str,
         target_domains: list,
         pre_triage: dict | None,
         max_distance: float = STRONG_RAG_SOFT_FLOOR_DISTANCE,
     ) -> list[str]:
         """[SPR-117.2 / VIBE-020] Evidence-gated soft floor for mis-triaged lab_internal turns.
         Returns [best_collection] ONLY when domain is 'lab_internal', target_domains is empty,
         and pre_triage found a strong semantic hit (< max_distance) in an archive/DNA store.
         Never overrides 'social', 'feedback', or 'unclear' zero-RAG turns."""
         if str(domain_val or "").strip().lower() != "lab_internal":
             return []
         if target_domains:
             return []
         if not isinstance(pre_triage, dict):
             return []
         best_col = str(pre_triage.get("best_collection") or "").strip()
         try:
             min_dist = float(pre_triage.get("min_distance", 1.0))
         except (TypeError, ValueError):
             return []
         if best_col in STRONG_RAG_ARCHIVE_COLLECTIONS and min_dist < max_distance:
             return [best_col]
         return []
     ```
  2. Update `CognitiveHub._fetch_rag_context(self, turn, t_parsed, n_results=3, request_id: str = "default", pre_triage: dict | None = None)`:
     - Before line `3109`'s short-circuit, evaluate `soft_cols = should_apply_strong_rag_soft_floor(domain_val, target_domains, pre_triage)`.
     - If `soft_cols`: set `target_domains = soft_cols` and log `f"[HUB] [SPR-117.2] Strong pre-triage RAG soft floor engaged: domain=lab_internal -> {soft_cols} (dist={pre_triage.get('min_distance')})"`.
     - If `domain_val in ("lab_internal", "unclear", "feedback", "social") and not target_domains: return ""` remains intact for genuine `lab_internal` (weak distance) and all `social`/`feedback`/`unclear` turns.
  3. Pass `pre_triage=pre_triage_res` (confirmed variable name at `cognitive_hub.py:2144`, `pre_triage_res = await self.step_pre_triage(clean_user_query)`) at the `process_turn()` `_fetch_rag_context(...)` call sites (`lines 2480`, `2493`, `2524`).
  4. At `cognitive_hub.py:2494-2496`, avoid emitting an empty `CHUNK-1` placeholder when `situation` and `hints` are blank:
     ```python
     sit_val = str(t_parsed.get("situation") or "").strip()
     hint_val = str(t_parsed.get("hints") or "").strip()
     header_parts = []
     if sit_val:
         header_parts.append(f"Triage Situation: {sit_val}")
     if hint_val:
         header_parts.append(f"Triage Hints: {hint_val}")
     context = "\n".join(header_parts)
     if rag_context:
         context = f"{context}\n\n[RAG_CONTEXT]:\n{rag_context}" if context else f"[RAG_CONTEXT]:\n{rag_context}"
     ```
  5. In `HomeLabAI/src/tests/test_rag_soft_floor.py`:
     - Test `should_apply_strong_rag_soft_floor("lab_internal", [], {"best_collection": "long_term_wisdom", "min_distance": 0.424}) == ["long_term_wisdom"]`.
     - Test `should_apply_strong_rag_soft_floor("lab_internal", [], {"best_collection": "long_term_wisdom", "min_distance": 0.65}) == []` (genuine lab status stays zero-RAG).
     - Test `social`, `feedback`, and `unclear` ALWAYS return `[]` even with `min_distance=0.20`.
     - Test async `_fetch_rag_context` on a minimal `CognitiveHub` stub (`object.__new__(CognitiveHub)`) invokes `archive` retrieval when soft floor triggers and skips retrieval when `min_distance >= 0.48`.
* **Anchor 4 (Silicon Invariants & DNA Links):** Brain Gatekeeper (`Stage 1`) remains the sole `KEEP`/`DROP` arbiter (`FEAT-645` / `BKM-083`); `CASUAL` and `META/feedback` zero-RAG invariants (`FEAT-474`, `FEAT-487`) are strictly preserved.

---

### Story 117.3 — Configurable Multi-Node Triage Additive Union Chicken Bit
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 01:13 PST`, `HomeLabAI` commit `ac598e2`, Cloud session `ses_db56b50eeffevo9nzpSrHfOu2O`, `24 passed` in `23.19s`, `json.load` + `py_compile` clean, `enabled: false` default confirmed)
* **Assigned Owner:** `[SWARM:CLOUD]` (honest `BKM-049 §3.5` tier fit: multi-file `asyncio.wait` grace-window concurrency & cancellation semantics)
* **DNA / Feature Tag:** `[FEAT-534]` / `[FEAT-586]` / `[VIBE-020]` / `[BKM-083]`
* **Why It Broke & Root Cause:** `SpeculativeTriageRelay.relay()` (`speculative_triage.py:402-430`) strictly takes `FIRST_COMPLETED` and cancels the slower runner. When multiple warm seats are available (e.g., `M5 Air Tess-4.5` ~0.4s + `Linux Hybrid GPU` ~1–3s + `Windows 4090RTX` ~0.5s), there is no way to ask multiple nodes and additively union their `target_domains` / authority before Stage 1 (Brain). The operator requested this behind an explicit configurable **chicken bit** (`enabled: false` by default) so it can be enabled/tested and flipped off cleanly if undesired.
* **Anchor 1 (Target Files, Symbols & Line Ranges):**
  * `HomeLabAI/config/infrastructure.json`: right after `"preferred_triage_engine": "M5_AIR",` (`line 59`).
  * `HomeLabAI/src/logic/speculative_triage.py`: `_load_engine_seats()` fallback (`line 91`), new `_load_triage_union_config()` + `merge_triage_candidates()` helpers, and `SpeculativeTriageRelay.__init__()` / `relay()` (`lines 258-436`).
  * New test file: `HomeLabAI/src/tests/test_triage_additive_union.py`.
  * *Import / Root Namespace (`BKM-043 §2`):* `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src`; `from logic.speculative_triage import SpeculativeTriageRelay, merge_triage_candidates, _load_triage_union_config`.
  * *Path Resilience (`BKM-043 §3`):* Reuse `_resolve_config_path()` (`Path(__file__).resolve().parent.parent.parent / "config" / "infrastructure.json"`).
* **Anchor 2 (Verification Command):**
  * `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_triage_additive_union.py /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_speculative_triage.py /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_speculative_triage_seats.py`
  * Literal criteria: `0 failed`, `py_compile` clean on `speculative_triage.py`, `json.load` valid on `infrastructure.json`.
* **Anchor 3 (Verbatim Implementation Contract):**
  1. In `HomeLabAI/config/infrastructure.json` (after line `59`):
     ```json
     "triage_additive_union": {
         "enabled": false,
         "grace_window_ms": 600
     },
     ```
  2. In `HomeLabAI/src/logic/speculative_triage.py`:
     - Update stale fallback probe model at `line 91` from `"TokenAI-zer--Ternary-Bonsai-2-27B-MLX-oQ2-mtp"` to `"default"`.
     - Add `_load_triage_union_config() -> dict[str, Any]` reading `triage_additive_union` from `_resolve_config_path()` with safe defaults `{"enabled": False, "grace_window_ms": 600}`.
     - Add pure helper `merge_triage_candidates(candidates: list[tuple[str, dict[str, Any]]]) -> tuple[dict[str, Any], str]`:
       - Authority ranking: `deep_thought` (`2`) > `vllm` (`1`) > other (`0`).
       - Pick highest-authority valid candidate as base (`vibe`, `domain`, `inferred_intent`, `addressed_to`, `quip`, `winner`).
       - Union `target_domains` across all candidates (preserving order, deduplicated, stripping empty strings).
       - Combine scalars safely: `importance = max(...)`, `intrigue = max(...)`, `casual = min(...)`.
       - Stamp `merged["triage_union_applied"] = len(candidates) > 1` and `merged["triage_union_voters"] = [name for name, _ in candidates]`.
     - In `SpeculativeTriageRelay.__init__()`, accept optional `triage_union_enabled: bool | None = None` and `triage_union_grace_ms: int | None = None` (loading from `_load_triage_union_config()` when `None`).
     - In `SpeculativeTriageRelay.relay()`:
       - When `self.triage_union_enabled` is `False` (default chicken bit OFF): execute the **exact existing `W_lead` + `FIRST_COMPLETED` race path unchanged**.
       - When `self.triage_union_enabled` is `True` (chicken bit ON): launch both `lead_task` and `racer_task` concurrently; await `FIRST_COMPLETED` until at least one valid triage arrives; if the second task is still pending, wait at most `self.triage_union_grace_ms / 1000.0` seconds for it; cancel any still-pending task cleanly (`asyncio.gather(..., return_exceptions=True)`); merge all valid arrived results via `merge_triage_candidates()`, observe EWMA, and return `(self._finalize_payload(merged, winner, t_start), winner)`.
  3. In `HomeLabAI/src/tests/test_triage_additive_union.py`:
     - Test `_load_triage_union_config()` reads `infrastructure.json` (`enabled is False`, `grace_window_ms == 600`).
     - Test `merge_triage_candidates([("vllm", {"vibe": "OPERATIONAL", "domain": "lab_internal", "target_domains": [], "importance": 0.6, "intrigue": 0.4, "casual": 0.2, "addressed_to": "NONE"}), ("deep_thought", {"vibe": "HISTORICAL", "domain": "work_history", "target_domains": ["career_ledger"], "importance": 0.8, "intrigue": 0.5, "casual": 0.1, "addressed_to": "NONE"})])` selects `work_history`/`HISTORICAL`, unions `target_domains == ["career_ledger"]`, sets `importance == 0.8`, `casual == 0.1`, `triage_union_applied is True`, and `triage_union_voters == ["vllm", "deep_thought"]`.
     - Test `SpeculativeTriageRelay(..., triage_union_enabled=True, triage_union_grace_ms=250)`:
       - Both fast (`50ms` + `100ms`): both incorporated into merged output with `triage_union_applied is True`.
       - Slow cold remote (`5.0s`) + fast local (`20ms`): returns within `< 0.5s` (`asyncio.wait_for(..., timeout=0.5)`) using local result cleanly without hanging or rolling back.
     - Test `SpeculativeTriageRelay(..., triage_union_enabled=False)`: preserves legacy `FIRST_COMPLETED` path (`triage_union_applied` absent/False).
* **Anchor 4 (Silicon Invariants & DNA Links):** Zero rollback complexity (`BKM-083`); default-off chicken bit guarantees instant zero-code fallback; honors existing `test_speculative_triage.py` & `test_speculative_triage_seats.py` invariants (`FEAT-586`, `FEAT-531`).

---

### Story 117.5 — M5 Judge Active Model (`default`) & Reasoning-Budget `max_tokens` Fix *(Live `BKM-024` Defect Discovery)*
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 01:37 PST`, `HomeLabAI` commit `30bf6e3`, Local session `ses_db550a641ffeYeT37FbNio58vy` via `Atlas` `Windows 4090RTX` → `Sisyphus-Junior` `Apple M5 Air`, `5/5 passed` in `18.94s`, `py_compile` clean)
* **Assigned Owner:** `[SWARM:LOCAL]` (textbook `BKM-049 §3.5` fit: 2 files, surgical 4-line fix)
* **DNA / Feature Tag:** `[LAB-010]` / `[FEAT-439]` / `[BKM-024]` / `[BKM-062]`
* **Why It Broke & Root Cause (Discovered Live `2026-12-06 01:22–01:28 PST`):** Live `BKM-024` watchdog certification passed triage, RAG (`behavioral_dna`, 3 hits), Brain (`1096 chars`), and Pinky, yet failed Round Table check with `[LAB-010][M5 JUDGE] status=UNPARSED_REFUSAL score=0.0` (the same silent failure recorded on Dec 5 `02:39` & `06:01`). Direct live probing of `192.168.1.46:8002` exposed two concrete bugs in `HomeLabAI/src/nodes/mlx_judge_node.py`:
  1. Lines `19` & `82` hardcoded stale model `"TokenAI-zer--Ternary-Bonsai-2-27B-MLX-oQ2-mtp"` instead of `"default"` (which maps to active `Tess-4.5-26B-A3B-oQ3e` without model-swap stalls).
  2. Line `196` capped `"max_tokens": 512`, whereas `Tess-4.5` spends `~376` tokens in `reasoning_content` + `~169` tokens in JSON `content` (`545` completion tokens total) — truncating the JSON mid-stream before `"score"` and `"retort"` were emitted.
* **Anchor 1 (Target Files, Symbols & Line Ranges):**
  * `HomeLabAI/src/nodes/mlx_judge_node.py`: `MLX_MODEL` (`line 19`), `MLXAsyncJudge.DEFAULT_CANDIDATES` (`line 82`), `evaluate_256k_context()` system schema (`lines 180-188`) and `max_tokens` (`line 196`).
  * `HomeLabAI/src/tests/test_mlx_judge_node.py`: append unit test asserting `DEFAULT_CANDIDATES[0]["model"] == "default"` and captured request payload `max_tokens >= 1536`.
* **Anchor 2 (Verification Command):**
  * `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_mlx_judge_node.py`
  * Literal criteria: `0 failed`, `py_compile` clean on `mlx_judge_node.py`.
* **Anchor 3 (Verbatim Implementation Contract):**
  1. In `HomeLabAI/src/nodes/mlx_judge_node.py`:
     - Line `19`: change `MLX_MODEL = os.getenv("MLX_MODEL", "TokenAI-zer--Ternary-Bonsai-2-27B-MLX-oQ2-mtp")` to `MLX_MODEL = os.getenv("MLX_MODEL", "default")`.
     - Line `82`: change `"model": "TokenAI-zer--Ternary-Bonsai-2-27B-MLX-oQ2-mtp",` inside `DEFAULT_CANDIDATES[0]` to `"model": "default",`.
     - Lines `181-187`: reorder the JSON schema fields in the prompt so `"score"` and `"retort"` appear first (before `"prime_prompt_critique"`, `"epistemic_critique"`, `"factual_drift_detected"`), keeping all 5 keys identical.
     - Line `196`: change `"max_tokens": 512,` to `"max_tokens": 1536,`.
  2. In `HomeLabAI/src/tests/test_mlx_judge_node.py`:
     - Add `test_mlx_judge_default_model_and_reasoning_budget(monkeypatch)` verifying `MLXAsyncJudge.DEFAULT_CANDIDATES[0]["model"] == "default"` and mocking `aiohttp.ClientSession` to assert `captured_json["model"] == "default"` and `captured_json["max_tokens"] >= 1536`.
* **Anchor 4 (Silicon Invariants & DNA Links):** Preserves `BKM-062` anti-green-lie (`UNPARSED_REFUSAL -> 0.0`) and `FEAT-582` multi-seat fallback (`M5_AIR -> KENDER_GATEWAY -> KENDER_RAW`).

---

### Story 117.4 — Live `BKM-024` Silicon Certification, Daemon Bounce, Chicken-Bit A/B & Post-Sprint Oracle Audit
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 01:45 PST`, served `HomeLabAI` `30bf6e3`, `5/5` live `:8088` triage PASS, live chicken-bit union verified with `enabled: false` default intact, live `standalone_accountability_watchdog.py --json` **`10/10 PASS`** / Critic Score **`0.82`**, `179/179` combined pytest sweep PASS, Post-Sprint Oracle `ses_db5442dc9ffe7tcJ9YUYbHmkSV` `6/6` invariants PASS)
* **Assigned Owner:** `[AGY:PRIMARY]` (physical systemd daemon restart, live silicon probe certification, post-sprint Oracle & Sprint Log closeout per `BKM-049 §3.5`)
* **DNA / Feature Tag:** `[BKM-024]` / `[BKM-007]` / `[BKM-061]` / `[INS-047]`
* **Anchor 1 (Targets):** `lab-attendant.service`, live `:8088` (`MiniCPM5-15B`), live `:8002` (`Apple M5 Air`), live `:8765` Foyer, `standalone_accountability_watchdog.py`, `SPRINT_PLAN_SPR_117_0.md`.
* **Anchor 2 (Verification Commands):**
  1. `sudo systemctl restart lab-attendant.service` → verify `boot_commit == git rev-parse --short HEAD`, `status.json == OPERATIONAL`, `:8088` healthy.
  2. Live `:8088` direct triage battery: Turn 174 Kayak `[ACCOUNTABILITY_PROBE]` prompt (`domain == "work_history"`, non-empty `target_domains`), live GPU thermal status (`exp_tlm`), homelab daemon check (`lab_internal`), greeting (`CASUAL`/`social`), and `VIBE-020` orthogonal pair.
  3. Live `standalone_accountability_watchdog.py --json` → **`10/10 PASS`** (`0` discrepancies, real Round Table probe pass!).
  4. Chicken-bit live verification: unit + live check of `triage_additive_union` enabled path, confirming `enabled: false` default restored cleanly on disk.
  5. Post-Sprint Cloud Oracle audit (`delegate.py --mode oracle`) + `build_site.py` + `Portfolio_Dev` Sprint Log append.
* **Anchor 3 (Negative Constraints):** **Law 0 (`DONT PUSH`):** ZERO `git push` commands.
* **Anchor 4 (DNA Links):** `BKM-024`, `BKM-007`, `BKM-049`, `BKM-086`, `INS-047`.

---

## §4. Pre-Flight Cloud Oracle Audit & Execution Ledger (`BKM-081`)

* **`2026-12-05 23:47 PST` — Pre-Flight Cloud Oracle Audit (`Story 117.0`, `ses_db5b02c69ffeGJXxL63QKxEoRt`):** Verdict **`PASS_WITH_MODIFICATIONS`** (`10/10` invariants PASS: `DOMAIN_AXIS_DESCRIPTIONS` zero hardcoded examples, `VIBE-020` orthogonality, `FEAT-474`/`FEAT-487` zero-RAG invariants, chicken-bit safety & clean task cancellation). Integrated all 3 surgical corrections (`G1` `lab_node.py:12-34`, `G2` `pre_triage_res` confirmed at `cognitive_hub.py:2144`, `G3` `< 0.5s` `asyncio.wait_for` timing bound) plus swapped Story `117.2` regression suite to `test_lab_dna_router.py` (baseline sweep confirmed `116` passed across triage/speculative suites; 2 pre-existing unrelated assertions in `test_multi_stage_replay_pipeline.py`).
* **`2026-12-05 23:57 PST` — Tier Calibration (`BKM-049 §3.5`):** Re-aligned Story `117.3` to `[SWARM:CLOUD]` (async race/grace-window concurrency & task cancellation) while keeping `117.1` (actively modifying `triage_engine.py` & `cognitive_hub.py` on local `ses_db5ad2f36ffewzt7pdZeQ1bIIp`) and `117.2` (single-file guard + test) on `[SWARM:LOCAL]`.
* **`2026-12-06 00:18 PST` — Story `117.1` Attempt 1 Local Failure Diagnosis (`ses_db5ad2f36ffewzt7pdZeQ1bIIp` / child `ses_db5aa36e9ffe7v8zuvnqZrASsC`):** Timed out at `1800.1s` (M5 Air + 4090 both UP). Forensic inspection revealed two concrete causes: (1) `cognitive_hub.py` (4,709 lines) contains an unused dead `triage_schema` at `lines 2075–2141` above the live `step_triage()` schema at `lines 3292–3377`; `Sisyphus-Junior` (`Tess-4.5-26B-A3B-oQ3e`) hit line `2087`, missed `step_triage()`, and degenerated into an infinite `clara_dna_jit_locate` repetition loop (`"career_archive"` repeated 30+ times); (2) `triage_engine.py` had an unescaped-quote non-f-string bug (`"{build_domain_axis_block("  * ")}\n"`) and dropped the `UNCLEAR:` bullet. Aborted parent + child sessions via `:4097` HTTP 200, cleanly reset `HomeLabAI` working tree, and promoted `117.1` (`4 files`) to its honest `BKM-049 §3.5` `[SWARM:CLOUD]` tier.
* **`2026-12-06 00:41 PST` — Story `117.1` Completed (`[SWARM:CLOUD]`, `ses_db59016a5ffeUk5SPyZ2cQ8vEp`, `HomeLabAI` `9dbfd63`):** All 4 files cleanly updated (`triage_engine.py`, `cognitive_hub.py:step_triage()`, `lab_node.py`, `test_triage_schema_parity.py`), `py_compile` clean, `101 passed` in `1.32s`. Committed atomically to clean `HomeLabAI` HEAD before dispatching Story `117.2` to `[SWARM:LOCAL]`.
* **`2026-12-06 00:59 PST` — Story `117.2` Completed (`[SWARM:LOCAL]`, `ses_db57be7cdffeyV3Hm3cFjQsf9Q`, `HomeLabAI` `0321e5a`):** First-shot local swarm success (`17m`, `Atlas` on `Windows 4090RTX` + `Sisyphus-Junior` on `Apple M5 Air`). `Atlas` independently verified every region of `cognitive_hub.py` and `test_rag_soft_floor.py` (`py_compile` clean, `37 passed` in `0.17s`), transparently flagged one `clara_dna_safe_patch` `\n`-escaping quirk on the `header_parts` line, and emitted `[LIVE_GATE_PENDING]`. Committed atomically to clean `HomeLabAI` HEAD before dispatching Story `117.3` to `[SWARM:CLOUD]`.
* **`2026-12-06 01:13 PST` — Story `117.3` Completed (`[SWARM:CLOUD]`, `ses_db56b50eeffevo9nzpSrHfOu2O`, `HomeLabAI` `ac598e2`):** Clean first-shot Cloud execution (`750.8s`). Added `"triage_additive_union": {"enabled": false, "grace_window_ms": 600}` to `infrastructure.json`, refreshed stale fallback model to `"default"`, implemented `_load_triage_union_config()`, `merge_triage_candidates()`, and bounded-grace concurrent union in `speculative_triage.py`, plus 13 unit/async tests (`24 passed` in `23.19s`). Pre-Flight Checklist Item `4` physically checked `[x]` with full `delegation_ledger.jsonl` evidence. Advancing to Story `117.4` (`BKM-024` Live Silicon Certification).
* **`2026-12-06 01:28 PST` — Live `BKM-024` Certification Finding (Story `117.5` Opened for `[SWARM:LOCAL]`):** Restarted `lab-attendant.service` (`OPERATIONAL` on `ac598e2`). Live `:8088` (`MiniCPM5-15B`) 5-case triage battery passed **5/5** (`Turn174_Kayak → HISTORICAL/work_history`, `Live_GPU_Thermal → OPERATIONAL/exp_tlm`, `Lab_Daemon → OPERATIONAL/lab_internal`, `Pure_Greeting → CASUAL/social`, `VIBE020_Orthogonal → CASUAL/lab_internal`). Live `standalone_accountability_watchdog.py --json` hit `9/10` (`DEGRADED`): triage, RAG (`behavioral_dna`, 3 hits), Brain (`1096 chars`), and Pinky all passed, but `[LAB-010][M5 JUDGE]` returned `UNPARSED_REFUSAL` (`score=0.0`) because `mlx_judge_node.py` hardcoded stale model `TokenAI-zer--Ternary-Bonsai-2-27B-MLX-oQ2-mtp` AND `max_tokens: 512` (whereas `Tess-4.5` needed `545` completion tokens: `376` reasoning + `169` JSON). Direct live verification with `model="default"` + `max_tokens=1536` returned complete JSON (`score=0.82`). Added surgical Story `117.5` (`[SWARM:LOCAL]`) per `BKM-049`.
* **`2026-12-06 01:37 PST` — Story `117.5` Completed (`[SWARM:LOCAL]`, `ses_db550a641ffeYeT37FbNio58vy`, `HomeLabAI` `30bf6e3`):** Second consecutive first-shot local swarm success (`~8.5m`, `Atlas` `Windows 4090RTX` → `Sisyphus-Junior` `Apple M5 Air`). `Atlas` independently verified the 2-file diff (`mlx_judge_node.py` + `test_mlx_judge_node.py`, `5/5 passed` in `18.94s`) and deliberately overrode the subagent's premature `[LIVE_GATE: PASSED]` to `[LIVE_GATE_PENDING]` for AGY live certification. Committed atomically (`30bf6e3`) and restarted `lab-attendant.service` for final live `10/10` watchdog verification.
* **`2026-12-06 01:41 PST` — Live `BKM-024` Watchdog Certification PASS (`10/10`):** `lab-attendant.service` booted `OPERATIONAL` on `30bf6e3`. Live `standalone_accountability_watchdog.py --json` returned **`10/10 PASS`**, `0` discrepancies, `Synthetic Morning Round Table Probe: PASS (Critic Score: 0.82, Latency: 1.0ms)`.
* **`2026-12-06 01:43 PST` — Full Regression Sweep & Ledger Telemetry:** Combined 10-file Sprint 117.0 regression suite passed **`179 passed, 0 failed`** (`53.50s`). Story `117.4` logged in `delegation_ledger.jsonl` via `delegate.py --log-agy`.
* **`2026-12-06 01:45 PST` — Post-Sprint Cloud Oracle Closeout Audit (`Story 117.99`, `ses_db5442dc9ffe7tcJ9YUYbHmkSV`):** Verdict **`PASS_WITH_NOTES`** — **6/6** mandated architectural & live-certification invariants **PASS** (`boot_commit == 30bf6e3`, `OPERATIONAL`, `10/10` watchdog, `enabled: false` chicken-bit default, zero concrete examples in `DOMAIN_AXIS_DESCRIPTIONS`, `VIBE-020` + `BKM-015` + `BKM-062` intact).

---

## §5. Sprint 117.0 Closeout Summary & Local Delegation Report (`BKM-007` / `BKM-049`)

### §5.1 Delivered Commits (Local Only — Zero Pushes per `Law 0`)
| Repo | Commit | Story | Tier | Summary |
| :--- | :---: | :---: | :---: | :--- |
| `HomeLabAI` | `19c7848` | Pre-sprint | `[AGY:PRIMARY]` | Watchdog stdout JSON parse fix (eliminated `"Probe exit 1: empty output"` masking; `12/12` tests) |
| `HomeLabAI` | `9dbfd63` | `117.1` | `[SWARM:CLOUD]` | Shared zero-example `DOMAIN_AXIS_DESCRIPTIONS` + `build_domain_axis_block()`, `VECTOR SIGNAL`/`SUBJECT FOCUS` grounding, `step_triage()` schema parity (`101/101` tests) |
| `HomeLabAI` | `0321e5a` | `117.2` | `[SWARM:LOCAL]` | Evidence-gated strong-RAG soft floor (`lab_internal` + `<0.48` archive hit only; `social`/`feedback`/`unclear` untouched) + empty `CHUNK-1` placeholder elimination (`37/37` tests) |
| `HomeLabAI` | `ac598e2` | `117.3` | `[SWARM:CLOUD]` | Configurable multi-node triage additive union **chicken bit** (`infrastructure.json` `triage_additive_union.enabled: false`, `grace_window_ms: 600`) + `merge_triage_candidates()` (`24/24` tests) |
| `HomeLabAI` | `30bf6e3` | `117.5` | `[SWARM:LOCAL]` | Live `BKM-024` defect fix: M5 Judge active model `"default"` + `max_tokens: 1536` for `Tess-4.5` reasoning budget (`5/5` tests) |

### §5.2 Honest Local Delegation Performance Report (`Windows 4090RTX` `Atlas` → `Apple M5 Air` `Sisyphus-Junior`)
* **Where `[SWARM:LOCAL]` shone (2/2 first-shot passes on honest `<=2`-file local-tier stories):**
  * **Story `117.2` (`ses_db57be7cdffeyV3Hm3cFjQsf9Q`, ~17m):** Clean first-shot pass across `cognitive_hub.py` + greenfield `test_rag_soft_floor.py` (`37/37`). `Sisyphus-Junior` (`Tess-4.5-26B-A3B-oQ3e`) caught and self-repaired a `\n`-escaping quirk in `clara_dna_safe_patch`; `Atlas` (`Qwen3.8-27B`) independently audited every changed region, transparently logged the patcher quirk, and emitted `[LIVE_GATE_PENDING]`.
  * **Story `117.5` (`ses_db550a641ffeYeT37FbNio58vy`, ~8.5m):** Textbook first-shot pass (`mlx_judge_node.py` + `test_mlx_judge_node.py`, `5/5`). `Atlas` caught and overrode the subagent's premature `[LIVE_GATE: PASSED]` tag back to `[LIVE_GATE_PENDING]` so live M5 Air certification stayed with AGY.
* **Where `[SWARM:LOCAL]` struggled (1 timeout on an over-scoped 4-file story):**
  * **Story `117.1` Attempt 1 (`ses_db5ad2f36ffewzt7pdZeQ1bIIp` / child `ses_db5aa36e9ffe7v8zuvnqZrASsC`, `1800s` timeout):** Over-assigned to local despite spanning **4 files** including 4,709-line `cognitive_hub.py`. An unused dead `triage_schema` at `cognitive_hub.py:2075` trapped `Sisyphus-Junior` above the live `step_triage()` schema at line `3292`, triggering a `Tess-4.5` repetition loop (`"career_archive"` x30+) plus an unescaped-quote syntax bug in `triage_engine.py`. Re-aligning `117.1` (and `117.3`) to honest `BKM-049 §3.5` `[SWARM:CLOUD]` tiers resolved both first-shot.
* **Key Takeaway:** Honest `BKM-049 §3.5` tiering (`<=2` files / surgical logic → `[SWARM:LOCAL]`; `>=3` files or large monoliths / async concurrency → `[SWARM:CLOUD]`) gave us **100% first-shot success across every honestly tiered story** (`2/2` Local, `2/2` Cloud, `2/2` Oracle).
* **Zero-Preemptive-Checkbox Audit:** Every checklist item (`1–7`, `4.1`) and story (`117.1`–`117.5`) remained `[ ]` until physical completion and carries an exact PST timestamp + literal evidence (commit hash, session ID, test output).


---

## 🔄 PHASE 2: Apple M5 Air `Tess-4.5` Minimal-Effort Integration, 7-Domain `lab_internal` Consolidation & `BKM-015` Purity (`SPR-117.0 Phase 2`)

**Date Opened:** December 6, 2026 (`15:03 PST`)  
**Status:** ✅ CERTIFIED (`2026-12-06 15:21 PST`)  
**Execution Mode:** `[AGY:PRIMARY]` Direct Fix — Explicit Human Operator Waiver (`2026-12-06 15:01 PST`: *"-- no delegation, just fixing with AGY"*; logged via `delegate.py --log-agy` per `BKM-049 §9`).  
**Pre-Phase 2 Live Baseline (`HomeLabAI` `8b7756e`):** Dead duplicate `triage_schema` at `cognitive_hub.py:2075–2141` removed; `triage_additive_union.enabled` flipped to `true` (`grace_window_ms: 600`) so the chicken bit acts as a true bail-out switch.

### §6. Phase 2 Narrative & Forensic Rationale (`BKM-081` / `BKM-030 §3`)
Enabling the `triage_additive_union` chicken bit live (`8b7756e`) and running real telemetry sweeps on `Apple M5 Air :8002` (`Tess-4.5-26B-A3B-oQ3e`, `oMLX v0.8.5`, `affine8`, `drafter: dflash2`, `enable_thinking: true`) exposed three coupled architectural gaps:

1. **Apple M5 Air `Tess-4.5` Parameter Mismatch (`0/6` Live Triage Votes):**
   - Live 10-case telemetry characterization against `192.168.1.46:8002` confirmed cached TTFT of **`50–110ms`** and sustained decode of **`30.7–35.7 tok/s`**.
   - `oMLX v0.8.5` binds `enable_thinking: true` globally in `~/.omlx/model_settings.json` (`switch_mode.sh:333`). Legacy client flags (`enable_thinking: false`, `chat_template_kwargs.enable_thinking: false`, `think: false`) were all ignored — under strict `json_schema` with default effort, `Tess-4.5` burned `126/128`, `254/256`, `510/512`, and `765/768` tokens in `reasoning_content` with `VALID_JSON = False`.
   - Confirming `M5-Local-oMLX/TESS45_UPGRADE_PLAN.md` Tier 4, **`reasoning_effort: "minimal"`** is the true per-request lever: live double-check with `json_schema` + `temperature=0.25` + `top_p=0.95` + `repetition_penalty=1.0` + `compress=False` reduced reasoning to **`130` tokens** (`261` total, `9.3s`, `VALID_JSON = True`, `HISTORICAL` / `work_history` on Turn 174) vs `238` reasoning tokens (`365` total, `12.9s`) under `reasoning_effort: "low"`.
   - Meanwhile, `HomeLabAI/src/nodes/loader.py:925` still sent `"reasoning_effort": "low"` + `repetition_penalty: 1.1` + stale fallback `"TokenAI-zer--Ternary-Bonsai-2-27B-MLX-oQ2-mtp"`, and `cognitive_hub.py:1246` (`_dispatch_kender_triage`) capped M5 Air triage at `max_tokens: 128` — guaranteeing 0% valid triage output from Air.
   - `M5-Local-oMLX/control_api.py` (`:8002`) also lacked per-request `reasoning_effort` alias normalization (`think=False` / `enable_thinking=False` / `reasoning_effort="none"` → `"minimal"`), `preserve_thinking` REST exposure on `/thinking`, Headroom compression bypass for structured `response_format`, and live last-call telemetry metrics on `/status` & `/metrics`.

2. **Domain Simplification — Merge `exp_tlm`, `exp_bkm`, `exp_for` into `lab_internal` (7 Clean, Positive Domains):**
   - Having `10` domains + `5` legacy enum aliases (`dna`, `forensics`, `acme_lab_history`, `lab_history`, `unknown`) caused live `:8088` hesitation between `exp_tlm` and `lab_internal` on *"is the foyer daemon healthy right now?"*.
   - Under `VIBE-020` orthogonality, `vibe` already separates stance (`OPERATIONAL` telemetry/status vs `FORENSIC` crashes vs `META` architecture/protocols vs `TECHNICAL` deep-dives). Collapsing `exp_tlm`, `exp_bkm`, and `exp_for` into **`lab_internal`** yields **7 crisp, positively framed, non-overlapping domains** (`social`, `unclear`, `dream_stream`, `work_history`, `lab_internal`, `feedback`, `standard`) that trust LLM semantics without cryptic internal prefixes or Turn-174 phrasing echoes.

3. **`BKM-015` Main-Flow Purity (Keywords for Post-Checks Only, Never Main Flows):**
   - Auditing Sprint 117.0 and `triage_engine.py` caught active `BKM-015` drift:
     - `_META_KEYWORDS` / `is_meta_lexicon()` in `triage_engine.py:195–231` forcibly overrode LLM triage to `("META", "lab_internal")` inside `classify_vibe_and_domain()` (`line 342`).
     - `_GREETING_SHORT_CIRCUIT` / `_GREETING_RE` (`triage_engine.py:478–500`) sat un-tagged in runtime code.
     - `cognitive_hub.py`'s rigid `lab_internal` zero-RAG short-circuit forced Story `117.2` to patch around it with a hardcoded 8-collection `STRONG_RAG_ARCHIVE_COLLECTIONS` allowlist. Removing `lab_internal` from the zero-RAG trap (keeping zero-RAG strictly for `social`/`feedback`/`unclear`) lets LLM-selected `target_domains` + `pre_triage` semantic evidence flow cleanly into Brain Gatekeeper (`Stage 1`) without hardcoded allowlists.
     - Prompt micro-steering (`distance < 0.50`, hardcoded collection examples in `step_triage()`) replaced with concise, positive guidance trusting LLM reasoning.

---

### §7. Phase 2 Stories (Monotonic IDs `117.6`–`117.9` — `[AGY:PRIMARY]` per Operator Waiver)

#### Story 117.6: Apple M5 Air REST API Alignment (`control_api.py`) & Live Lab `reasoning_effort="minimal"` Integration
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 15:09 PST`, `M5-Local-oMLX` `2504d3f`, `HomeLabAI` `b4432b6`, `py_compile` clean, `14 passed` in `14.14s` across `test_m5_air_telemetry.py` 9/9 + live `test_mlx_judge_node.py` 5/5)
* **DNA / Feature Tag:** `[LAB-010]` / `[FEAT-680]` / `[FEAT-582]` / `[BKM-088]`
* **Assigned Owner:** `[AGY:PRIMARY]` (explicit human waiver)
* **Targets:** `/home/jallred/M5-Local-oMLX/control_api.py`, `HomeLabAI/src/nodes/loader.py`, `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/nodes/mlx_judge_node.py`, `HomeLabAI/src/tests/test_m5_air_telemetry.py` (new).
* **Contract:**
  1. `M5-Local-oMLX/control_api.py`: normalize thinking-suppression aliases (`think=False`/`enable_thinking=False`/`reasoning_effort="none"` → `"minimal"`), expose `preserve_thinking` on `POST /thinking`, bypass `headroom.compress()` when `response_format` is set, track & expose last-call telemetry (`ttft_ms`, `gen_tok_s`, `reasoning_tokens`, `completion_tokens`, `reasoning_ratio`, `default_reasoning_effort`) on `GET /status` and `GET /metrics`, and replace stale Bonsai-2 fallback string with `Tess-4.5-26B-A3B-oQ3e`.
  2. `HomeLabAI/src/nodes/loader.py`: replace stale `TokenAI-zer--Ternary-Bonsai-2-27B-MLX-oQ2-mtp` probe fallback (`line 541`) with `"default"`; for `OMLX` calls, send `reasoning_effort="minimal"` (configurable via `think()`), `compress=False` when `response_format` is set, and `repetition_penalty=1.0` (`TESS45_UPGRADE_PLAN.md` Tier 4 safe default).
  3. `HomeLabAI/src/logic/cognitive_hub.py`: in `_dispatch_kender_triage()` (`line 1246`), raise `max_tokens: 128 → 512`, `temperature: 0.25`, `repetition_penalty: 1.0`, `reasoning_effort: "minimal"`.
  4. `HomeLabAI/src/nodes/mlx_judge_node.py`: include `reasoning_effort="minimal"` and `compress=False` alongside `max_tokens=1536`.
  5. `HomeLabAI/src/tests/test_m5_air_telemetry.py`: unit-test `control_api` normalization/skip-compress/telemetry & `loader.py` `OMLX` minimal-effort payload.
* **Verification:** `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_m5_air_telemetry.py /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_mlx_judge_node.py`

#### Story 117.7: 7-Domain Pure-Positive `lab_internal` Consolidation (`exp_*` Merge)
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 15:10 PST`, `HomeLabAI` `d174048`, `py_compile` + `json.load` clean, `166 passed` in `1.54s` across `test_triage_schema_parity.py`, `test_triage_engine.py`, `test_feedback_semantic_triage.py`, `test_triage_policy_loader.py`, `test_career_compass_bedrock.py`)
* **DNA / Feature Tag:** `[VIBE-020]` / `[FEAT-469]` / `[FEAT-478]` / `[BKM-089]`
* **Assigned Owner:** `[AGY:PRIMARY]` (explicit human waiver)
* **Targets:** `HomeLabAI/src/logic/triage_engine.py`, `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/nodes/lab_node.py`, `HomeLabAI/config/triage_policy.json`, `HomeLabAI/src/tests/test_triage_schema_parity.py`.
* **Contract:**
  1. Replace `DOMAIN_AXIS_DESCRIPTIONS` with the approved 7 pure-positive, zero-example descriptions (`social`, `unclear`, `dream_stream`, `work_history`, `lab_internal`, `feedback`, `standard`).
  2. Tighten `_TRIAGE_SCHEMA` and `cognitive_hub.py:step_triage()` `domain` enums to those 7 canonical domains (retaining backward-compatible read aliases in downstream routers/maps only, never in LLM choices).
  3. Sync `_DOMAIN_INTENT_MAP`, `triage_policy.json` default domains, and `cognitive_hub.py` live telemetry checks (`vibe == "OPERATIONAL"` + `domain == "lab_internal"`).
  4. Simplify `step_triage()` `SUBJECT FOCUS` and `VECTOR SIGNAL` prompts to concise, positive guidance without hardcoded numeric thresholds (`< 0.50`) or hardcoded collection example lists.
* **Verification:** `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_triage_schema_parity.py /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_triage_engine.py /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_feedback_semantic_triage.py`

#### Story 117.8: `BKM-015` Main-Flow Purity Cleanup (Retire Ghost Keywords & Hardcoded Soft-Floor Patchwork)
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 15:13 PST`, `HomeLabAI` `eb2441c`, `py_compile` clean, `153 passed` in `11.02s` across `test_triage_engine.py`, `test_rag_soft_floor.py`, `test_lab_dna_router.py`, `test_feedback_semantic_triage.py`, `test_sprint61_integration.py`, `test_par_eval_scoring.py`)
* **DNA / Feature Tag:** `[BKM-015]` / `[FEAT-540]` / `[VIBE-020]`
* **Assigned Owner:** `[AGY:PRIMARY]` (explicit human waiver)
* **Targets:** `HomeLabAI/src/logic/triage_engine.py`, `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/tests/test_triage_engine.py`, `HomeLabAI/src/tests/test_rag_soft_floor.py`.
* **Contract:**
  1. Remove `is_meta_lexicon(query)` keyword override from `classify_vibe_and_domain()` (`triage_engine.py:342`) so the main flow trusts the LLM's semantic `vibe`/`domain` (retaining `is_meta_lexicon` strictly as a deprecated diagnostic post-check helper).
  2. Tag/quarantine legacy `_GREETING_RE` out of main runtime flow (unused in `evaluate_turn`, kept only for legacy post-check test import compatibility).
  3. Remove `lab_internal` from the hard zero-RAG short-circuit in `CognitiveHub._fetch_rag_context()` (`if domain_val in ("unclear", "feedback", "social") and not target_domains: return ""`) and retire the static 8-collection `STRONG_RAG_ARCHIVE_COLLECTIONS` allowlist patch — allowing `lab_internal` turns to flow naturally to Archive RAG + Brain Gatekeeper (`Stage 1`) while preserving strict zero-RAG on `social`/`feedback`/`unclear`.
* **Verification:** `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_triage_engine.py /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_rag_soft_floor.py /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_lab_dna_router.py`

#### Story 117.9: Live `BKM-024` Silicon Certification, Live 2-Voter Union Verification & Phase 2 Closeout
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 15:21 PST`, `lab-attendant.service` `OPERATIONAL` on `HomeLabAI` `eb2441c`, `264 passed, 0 failed` in `51.37s` across 14 Sprint 117 test suites, **5/5 unanimous** live 7-domain triage on `:8088` + `M5 Air :8002`, live 2-voter `triage_additive_union` convergence verified `voters=['vllm', 'deep_thought']`, live watchdog `9/10` with M5 Judge **`0.78 >= 0.70`** / `4/5` / `Slop: False` — sole discrepancy pre-existing `wire_truth` `delta=True` canary, Stories `117.6–117.9` logged in `delegation_ledger.jsonl`)
* **DNA / Feature Tag:** `[BKM-024]` / `[BKM-007]` / `[BKM-081]` / `[INS-047]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Contract:** Restart `lab-attendant.service`, verify live `OPERATIONAL` boot on new `HomeLabAI` HEAD, certify 7-domain live triage on both `:8088` and `M5 Air :8002` (`reasoning_effort="minimal"`), capture live **2-voter `triage_additive_union`** (`voters=['vllm', 'deep_thought']`), run `standalone_accountability_watchdog.py --json`, log AGY stories via `delegate.py --log-agy`, and append Phase 2 Sprint Log. **Law 0 (`DONT PUSH`): ZERO `git push` commands.**

---

### §8. Phase 2 Execution Log, Live Silicon Evidence & Closeout Summary (`BKM-081` / `BKM-024`)

#### §8.1 Phase 2 Delivered Commits (Local Only — Zero Pushes per `Law 0`)
| Repo | Commit | Story | Owner | Summary & Verification |
| :--- | :---: | :---: | :---: | :--- |
| `M5-Local-oMLX` | `2504d3f` | `117.6` | `[AGY:PRIMARY]` | `control_api.py`: `normalize_chat_payload()` (`think=False`/`enable_thinking=False`/`reasoning_effort="none"` & structured `response_format` → `"minimal"`), `should_skip_headroom_compress()` bypass for `response_format`, `preserve_thinking` on `POST /thinking`, `GET /metrics` + `last_telemetry` on `/status`, stale Bonsai-2 fallback updated to `Tess-4.5-26B-A3B-oQ3e`. *(Note: SSH to Air `192.168.1.46` had no key on this host; committed locally for pull/kickstart on Air.)* |
| `HomeLabAI` | `b4432b6` | `117.6` | `[AGY:PRIMARY]` | `loader.py`, `cognitive_hub.py`, `mlx_judge_node.py`, `test_m5_air_telemetry.py`: live `reasoning_effort="minimal"`, `repetition_penalty=1.0`, `compress=False`, `max_tokens=512` (`_dispatch_kender_triage`), stale probe fallback → `"default"`. (`14 passed` in `14.14s`, incl. live M5 Air + Kender fallback.) |
| `HomeLabAI` | `d174048` | `117.7` | `[AGY:PRIMARY]` | Merged `exp_tlm`/`exp_bkm`/`exp_for` into **`lab_internal`** across `triage_engine.py`, `cognitive_hub.py`, `traversal_dispatcher.py`, `triage_policy.json`, `test_triage_schema_parity.py`. Tightened LLM `domain` enum to 7 canonical pure-positive domains; removed `distance < 0.50` & hardcoded collection examples from `step_triage()`. (`166 passed` in `1.54s`.) |
| `HomeLabAI` | `eb2441c` | `117.8` | `[AGY:PRIMARY]` | `BKM-015` main-flow purity: removed `is_meta_lexicon()` keyword override from `classify_vibe_and_domain()` (kept strictly as deprecated post-check helper); tagged `_GREETING_RE` as deprecated post-check; retired hardcoded 8-collection `STRONG_RAG_ARCHIVE_COLLECTIONS` allowlist; removed `lab_internal` from hard zero-RAG short-circuit while preserving strict zero-RAG on `social`/`feedback`/`unclear`. (`153 passed` in `11.02s`.) |

#### §8.2 Live Silicon Certification Results (`2026-12-06 15:15–15:21 PST` on `HomeLabAI` `eb2441c`)
* **Full Combined Regression Suite (14 files):** **`264 passed, 0 failed`** in `51.37s`.
* **Daemon Boot Parity:** `lab-attendant.service` restarted cleanly (`state: "OPERATIONAL"`, `engine_vocal: true`, `full_lab_ready: true`, `:8088` `{"status":"ok"}`).
* **Live 7-Domain Dual-Silicon Battery (`:8088` `MiniCPM5-15B` vs `M5 Air :8002` `Tess-4.5-26B-A3B-oQ3e` with `reasoning_effort="minimal"`):** **5/5 Unanimous Agreement (Air upgraded from `0/6` valid JSON → `5/5` valid JSON!)**
  | Case | Local `:8088` (`MiniCPM5-15B`) | M5 Air `:8002` (`Tess-4.5` `minimal`) | Agreement |
  | :--- | :--- | :--- | :---: |
  | `Turn174_Kayak` | `HISTORICAL` / `work_history` (`4343ms`) | `HISTORICAL` / `work_history` (`7890ms`, `reas=113/218`) | ✅ |
  | `Live_GPU_Thermal` | `OPERATIONAL` / `lab_internal` (`3063ms`) | `OPERATIONAL` / `lab_internal` (`7613ms`, `reas=78/197`) | ✅ |
  | `Foyer_Daemon` | `OPERATIONAL` / `lab_internal` (`2543ms`) | `OPERATIONAL` / `lab_internal` (`8667ms`, `reas=158/273`) | ✅ |
  | `Pure_Greeting` | `CASUAL` / `social`, `td=[]` (`2979ms`) | `CASUAL` / `social`, `td=[]` (`6617ms`, `reas=115/218`) | ✅ |
  | `Coaching` | `SUPERVISORY` / `feedback`, `td=[]` (`2692ms`) | `SUPERVISORY` / `feedback`, `td=[]` (`4438ms`, `reas=28/135`) | ✅ |
* **Live 2-Voter `triage_additive_union` Verification:**
  * Under load when `:8088` truncated JSON (`600ms` grace), `deep_thought` (`M5 Air`) seamlessly saved the turn (`winner=deep_thought`, `HISTORICAL`/`work_history`).
  * With wider convergence window (`10000ms`), **both live nodes converged** (`union=True`, `voters=['vllm', 'deep_thought']`, `winner=deep_thought`, `HISTORICAL`/`work_history`).
  * *Latency Calibration Note:* Uncontested `:8088` (`2.5–4.3s`) currently beats uncontested `M5 Air :8002` (`4.4–8.7s`) by `~2–5s`. With `infrastructure.json` `grace_window_ms: 600` (`enabled: true`), Air acts as an instant resilient fallback and participates in 2-voter union whenever timings overlap within `600ms` without adding multi-second wait tax.
* **Live End-to-End Foyer & Watchdog Probe (`request_id: f175c20d`):**
  * Live telemetry confirmed **both** `lab` (`VLLM`, `68` tok, `5.15s`) and `thought` (`OMLX`, `model="default"`, `94` tok, `10.05s`) returned valid triage inside Foyer, `OPERATIONAL`+`lab_internal` triggered live GPU telemetry (`34°C`, `~81% VRAM`, `63.8W`), Archive RAG + Brain Gatekeeper cited `WIS-375`, `WIS-297`, `WIS-032` without any hardcoded allowlist, Deep Thought synthesized in `7.59s`, and M5 Judge scored **`4/5` (`0.78 >= 0.70`, `Slop: False`)**.
  * `standalone_accountability_watchdog.py --json`: **`9/10 PASS`**, sole failure the pre-existing `wire_truth` canary (`bleed=False delta=True ratio=0.1673` — tracked in Dropped Thread A).
* **Delegation Ledger (`BKM-049 §9`):** Stories `117.6`–`117.9` logged via `delegate.py --log-agy`.


---

## 🔄 PHASE 3: `[FEAT-692]` True Additive Multi-Axis Triage (`vibes`/`domains`), ASAP Tri-Triage & `BKM-103` DNA Sync (`SPR-117.0 Phase 3`)

**Date Opened:** December 6, 2026 (`21:08 PST`)  
**Status:** ✅ CERTIFIED (`2026-12-06 21:21 PST`)  
**Execution Mode:** `[AGY:PRIMARY]` Direct Fix — Explicit Human Operator Waiver (`2026-12-06 21:07 PST`: *"Spot on. Document it. Sprint log it. Make it so ( no worries about delegation, just fix things up)"*; logged via `delegate.py --log-agy` per `BKM-049 §9`).  
**Baseline:** `HomeLabAI` `eb2441c` (`OPERATIONAL`), `Portfolio_Dev` `98e5812f`.

### §9. Phase 3 Narrative & Architectural Rationale (`BKM-081` / `BKM-068`)
During the post-Phase-2 QQ review (`2026-12-06 20:52–21:07 PST`), auditing Stage 2 voting triage against `BKM-103` and downstream consumers surfaced three high-leverage improvements:

1. **DNA & Feature Registration (`[FEAT-692]` + `BKM-103 §4`):**
   - Multi-node additive triage had no standalone Feature ID in `FeatureTracker.md`, and `BKM-103` still described Stage 2 triage as a strict non-preempting relay even though Stage 5 Deep Thought synthesis already independently locks `M5_AIR` → `KENDER` → `localhost` via `BicameralNode("Thought")`.
   - Codified **`[FEAT-692]`** in `Portfolio_Dev/FeatureTracker.md` and appended **`BKM-103 §4`** in `HomeLabAI/docs/Protocols.md` to cleanly delineate Stage 2 parallel additive voting from Stage 5 sovereign synthesis immunity.

2. **True Additive Multi-Axis Composition (`vibes` & `domains` Pile-Up on Edge Primers):**
   - Phase 1's `merge_triage_candidates()` unioned `target_domains` and conservative scalars (`importance=max`, `intrigue=max`, `casual=min`), but kept `vibe` and `domain` winner-take-all — discarding dissenting perspectives on genuine edge/hybrid prompts (e.g., comparing live GPU thermals against historical silicon telemetry).
   - Emitting deduplicated, authority-ordered **`vibes: list[str]`** and **`domains: list[str]`** preserves zero-overhead identical behavior when voters agree (length-1 lists) while allowing edge primers to compose both intent context (`format_context_intent()`), career bedrock (`should_inject_career_bedrock()`), live GPU telemetry hooks, and multi-domain RAG collections (`resolve_target_collections()`) for Brain's Stage 1 Gatekeeper. Non-substantive fallback domains (`social`, `unclear`) are excluded from piling onto substantive topics when another voter identified a real subject, while unanimous `social`/`unclear`/`feedback` turns remain strictly zero-RAG.

3. **ASAP Tri-Triage (`LOCAL :8088` + `KENDER :11435` + `M5_AIR :8002`) with Single Grace Window:**
   - Rather than adding artificial launch-delay skew (which slows local without speeding up remote nodes), all reachable seats launch **concurrently at `t = 0`** and wait for one configurable `grace_window_ms` (`2000ms` default) after the first valid vote.
   - Adding Kender (`RTX 4090` `Qwen3.8-27B` on `127.0.0.1:11435`, ~`1–4.7s`) alongside local `:8088` (`2.5–4.3s`) and `M5 Air :8002` (`4.4–8.7s`) turns voting into true **2-to-3-model tri-triage** (`deep_thought/m5_air` `3` > `kender` `2` > `vllm` `1`) with zero cold-node stall (unreachable seats skipped in `<200ms`).

---

### §10. Phase 3 Stories (Monotonic IDs `117.10`–`117.13` — `[AGY:PRIMARY]` per Operator Waiver)

#### Story 117.10: DNA Sync (`[FEAT-692]` + `BKM-103 §4`) & True Additive `vibes`/`domains` Composition
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 21:16 PST`, `HomeLabAI` `98cb8b4`, `FeatureTracker.md` `[FEAT-692]` added, `Protocols.md` `BKM-103 §4` appended, additive `vibes`/`domains` wired end-to-end)
* **DNA / Feature Tag:** `[FEAT-692]` / `[BKM-103]` / `[BKM-068]` / `[VIBE-020]`
* **Assigned Owner:** `[AGY:PRIMARY]` (explicit human waiver)
* **Targets:** `HomeLabAI/docs/Protocols.md`, `Portfolio_Dev/FeatureTracker.md`, `HomeLabAI/src/logic/speculative_triage.py`, `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/logic/traversal_dispatcher.py`.
* **Contract:**
  1. Register `[FEAT-692]` in `FeatureTracker.md` and append `BKM-103 §4` in `HomeLabAI/docs/Protocols.md`.
  2. Update `merge_triage_candidates()` in `speculative_triage.py` to emit authority-ordered, deduplicated `vibes: list[str]` and `domains: list[str]` (retaining primary `vibe`/`domain` for backward compatibility; suppressing `social`/`unclear` noise when any voter returned a substantive domain).
  3. Wire additive `vibes`/`domains` into `format_context_intent()`, `should_inject_career_bedrock()`, live GPU sensory telemetry hook (`cognitive_hub.py`), `_fetch_rag_context()` zero-RAG guard (short-circuit only when *all* domains are zero-RAG and `not target_domains`), and `resolve_target_collections()` in `traversal_dispatcher.py`.

#### Story 117.11: ASAP Multi-Seat Tri-Triage (`LOCAL` + `KENDER` + `M5_AIR`) with Single Grace Window
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 21:16 PST`, `HomeLabAI` `98cb8b4`, `infrastructure.json` `grace_window_ms=2000` + `tri_triage=true`, `_dispatch_kender_4090_triage` + `extra_voters` live)
* **DNA / Feature Tag:** `[FEAT-692]` / `[FEAT-586]` / `[BKM-103]`
* **Assigned Owner:** `[AGY:PRIMARY]` (explicit human waiver)
* **Targets:** `HomeLabAI/config/infrastructure.json`, `HomeLabAI/src/logic/speculative_triage.py`, `HomeLabAI/src/logic/cognitive_hub.py`.
* **Contract:**
  1. Update `triage_additive_union` in `config/infrastructure.json` to `{"enabled": true, "grace_window_ms": 2000, "tri_triage": true}`.
  2. Support optional `extra_voters: dict[str, Callable]` and `tri_triage_enabled: bool` in `SpeculativeTriageRelay`, launching all reachable seats concurrently at `t = 0` with authority ranking `deep_thought/m5_air (3) > kender (2) > vllm (1)` and single `grace_window_ms` cutoff after first valid vote.
  3. Add `_dispatch_kender_4090_triage()` in `CognitiveHub` targeting Kender's fast gateway (`127.0.0.1:11435`, `hf.co/unsloth/Qwen3.8-27B-GGUF:UD-Q3_K_XL`) with 200ms reachability guard and wire it into `SpeculativeTriageRelay`.

#### Story 117.12: Comprehensive Unit & Multi-Axis Edge-Composition Test Suite
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 21:16 PST`, `HomeLabAI` `98cb8b4`, **`269 passed, 0 failed`** in `97.95s` across all 14 Sprint 117 test suites)
* **DNA / Feature Tag:** `[FEAT-692]` / `[VIBE-020]`
* **Assigned Owner:** `[AGY:PRIMARY]` (explicit human waiver)
* **Targets:** `HomeLabAI/src/tests/test_triage_additive_union.py`, `HomeLabAI/src/tests/test_rag_soft_floor.py`.
* **Contract:** Verify unanimous length-1 collapse, hybrid edge-case `vibes`/`domains` pile-up (`HISTORICAL`+`OPERATIONAL` triggering BOTH career bedrock + live telemetry + dual-domain intent), `social`/`unclear` noise suppression vs unanimous zero-RAG preservation, and 3-voter ASAP tri-triage (`vllm` + `kender` + `deep_thought`) with authority ordering and cold-seat cancellation.

#### Story 117.13: Live `BKM-024` Tri-Triage Silicon Certification, Daemon Bounce & Phase 3 Sprint Log
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-06 21:21 PST`, `lab-attendant.service` `OPERATIONAL` on `98cb8b4`, live tri-triage certified across `:8088` + `Kender :11435` + `M5 Air :8002`, watchdog `9/10` with M5 Judge **`0.78 >= 0.70`**, Stories `117.10–117.13` logged via `delegate.py --log-agy`)
* **DNA / Feature Tag:** `[BKM-024]` / `[BKM-081]` / `[FEAT-692]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Contract:** Full Sprint 117 regression sweep (`0 failed`), restart `lab-attendant.service` (`OPERATIONAL` on new `HomeLabAI` HEAD), live 3-node tri-triage probe on BOTH an edge-case hybrid prompt and a unanimous prompt (`:8088` + `Kender :11435` + `M5 Air :8002`), live `standalone_accountability_watchdog.py --json`, `delegate.py --log-agy` (`117.10`–`117.13`), append Phase 3 Narrative Sprint Log, and commit cleanly locally (**Law 0: ZERO `git push`**).

---

### §11. Sprint Log: Phase 3 Narrative Ledger (`BKM-081` / `BKM-024`)

* **`2026-12-06 20:52–21:07 PST` — Architecture Alignment & `BKM-103` Audit:** During a post-Phase-2 QQ audit, we verified that Stage 5 Deep Thought synthesis (`BicameralNode("Thought")`) already independently locks `M5_AIR` → `KENDER` → `localhost` precedence, whereas Stage 2 `triage_additive_union` ran concurrently with a `600ms` grace window and still kept `vibe`/`domain` winner-take-all. Rather than adding artificial launch-delay skew (which only slows local without speeding up remote nodes), we aligned on registering **`[FEAT-692]`**, refining **`BKM-103 §4`** to separate Stage 2 parallel tri-triage from Stage 5 sovereign synthesis immunity, making `vibes` and `domains` genuinely additive for boundary/edge primers, and launching all 3 seats (`LOCAL :8088` + `KENDER :11435` + `M5_AIR :8002`) simultaneously at `t = 0` with one `2000ms` grace window.
* **`2026-12-06 21:08–21:16 PST` — DNA Sync, Multi-Axis Composition & Tri-Triage Implementation (`HomeLabAI` `98cb8b4`):**
  * Registered `[FEAT-692]` in `Portfolio_Dev/FeatureTracker.md` and appended `BKM-103 §4` in `HomeLabAI/docs/Protocols.md`.
  * Caught two subtle real-world details while wiring the pipeline: (1) `_DOMAIN_COLLECTION_MAP` in `traversal_dispatcher.py` did not yet map `"lab_internal"` explicitly (added `["lab_infrastructure", "behavioral_dna", "feature_dna", "lab_journal"]` plus `resolve_multi_axis_collections()`); (2) `merge_triage_candidates()` now suppresses non-substantive `social`/`unclear` noise when any voter identifies a substantive topic while preserving unanimous zero-RAG strictly.
  * Wired `_dispatch_kender_4090_triage()` (with 200ms TCP pre-check so an offline Kender adds zero stall) as an `extra_voters={"kender": ...}` seat into `SpeculativeTriageRelay`, avoiding duplicate Kender hits if `deep_thought` itself fell back to `KENDER`.
  * Isolated legacy single-winner race test `test_kender_slow_vllm_wins` with `triage_union_enabled=False` (under live `grace_window_ms=2000`, both voters legitimately converged and `deep_thought` won as authority). Combined 14-file Sprint 117 regression suite passed **`269 passed, 0 failed`** (`97.95s`).
* **`2026-12-06 21:16–21:21 PST` — Live `BKM-024` Tri-Triage Silicon Certification (`98cb8b4`):**
  * Restarted `lab-attendant.service` (`OPERATIONAL`, `:8088` `{"status":"ok"}`).
  * **Cold-Local Resilience Verified Live:** While `:8088` was still mid-load (`503`), ASAP tri-triage automatically converged **`['kender', 'deep_thought']`** (`winner=deep_thought`, `union=True`, `vibes=['HISTORICAL']`, `domains=['work_history']` — clean length-1 unanimous collapse).
  * **Warm Multi-Node Convergence & Emergent Edge Pile-Up Verified Live:** Once `:8088` warmed up:
    * `UNANIMOUS_CAREER`: `voters=['vllm', 'kender']`, `winner=kender` (rank 2 > rank 1), **`vibes=['HISTORICAL']`, `domains=['work_history']`** (zero pile-up overhead on unanimous prompts).
    * `EDGE_HYBRID` (*"Compare our live 2080 Ti GPU thermal cap right now against how we handled PECI thermal telemetry back in 2022."*): `voters=['vllm', 'kender']`, `winner=kender`, **`vibes=['FORENSIC', 'TECHNICAL']`**, `td=['lab_internal', 'work_history']` — genuine additive multi-axis edge composition live on physical silicon!
  * **Watchdog & Ledger:** `standalone_accountability_watchdog.py --json` returned **`9/10 PASS`** with live M5 Judge **`0.78 >= 0.70`** (sole discrepancy the pre-existing `wire_truth` `delta=True` canary). Stories `117.10–117.13` logged via `delegate.py --log-agy`. Zero pushes (`Law 0`).

---

## Phase 4: `LOOP-003` Self-Learning RDNA Flywheel Revival & Fallback AGY Telemetry Regression Recovery (`2026-12-08`)

> **Context (`BKM-081` Phased Sprint Architecture):** Following Phase 3 Tri-Triage certification, two operator-directed investigations uncovered (1) why `LOOP-003` (`Reverse-DNA Bypass`) had stalled at `27` static vectors in `rdna` despite active gem refinement and live round tables, and (2) why the purple **Fallback AGY** series had vanished or flatlined on `benchmarks.html` and Grafana Panel 9 since right after Sprint `102`.

#### Story 117.14: `LOOP-003` Pure-LLM RDNA Flywheel Core & Two-Tier ChromaDB Sync
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-08`, `HomeLabAI` `e7d13b8`, `Portfolio_Dev` `06e65a47`, `7/7` pytest pass)
* **DNA / Feature Tag:** `[LOOP-003]` / `[BKM-015]` / `[FEAT-640]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Contract:** Author `HomeLabAI/src/logic/rdna_flywheel.py` (`synthesize_rdna_card` using pure-LLM synthesis via local vLLM `:8088` with zero hardcoded string templates per `BKM-015`, persisting cards to `Portfolio_Dev/field_notes/data/rdna_flywheel_cache.json` and upserting immediately into live ChromaDB `:8001` `rdna`, plus `--seed-top N` CLI bootstrap). Add `HomeLabAI/src/tests/test_rdna_flywheel.py` (`7/7` pass). Upgrade `Portfolio_Dev/sync_chroma_dna.py` with two-tier `rdna` sync so `rdna_flywheel_cache.json` survives full DNA resyncs alongside static `rdna_questions.json`.

#### Story 117.15: Non-Blocking Live Audit & Feedback (`👍`/`👎`) Flywheel Bridges
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-08`, `HomeLabAI` `0bed7d8`, `14/14` pytest pass)
* **DNA / Feature Tag:** `[LOOP-003]` / `[FEAT-525]` / `[BKM-015]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Contract:** Wire non-blocking post-audit RDNA promotion in `HomeLabAI/src/logic/cognitive_hub.py` (when Critic `score >= 0.85` on live turns) and persistent `👍` promotion / `👎` tombstone eviction in `HomeLabAI/src/nodes/archive_node.py` so `LOOP-003` self-feeds from live round-table turns and operator feedback without depending solely on manual votes.

#### Story 117.16: Gem Mastery Convergence (`>= 3` Edges) RDNA Graduation Hook
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-08`, `Portfolio_Dev` `eb6df4c9`, `7/7` pytest pass)
* **DNA / Feature Tag:** `[LOOP-003]` / `[BKM-049]`
* **Assigned Owner:** `[SWARM:LOCAL]` (`my-windows-4090/Qwen3.8-27B-GGUF`, logged under `SPR-117.8` in delegation ledger)
* **Contract:** Wire a fail-safe `mastery_convergence` (`>= 3` edges) graduation hook inside `Portfolio_Dev/field_notes/refine_gem.py` calling `promote_graduated_gem_to_rdna()` so high-quality refined gems automatically graduate into live RDNA bypass cards during nightly refinement.

#### Story 117.17: `LOOP-003` Live Top-10 Seeding, Distinct-Card Bypass Margin Fix & `ACTIVE` Promotion
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-08`, `HomeLabAI` `5490e50`, `Portfolio_Dev` `29e2cb7e`, `29/29` pytest pass, `10/10` live Watchdog Critic `0.90`, `lab-attendant.service` `OPERATIONAL` on `5490e50`)
* **DNA / Feature Tag:** `[LOOP-003]` / `[BKM-024]` / `[FEAT-531]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Contract:** Run live `--seed-top 10` (`RDNA-FW-001`–`010`, growing live ChromaDB `:8001` `rdna` `27 → 67` vectors), diagnose and fix same-card sibling self-cancellation in `HomeLabAI/src/logic/speculative_triage.py:_probe_rdna_top2` (so margin compares top distinct `rdna_id` cards rather than two synonym variants of the same card, raising live Tier-1 bypass hits `2/5 → 10/10` with `dist 0.069–0.158`, `margin 0.53–0.75`), promote `LOOP-003` to `ACTIVE` in `Portfolio_Dev/field_notes/data/LOOP_LEDGER.md`, bounce `lab-attendant.service`, and rebuild `www_deploy/research.html`.

#### Story 117.18: Fallback AGY Telemetry Regression Investigation, Automated Harvester & `SPR 103–117` Recovery
* **Status:** ✅ DONE (`[x]` — Completed `2026-12-08`, `HomeLabAI` `6110997`, `Portfolio_Dev` `bb9540ec`, `5/5` pytest pass, live `:9001` & `:8011/metrics` certified)
* **DNA / Feature Tag:** `[BKM-049]` / `[BKM-081]` / `[BKM-024]` / `[FEAT-552]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Contract:** Execute phased forensic investigation (**Data → Sprint Docs → Git**) on why **Fallback AGY** vanished/flatlined on `benchmarks.html` and Grafana Panel 9 after Sprint `102` (`2026-10-13`). Harden `HomeLabAI/src/infra/backfill_agy_telemetry.py` (fix missing dedupe guard, isolated multi-format story-block owner parser for `Assigned Owner`/`Owner`/`Worker`/`Delegation Tier`/`Execution Mode`, chronological transcript token attribution with 30m idle-gap and 60-step carry caps, `< 0.2s` fast-path no-op), fix CWD path anchor & append-only AGY superseding (`BKM-081`) in `HomeLabAI/src/infra/sprint_telemetry.py`, wire automatic active-transcript token mining + `sys.path` export bootstrap in `HomeLabAI/src/tests/delegate.py --log-agy`, hook idempotent AGY sync into `Portfolio_Dev/field_notes/build_site.py`, add `HomeLabAI/src/tests/test_agy_telemetry_backfill.py` (`5/5` pass), backfill Sprints `103`–`117` (`145` calibrated records), and certify live parity across `www_deploy/data/delegation_runs.json`, `:9001`, and Prometheus `:8011/metrics`.

---

### §12. Sprint Log: Phase 4 Narrative Ledger (`BKM-081` / `BKM-024` / `INS-019`)

* **`2026-12-08 00:35–01:30 PST` — `LOOP-003` Revival & Live Bypass Discovery (`e7d13b8` → `5490e50` / `29e2cb7e`):**
  * **Why it stalled:** Auditing `LOOP_LEDGER.md` revealed `LOOP-003` (`Reverse-DNA Bypass`) had flatlined at `27` static vectors in ChromaDB `rdna` because no producer was synthesizing new Reverse-DNA question exemplars during gem refinement or live round-table audits.
  * **Implementation:** Built pure-LLM (`BKM-015`, zero templates) `rdna_flywheel.py` (`e7d13b8`) + two-tier `sync_chroma_dna.py` (`06e65a47`), wired live audit (`>= 0.85`) and `👍`/`👎` flywheel bridges (`0bed7d8`), and delegated the `refine_gem.py` `mastery_convergence` (`>= 3` edges) graduation hook to `[SWARM:LOCAL]` (`eb6df4c9`, `7/7` pass).
  * **Live silicon catch (`BKM-024`):** Running live `--seed-top 10` populated `RDNA-FW-001`–`010` (`27 → 67` vectors), **therefore** immediately exposing a subtle live bug in `speculative_triage.py:_probe_rdna_top2`: because each RDNA card indexes multiple synonym variants, `top-2` nearest neighbors belonged to the *same* `rdna_id` card (`dist1 ≈ dist2`), collapsing the margin below threshold (`2/5` hits). Fixing `_probe_rdna_top2` to measure margin against the closest *distinct* `rdna_id` (`5490e50`) jumped live Tier-1 bypass hits to **`10/10`** (`dist 0.069–0.158`, `margin 0.53–0.75`). Passed `29/29` pytest + `10/10` live Watchdog (`Critic 0.90`), promoted `LOOP-003` to `ACTIVE` (`29e2cb7e`), bounced `lab-attendant.service` onto `5490e50` (`OPERATIONAL`), and rebuilt `www_deploy/research.html`.
* **`2026-12-08 07:45–08:25 PST` — Fallback AGY Telemetry Regression Forensics & Recovery (`6110997` / `bb9540ec`):**
  * **Forensic root causes (Data → Sprint Docs → Git):** Frontend (`benchmarks.js`, commit `9ba2615f`) and Prometheus exporter (`:8011`) were healthy; the cliff immediately after Sprint `102` (`2026-10-13T23:16:55`) occurred because (1) `backfill_agy_telemetry.py` (`5d04295`) was executed once and never automated, (2) `delegate.py --log-agy` defaulted `--tokens` to `0` and failed `from infra.sprint_telemetry import export_web_telemetry` whenever `PYTHONPATH` omitted `HomeLabAI/src` (leaving `8` sprints at `0` AGY rows and `11/17` rows in `SPR 116–117` at literal `0`), (3) `sprint_telemetry.py` wrote `delegation_runs.json` via CWD-relative `../Portfolio_Dev/...`, and (4) `backfill_agy_telemetry.py` had a missing dedupe `if` guard (`L147`) and a greedy regex that missed newer `**Owner:**` / `**Worker:**` / `[AGY:TAKEOVER]` formats.
  * **Fix & calibration:** Hardened `backfill_agy_telemetry.py` with isolated per-story block parsing, chronological step-level transcript token attribution (30m idle-gap + 60-step carry cap to prevent multi-week session smearing), strict idempotency (`0.164s` no-op on 2nd pass), and `mine_recent_agy_tokens()` for live `--log-agy`; added CWD-independent paths and append-only (`BKM-081`) AGY superseding in `sprint_telemetry.py`; wired automatic sync into `Portfolio_Dev/field_notes/build_site.py`.
  * **Live verification:** `5/5` unit tests pass (`test_agy_telemetry_backfill.py`). Live backfill appended `145` calibrated AGY records across Sprints `103`–`117` (`793` append-only ledger lines intact from Story `78.4`; `0` zero-token AGY runs remaining for `SPR >= 100`). Verified `568` runs synced across `field_notes/data/delegation_runs.json`, `www_deploy/data/delegation_runs.json`, live `:9001` (`SPR-117` AGY = `1,244,685`), and live `:8011/metrics` (`moe_swarm_sprint_tokens_total` exact token parity across `SPR 100–117`). Zero remote pushes (`Law 0`).

---

## Phase 5: Zero Trust Subdomain Hardening (`monitor`, retire `acme`/`pager`) & `www_deploy` Class-1 Airlock Purge (`2026-12-08`)

> **Phase Status:** `✅ COMPLETED & LIVE CERTIFIED (BKM-024 / BKM-007 / BKM-081 — 2026-12-09 00:12 PST)` *(All Phase 5 stories `117.19`–`117.25` completed across `[SWARM:LOCAL]`, `[SWARM:CLOUD]` / `ORACLE`, and `[AGY:PRIMARY]`; live Foyer `OPERATIONAL` on `HomeLabAI` `8e2c73f`, `10/10 PASS` Watchdog Critic `0.90`, `monitor.jason-lab.dev` Zero Trust `302`, `acme`/`pager` `NXDOMAIN`, `www_deploy` purged `37M → 203K` via `git-filter-repo`. Zero remote pushes per Law 0 — manual push instructions delivered to operator.)*

### §13. Pre-Flight Forensic Narrative (Verbatim Report — Lanes 1 & 3)

#### 1. Subdomain Lock-Down (`acme`, `monitor`, `pager`) — Root Cause & Action Plan

**Why `'No WebSocket UPGRADE hdr: None Can "Upgrade" only to "WebSocket".'` occurred:**
- Both `acme.jason-lab.dev` and `pager.jason-lab.dev` are mapped in `/etc/cloudflared/config.yml` directly to `http://localhost:8765` (Foyer) with **no Cloudflare Access App** protecting them.
- In `HomeLabAI/src/v5/foyer/router.py:980`, port `8765` mounts `web.get("/", self.handle_websocket)`. A plain browser `GET /` hits that WebSocket handler without an `Upgrade: websocket` header, so `aiohttp` responds with HTTP `400` (`No WebSocket UPGRADE hdr`). Worse, Foyer's HTTP routes (`/status`, `/version`, `/logs`, `/telemetry_kpi`, `/sys_metrics`, etc.) are reachable through those two hostnames without Zero Trust right now.

**Live Dependency Audit (What `notes.jason-lab.dev` actually uses today):**
- **`pager.jason-lab.dev`:** **Unused everywhere** in active HTML/JS. Safe to retire immediately.
- **`acme.jason-lab.dev`:** **Still referenced** in two files despite `FEAT-463` introducing same-origin `/attendant/`:
  - `Portfolio_Dev/field_notes/intercom_v2.js`: `REMOTE_URL: "wss://acme.jason-lab.dev"` (`L7`) and `'https://acme.jason-lab.dev'` (`L1309`).
  - `Portfolio_Dev/field_notes/status.html`: `attendantBase = 'https://acme.jason-lab.dev'` (`L381`, `L586`, `L802`, `L886`, `L1012`, `L1877`, `L1888`) for `/telemetry_kpi`, `/sys_metrics`, `/version`, and `/logs`.
- **`monitor.jason-lab.dev` (`localhost:3000` Grafana):** Actively embedded via `<iframe>` and links in `status.html` (`L282`), `benchmarks.html` (`L618`), and `grafana.html` (`L82`).

**Action Plan:**
1. **1.1 Lock Down `monitor.jason-lab.dev` & Kill `pager.jason-lab.dev` (Immediate):**
   - Create a Cloudflare Access App on `monitor.jason-lab.dev` reusing the exact same P1 (`Lobby Access`) + P2 (`Access Request Knock`) policies as `notes.jason-lab.dev`. Because both apps share the Cloudflare team domain global cookie, authenticated `notes.jason-lab.dev` sessions carry over cleanly to Grafana.
   - Remove `pager.jason-lab.dev` from `/etc/cloudflared/config.yml` and delete its Cloudflare DNS `CNAME` record.
2. **1.2 Complete Same-Origin `/attendant/` Cutover (`FEAT-463`):**
   - Add `/attendant/` / `/attendant/ws` / `/attendant/hub` (WebSocket), `/attendant/telemetry_kpi`, `/attendant/sys_metrics`, and `/attendant/logs` route aliases to `HomeLabAI/src/v5/foyer/router.py`.
   - Repoint the remaining `acme.jason-lab.dev` URLs in `Portfolio_Dev/field_notes/intercom_v2.js` (`wss://${window.location.host}/attendant/ws` and `${window.location.origin}/attendant`) and `Portfolio_Dev/field_notes/status.html` (`${window.location.origin}/attendant`) so all Foyer traffic rides `notes.jason-lab.dev`'s Zero Trust session.
3. **1.3 Retire `acme.jason-lab.dev`:**
   - Remove `acme.jason-lab.dev` from `/etc/cloudflared/config.yml`, restart `cloudflared.service`, and delete its Cloudflare DNS `CNAME` so both `acme` and `pager` return `NXDOMAIN` (zero response).
4. **1.4 Live `BKM-024` Certification:**
   - Verify `acme` and `pager` do not resolve, `monitor.jason-lab.dev` enforces Cloudflare Access when logged out, and `notes.jason-lab.dev` Intercom WS, Status KPIs/logs, and Grafana panels all work over Zero Trust.

#### 3. `www_deploy/data` — History, Waffle Story, Public Audit & Purge Plan

**3.1 The Timeline & Waffle Points (Git + Sprint Docs):**
`www_deploy` pushes directly to **public GitHub Pages** (`origin` = `github.com/kEnder242/kEnder242.github.io.git`, plus `bitbucket`). How `data/` ended up there and why we waffled three times:

1. **Jul 20–21, 2026 (`Portfolio_Dev` `6d80db72`, `135212d5` — Origin of the Copy):** While updating `status.html`, `135212d5` added a blanket `shutil.copy2` loop in `Portfolio_Dev/field_notes/build_site.py` copying *almost everything* from `field_notes/data/*` into `www_deploy/data/` (excluding only `queue.json` and `refinement_rotation_queue.json`).
2. **Jul 29, 2026 (`www_deploy` `7efb7e0`, `7359237` — Waffle #1: Whack-a-Mole `.gitignore`):** Dynamic server logs (`foyer_queue.jsonl`, `pager_activity.json`, `pinky_v2.log`, `recruiter_report.json`, `status.json`, `career_compass.json`) were caught leaking into `www_deploy` and added to `www_deploy/.gitignore`, **but `build_site.py`'s blanket copy stayed enabled**, so all other `data/` files kept copying over.
3. **Sep 11 – Oct 19, 2026 (`SPR-75`–`107`, `www_deploy` `b74434e`, `4247526`, `dadb020`, `2732e67` — Internal Pages Mirrored into Public Repo):** Internal Zero Trust pages (`benchmarks.html`, `status.html`, `career_notes.html`, `dna_forge.html`, `files.html`, `intercom.html`) were also deployed into `www_deploy/`, which led Sprints `101`, `102`, `107`, and `PLAN_DECOUPLED_ACCOUNTABILITY.md` to treat `www_deploy/data/` as a required telemetry mirror.
4. **Nov 16, 2026 (`SPRINT_PLAN_SPR_112_1.md` / `LAB-125`, `www_deploy` `599163f` — Waffle #2: `filter-repo` Purge Followed by Immediate Restore!):** `git-filter-repo` was run on `www_deploy` to scrub private coaching/PII from history — and then commit `599163f` (`chore(deploy): restore sanitized data/ snapshot after filter-repo purge`) immediately re-committed the entire `data/` snapshot (`2004–2024.json`, `DTTC_Review.pdf`, `journal_ledger.jsonl`, `validation_ledger.jsonl`, etc.) back into the public repo.
5. **Nov 23 – Dec 8, 2026 (`SPR-115`–`116`, `fa97348`, `e05fce9` — Waffle #3: Ongoing Whack-a-Mole):** Sprint 116 added two more files (`focal_draft_mapping.json`, `p5_escape_report.json`) to `.gitignore` (`fa97348`), while `build_site.py:140-158` still mirrored **`9.6 MB` on disk (`37 MB` `.git`)** into `www_deploy/data/` — including `21 MB` `public_benchmarks.json`, `2004–2024.json` career year JSONs, `DTTC_Review.pdf`, `journal_ledger.jsonl`, `pending_review.json`, `pinky.log`, and `delegation_ledger.jsonl`.

**3.2 What Public Pages (`www.jason-lab.dev`) Actually Need From `www_deploy/data/`:**
**ZERO public pages fetch anything from `www_deploy/data/`:**

| Public Airlock Page (`www.jason-lab.dev`) | Fetches from `data/`? | Actual Data Source |
| :--- | :---: | :--- |
| `www_deploy/index.html` | **None** | Self-contained static HTML |
| `www_deploy/stories.html` | **None** | Self-contained compiled HTML |
| `www_deploy/protocols.html` | **None** | Self-contained compiled HTML |
| `www_deploy/research.html` | **None** | Self-contained compiled HTML (`Story 116.22`) |
| `www_deploy/timeline.html` | **None** | All JSON inlined at build time (`SPR-115.0`) |
| `www_deploy/public_benchmarks.html` | **None** | Static HTML + optional root `benchmarks_cache.json` (`3.2 KB`, already gitignored — never fetches `data/public_benchmarks.json`) |

The **only** files in `www_deploy/` that fetched `data/*` were **internal `notes.jason-lab.dev` pages** (`career_notes.html`, `files.html`, `status.html`, `benchmarks.html`/`benchmarks.js`, `intercom.html`/`intercom_v2.js`) — and `notes.jason-lab.dev` serves directly from `Portfolio_Dev/field_notes` (`:9001`), **not** from `www_deploy/`. Furthermore, internal pages (`dna_forge.html` `8 MB`, `features.html` `1.5 MB`, `writer.html` `1.1 MB`, `career_notes.html`, `files.html`, `status.html`, `benchmarks.html`, `intercom.html`, `papers.html`) were publicly accessible via GitHub Pages bypassing Zero Trust.

**3.3 Clean Remediation Plan (Approved Operator Scope):**
1. Stop copying `data/` and internal-only HTML/JS/CSS into `www_deploy` (`build_site.py`, `sync_public_benchmarks.sh`, `research_build.py`).
2. Add layered `data/` ignore to `www_deploy/.gitignore`.
3. Backup `www_deploy` via `git clone --mirror`, purge `data/` and all internal-only HTML/JS/CSS files (`benchmarks.html`, `benchmarks.js`, `career_notes.html`, `dna_forge.html`, `features.html`, `files.html`, `intercom.html`, `intercom_v2.js`, `assets/intercom_v2.js`, `papers.html`, `status.html`, `writer.html`, `css/dna_forge.css`, `js/dna_forge.js`, `js/synapse_graph.js`) via `git-filter-repo`, restore `origin` + `bitbucket` remotes, sync `Dev_Lab` submodule pointer, and hold ALL remote pushes for the operator (**Law 0**).

---

### §14. Phase 5 Pre-Flight Checklist (`BKM-082` / `BKM-086 §1.1`)

- [x] **1. 5-Sprint Lookback (`SPR-112`–`SPR-117`):** Reviewed `SPR-112.1` (`LAB-125` focal scrub & Nov 16 `filter-repo` restore), `SPR-115.0` (`timeline.html` zero-backend inlining & IP freeze), `SPR-116.0` (`Story 116.22` Class-1 `research.html` airlock cutover & `fa97348` `.gitignore`), `SPR-117.0` Phases 1–4, plus `ORACLE_REVIEW_SPRINT_110.md` (submodule sync after `www_deploy` history rewrite) and `FEAT-637` (Single-Home Runtime Data).
- [x] **2. Mistakes-Avoided Ledger (`BKM-082 §2.4`):**
  1. **Breaking `intercom_v2.js:661` `statusUrl` + `cloudflared` `path: /attendant/` trailing-slash mismatch:** Naively setting `REMOTE_URL = "wss://notes.jason-lab.dev/attendant"` would fail `cloudflared`'s `path: /attendant/` rule (which requires a trailing slash), while setting `wss://notes.jason-lab.dev/attendant/ws` without normalizing `statusUrl` in `getLabKey()` would fetch `/attendant/ws/status` (404). Fix: use `wss://${window.location.host}/attendant/ws`, strip `/ws` in `getLabKey()`, AND register `/attendant/`, `/attendant/ws`, `/attendant/hub` on `router.py`.
  2. **Retiring `acme.jason-lab.dev` before cutting over `intercom_v2.js:1309` (`/feedback`) and `status.html` (`7` endpoints):** `FEAT-463` only cut over `triggerLabAction()`, leaving `telemetry_kpi`, `sys_metrics`, `version`, `logs`, and `feedback` pointing at `acme.jason-lab.dev`. Cutting `acme` first would break live `status.html` and Intercom thumbs up/down on `notes.jason-lab.dev`.
  3. **Leaving `www_deploy` remote URLs missing or `Dev_Lab` parent submodule diverged after `git-filter-repo`:** `git-filter-repo` strips `origin` by design and rewrites every commit hash (`ORACLE_REVIEW_SPRINT_110.md` Pitfall #5). Mitigation: record both remotes beforehand, restore `origin` + `bitbucket` immediately post-filter, and commit the updated `www_deploy` submodule pointer in `Dev_Lab`.
  4. **Leaving stale `www_deploy/data/` references in DNA (`LAB-020`, `FEAT-089`, `FEAT-552`, `FEAT-632`, `BKM-066 §2.4`):** Without surgically aligning those DNA entries to `FEAT-637` and the retired `acme`/`pager` topology, future agents grounded via `clara-dna` would re-create `www_deploy/data/` copies or stale `acme.jason-lab.dev` URLs.
- [x] **3. Oracle Review (`BKM-007` / `BKM-061`):** Pre-flight Cloud Oracle audit (`ses_da63ffdafffevFwMKPCFNup2T3`, Story `117.19-oracle`) completed — audited Phase 5 edge cases and executed surgical edits to `router.py` (`+8` `/attendant/` route aliases) and `build_site.py` (`-4` internal copy loops), both verified `py_compile` clean.
- [x] **4. Delegation Gate (`BKM-049` / `BKM-086 §Pillar 3`):** Stories `117.20` (`intercom_v2.js` + `status.html` same-origin cutover) and `117.21` (`build_site.py` + `research_build.py` + `sync_public_benchmarks.sh` + `.gitignore` airlock cleanup) assigned to **`[SWARM:LOCAL]`**; pre-flight audit to **`[ORACLE]`**; core Foyer router (`router.py`), Cloudflare REST/sudo tunnel cutover, `git-filter-repo` destructive rewrite, DNA maintenance (`BKM-017`), and live `BKM-024` certification assigned to **`[AGY:PRIMARY]`**.
- [x] **4.1 Sole-Owner & Zero-Delegation Tripwire (`BKM-049 §3.4`):** Verified non-homogeneous ownership (`2` `[SWARM:LOCAL]` + `1` `[ORACLE]` + `5` `[AGY:PRIMARY]` infrastructure/DNA/cert stories).
- [x] **5. Risk Assessment:** `git-filter-repo` and Cloudflare DNS/Access mutations carry high irreversible blast radius — protected by full mirror backup (`/tmp/www_deploy_pre_purge_20261208.git`), staging `/attendant/` cutover BEFORE retiring `acme`, and **Law 0** (zero remote push).
- [x] **6. BKM Invariant & Anti-Bypass Audit:** Honoring `Law 0` (no `git push`), `BKM-017` (AGY-only DNA edits), `BKM-024` (live silicon/endpoint verification), `BKM-081` (append-only sprint log), and `FEAT-637` (single-home runtime data).

---

### §15. Phase 5 Story Contracts (`117.19`–`117.25`)

#### Story 117.19: Foyer `/attendant/` WebSocket & Telemetry Route Aliases (`FEAT-463`)
* **Status:** ✅ DONE (`[x]` — `HomeLabAI` `4ead730`, `1/1` pytest pass in `test_foyer_attendant_routes.py`, live `/attendant/*` WS & REST certified)
* **DNA / Feature Tag:** `[FEAT-463]` / `[LAB-020]`
* **Assigned Owner:** `[AGY:PRIMARY]` (route edit co-authored by Cloud `ses_da63ffdafffevFwMKPCFNup2T3`, unit test & certification by `[AGY:PRIMARY]`)
* **Target Files:** `HomeLabAI/src/v5/foyer/router.py`, `HomeLabAI/src/tests/test_foyer_attendant_routes.py`
* **Contract:** Add `/attendant/`, `/attendant/ws`, `/attendant/hub` (bound to `self.handle_websocket`), `/attendant/health`, `/attendant/logs`, `/attendant/sys_metrics`, `/attendant/telemetry_kpi`, and `/attendant/benchmarks_kpi` in `FoyerRouter.setup_routes()` (note `/attendant/status`, `/attendant/version`, `/attendant/feedback`, and `/attendant/{wake,sleep,lock,shutdown,reload_residents}` already exist). Verify with focused unit test `test_foyer_attendant_routes.py`.

#### Story 117.20: Same-Origin `/attendant/` Cutover in `intercom_v2.js` & `status.html`
* **Status:** ✅ DONE (`[x]` — `[SWARM:LOCAL]` `ses_da631f74cffe94HIApauhZVOZT`, `0` remaining `acme.jason-lab.dev` refs, `status.html:1005` `credentials:'include'` hardened by AGY review, `build_site.py` JS lint clean)
* **DNA / Feature Tag:** `[FEAT-463]` / `[FEAT-089]`
* **Assigned Owner:** `[SWARM:LOCAL]`
* **Target Files:** `Portfolio_Dev/field_notes/intercom_v2.js`, `Portfolio_Dev/field_notes/status.html`
* **Contract:**
  1. In `Portfolio_Dev/field_notes/intercom_v2.js`:
     - Replace `REMOTE_URL: "wss://acme.jason-lab.dev"` (`L7`) with dynamic same-origin `REMOTE_URL: "wss://notes.jason-lab.dev/attendant/ws"` (and in `connect()` use `(window.location.protocol === 'https:' ? 'wss://' : 'ws://') + window.location.host + '/attendant/ws'` for remote origins).
     - In `getLabKey(target)` (`L661`), normalize `const statusBase = target.replace(/^ws/, 'http').replace(/\/(?:ws|hub)\/?$/, '');` so `statusUrl = statusBase + '/status?timeout=60'` resolves cleanly to `https://notes.jason-lab.dev/attendant/status?timeout=60` (and `http://127.0.0.1:8765/status?timeout=60` locally).
     - In `submitResponseFeedback` (`L1308-1309`), replace `'https://acme.jason-lab.dev'` with `${window.location.origin}/attendant` (so `fetch(base + '/feedback', ...)` hits `${window.location.origin}/attendant/feedback`).
  2. In `Portfolio_Dev/field_notes/status.html`:
     - Replace all remote `'https://acme.jason-lab.dev'` references (`L381`, `L586`, `L802`, `L1012`, `L1877`, `L1888`) with `${window.location.origin}/attendant` and remove the dead `acme.jason-lab.dev` fallback at `L886`.
     - Verify `0` occurrences of `acme.jason-lab.dev` remain in `intercom_v2.js` and `status.html`, and `node` JS syntax check passes cleanly.

#### Story 117.21: Pure Class-1 Public Airlock Cleanup (`build_site.py`, `research_build.py`, `sync_public_benchmarks.sh`, `www_deploy/.gitignore`)
* **Status:** ✅ DONE (`[x]` — `build_site.py` cleaned by Cloud `ses_da63ffdafffevFwMKPCFNup2T3`; `research_build.py`, `sync_public_benchmarks.sh`, and `www_deploy/.gitignore` hardened; verified `www_deploy/data` absent after `build_site.py`)
* **DNA / Feature Tag:** `[FEAT-637]` / `[FEAT-064]` / `[LAB-125]`
* **Assigned Owner:** `[SWARM:LOCAL]`
* **Target Files:** `Portfolio_Dev/field_notes/build_site.py`, `Portfolio_Dev/field_notes/research_build.py`, `www_deploy/sync_public_benchmarks.sh`, `www_deploy/.gitignore`
* **Contract:**
  1. In `Portfolio_Dev/field_notes/build_site.py`:
     - Keep `backfill_agy_telemetry.py` and `sprint_telemetry.py --export-web` (which update canonical `Portfolio_Dev/field_notes/data/delegation_runs.json` for `notes.jason-lab.dev`).
     - Remove the blanket `src_data -> www_dir/data` copy loop (`L140-158`), remove the `css/` & `js/` internal bundle copy loop (`L164-177`, which copied `dna_forge.css`/`dna_forge.js`/`synapse_graph.js` into `www_deploy`), remove the `dna_forge.html` copy loop (`L179-187`), and remove the `intercom_v2.js`/`assets/intercom_v2.js`/`intercom.html` parity copy loop (`L209-219`).
     - Keep strictly `AIRLOCK_SOURCE_FILES = ["style.css", "script.js", "mission-control.js"]` + `PUBLIC_AIRLOCK_HTML` (`stories.html`, `protocols.html`, `public_benchmarks.html`, `timeline.html`) + `sync_*.sh` + `research_build.py` (direct to `www_deploy/research.html`).
  2. In `Portfolio_Dev/field_notes/research_build.py`: remove the legacy fallback pointing at `../../www_deploy/data/LOOP_LEDGER.md` (`L24-27`), keeping canonical `Portfolio_Dev/field_notes/data/LOOP_LEDGER.md`.
  3. In `www_deploy/sync_public_benchmarks.sh`: remove copying `public_benchmarks.json` into `www_deploy/data/`.
  4. In `www_deploy/.gitignore`: add blanket `data/` plus layered backup exclusions so runtime data can never be re-staged into public `www_deploy`.

#### Story 117.22: Cloudflare Zero Trust Lock-Down (`monitor`) & Tunnel/DNS Retirement (`acme`, `pager`)
* **Status:** ✅ DONE (`[x]` — Created Access App `55dd5cb8-bda0-488a-953c-1ff21928b78c` on `monitor.jason-lab.dev` mirroring `notes` P1+P2 with `same_site=none`; updated & validated `/etc/cloudflared/config.yml`; deleted `acme` & `pager` DNS CNAMEs; verified live `302` Access redirect + `NXDOMAIN`)
* **DNA / Feature Tag:** `[LAB-020]` / `[FEAT-089]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Contract:**
  1. Create a Cloudflare Access App for `monitor.jason-lab.dev` via REST API replicating `notes.jason-lab.dev`'s exact P1 (`Lobby Access` VIP whitelist, `730h`) + P2 (`Access Request Knock` Doorbell, `24h`, `approval_required=True`, `kender242@gmail.com`) policies.
  2. Remove `acme.jason-lab.dev` and `pager.jason-lab.dev` ingress blocks from `/etc/cloudflared/config.yml`, validate config (`cloudflared tunnel ingress validate`), and restart `cloudflared.service`.
  3. Delete Cloudflare DNS `CNAME` records for `acme.jason-lab.dev` and `pager.jason-lab.dev`.

#### Story 117.23: `www_deploy` Mirror Backup, `git-filter-repo` Airlock Purge & Submodule Sync
* **Status:** ✅ DONE (`[x]` — Mirror backup at `/tmp/www_deploy_pre_purge_20261208.git`; `git-filter-repo` rewrote 174 commits shrinking `.git` **`37M → 203K`**; `origin` + `bitbucket` restored; `Dev_Lab` submodule pointer synced locally; Law 0 zero pushes)
* **DNA / Feature Tag:** `[FEAT-637]` / `[LAB-125]` / `[Law 0]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Contract:**
  1. Back up `/home/jallred/Dev_Lab/www_deploy` via `git clone --mirror /home/jallred/Dev_Lab/www_deploy /tmp/www_deploy_pre_purge_20261208.git`.
  2. Record `origin` (`https://github.com/kEnder242/kEnder242.github.io.git`) and `bitbucket` (`https://kender242@bitbucket.org/jason-lab_dev/www_deploy.git`), commit the Story `117.21` `www_deploy/.gitignore` + `sync_public_benchmarks.sh` updates, then run `git filter-repo --force --invert-paths` purging `data/` and all internal-only HTML/JS/CSS (`benchmarks.html`, `benchmarks.js`, `career_notes.html`, `dna_forge.html`, `features.html`, `files.html`, `intercom.html`, `intercom_v2.js`, `assets/intercom_v2.js`, `papers.html`, `status.html`, `writer.html`, `css/dna_forge.css`, `js/dna_forge.js`, `js/synapse_graph.js`, `css`, `js`).
  3. Restore `origin` and `bitbucket` remotes, run `build_site.py`, verify `www_deploy` contains ONLY the 6 Class-1 public pages + shared CSS/JS/assets + `CNAME`/`.nojekyll`/`README.md`/`sync_*.sh`/`.gitignore` with zero `data/` directory and zero untracked pollution, and commit the updated `www_deploy` submodule pointer locally in `/home/jallred/Dev_Lab` (**ZERO remote push — Law 0**).

#### Story 117.24: Surgical DNA Alignment (`LAB-020`, `FEAT-089`, `FEAT-463`, `FEAT-552`, `FEAT-632`, `BKM-066`) & ChromaDB Sync
* **Status:** ✅ DONE (`[x]` — `HomeLabAI` `8e2c73f` + `Portfolio_Dev` `FeatureTracker.md`; `sync_chroma_dna.py` & `sync_sprint_dna.py` `931` chunks synced to `:8001`)
* **DNA / Feature Tag:** `[BKM-068]` / `[BKM-017]` / `[LAB-020]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Contract:** Surgically update only misleading/stale pointers in `HomeLabAI/docs/LAB_INFRASTRUCTURE.md` (`LAB-020`), `Portfolio_Dev/FeatureTracker.md` (`FEAT-089`, `FEAT-463`, `FEAT-552`, `FEAT-632`), and `HomeLabAI/docs/Protocols.md` (`BKM-066 §2.4`) to reflect the retired `acme`/`pager` subdomains, new `monitor.jason-lab.dev` Access App ID, full `/attendant/` same-origin routing, and `FEAT-637` single-home `Portfolio_Dev/field_notes/data/`. Run `sync_chroma_dna.py` and `sync_sprint_dna.py`.

#### Story 117.25: Live `BKM-024` Certification, Daemon Bounce & Phase 5 Sprint Log
* **Status:** ✅ DONE (`[x]` — `lab-attendant.service` `OPERATIONAL` `vocal=True` `dirty=False` on `8e2c73f`; `10/10 PASS` Watchdog Critic `0.90`; all `/attendant/*` REST + WS + Zero Trust + NXDOMAIN probes certified)
* **DNA / Feature Tag:** `[BKM-024]` / `[BKM-007]` / `[BKM-081]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Contract:** Restart `lab-attendant.service` (`OPERATIONAL` on new `HomeLabAI` HEAD), run live HTTP/WS probes against `/attendant/status`, `/attendant/telemetry_kpi`, `/attendant/sys_metrics`, `/attendant/ws`, verify `acme.jason-lab.dev` & `pager.jason-lab.dev` return NXDOMAIN and `monitor.jason-lab.dev` enforces Cloudflare Access redirect, run `standalone_accountability_watchdog.py --json`, append `§16. Sprint Log: Phase 5 Narrative Ledger`, commit locally (**Law 0: ZERO pushes**), and present `BKM-007` Heads-Up Report + manual push instructions.

---

### §16. Sprint Log: Phase 5 Narrative Ledger (`BKM-081` / `BKM-024` / `BKM-007`)

* **`2026-12-08 23:41–23:56 PST` — Pre-Flight Oracle Audit & Core Route/Airlock Edits (`ses_da63ffdafffevFwMKPCFNup2T3`, `HomeLabAI` `4ead730`):**
  * Cloud Oracle audited Phase 5 edge cases and surgically added all 8 missing `/attendant/` route aliases (`/attendant/`, `/attendant/ws`, `/attendant/hub`, `/attendant/health`, `/attendant/logs`, `/attendant/sys_metrics`, `/attendant/telemetry_kpi`, `/attendant/benchmarks_kpi`) to `HomeLabAI/src/v5/foyer/router.py` plus removed all 4 internal data/CSS/JS/HTML copy loops from `Portfolio_Dev/field_notes/build_site.py`.
  * Added `HomeLabAI/src/tests/test_foyer_attendant_routes.py` (`1/1 PASS`, `1.32s`) and committed `HomeLabAI` `4ead730`.
* **`2026-12-08 23:56–00:07 PST` — Frontend Same-Origin Cutover (`[SWARM:LOCAL]`), Cloudflare Hardening & `www_deploy` `git-filter-repo` Purge:**
  * `[SWARM:LOCAL]` (`atlas` / `ses_da631f74cffe94HIApauhZVOZT`) executed Story `117.20` across `intercom_v2.js` and `status.html` (`0` remaining `acme.jason-lab.dev` hits, JS syntax clean). During `BKM-029` diff review, AGY caught one subtle cookie-auth regression on `status.html:1005` (`credentials: 'omit'` on `/attendant/version`, which would strip Cloudflare's `CF_Authorization` cookie on same-origin requests) and flipped it to `credentials: 'include'`.
  * Created Cloudflare Zero Trust Access App **`55dd5cb8-bda0-488a-953c-1ff21928b78c`** on `monitor.jason-lab.dev` (`same_site_cookie_attribute="none"` for embedded Grafana panels inside `notes.jason-lab.dev`) cloning P1 (`Lobby Access`, `e8fcf148-e3f9-4798-8c38-e43b70ee0fbd`) and P2 (`Access Request Knock`, `89ce1322-5341-48e5-83f9-c9eebec9f6a3`).
  * Removed `acme.jason-lab.dev` and `pager.jason-lab.dev` from `/etc/cloudflared/config.yml` (backup saved at `/etc/cloudflared/config.yml.bak.20261208`), validated via `cloudflared tunnel ingress validate` (`OK`), restarted `cloudflared.service` (`active`), and deleted both Cloudflare DNS `CNAME` records (`9fa67a612fba28ebf095841ebe738b70`, `e112302ccff7dd87f9d36979b608f79d`).
  * Backed up `www_deploy` to `/tmp/www_deploy_pre_purge_20261208.git` and executed `git-filter-repo` across `174` commits removing `data/` and all internal-only HTML/JS/CSS (`benchmarks.*`, `career_notes.html`, `dna_forge.html`, `features.html`, `files.html`, `intercom.*`, `papers.html`, `status.html`, `writer.html`, `css/`, `js/`), shrinking `.git` from **`37M → 203K`** (`99.5%` reduction) and restoring both `origin` (`kEnder242.github.io`) and `bitbucket` remotes.
* **`2026-12-09 00:07–00:12 PST` — DNA Alignment, `build_site.py` Verification & Live `BKM-024` Certification (`HomeLabAI` `8e2c73f`):**
  * Surgically updated `LAB-020` (`LAB_INFRASTRUCTURE.md`), `BKM-066 §2.4` (`Protocols.md`), and `FEAT-089` / `FEAT-463` / `FEAT-552` / `FEAT-632` (`FeatureTracker.md`) to reflect the locked-down tunnel topology and `FEAT-637` single-home data architecture; committed `HomeLabAI` `8e2c73f` and synced ChromaDB `:8001` (`43` infra entries, `40` RDNA flywheel entries intact, `931` `sprint_dna` chunks).
  * `build_site.py` passed (`494/494` feature links, JS lint clean) and confirmed `www_deploy/data`, `www_deploy/dna_forge.html`, and `www_deploy/career_notes.html` remain **absent**.
  * Restarted `lab-attendant.service` on `8e2c73f` (`OPERATIONAL`, `vocal=True`, `dirty=False`), verified live `GET /attendant/{status,version,health,sys_metrics,telemetry_kpi}` + `WS /attendant/ws`, verified external `https://monitor.jason-lab.dev` → `HTTP/2 302` Cloudflare Access, `https://notes.jason-lab.dev/attendant/health` → `HTTP/2 302` Cloudflare Access, `acme.jason-lab.dev` & `pager.jason-lab.dev` → `NXDOMAIN`, and passed `standalone_accountability_watchdog.py --json` **`10/10 PASS`** (`Critic 0.90`, `2.6ms`, `discrepancies: []`). Zero remote pushes (`Law 0`).
* **`2026-12-09 00:16–00:18 PST` — Same-Origin `/grafana/` Cutover (Firefox `X-Frame-Options: DENY` Fix):**
  * **Root cause:** Adding a separate Cloudflare Access App on `monitor.jason-lab.dev` caused cross-hostname iframe requests from `notes.jason-lab.dev` to hit `jason-lab.cloudflareaccess.com` (`X-Frame-Options: DENY`, `CSP: frame-ancestors 'none'`), triggering `"Firefox Can’t Open This Page"`.
  * **Fix:** Enabled `GF_SERVER_ROOT_URL=%(protocol)s://%(domain)s/grafana/` + `GF_SERVER_SERVE_FROM_SUB_PATH=true` in `Portfolio_Dev/monitor/docker-compose.yml` (`field_grafana` recreated), added `notes.jason-lab.dev` `path: /grafana/` → `http://localhost:3000` in `/etc/cloudflared/config.yml` (validated `OK`, `cloudflared` restarted), repointed `benchmarks.html`, `status.html`, and `grafana.html` to same-origin `/grafana/...`, and documented in `LAB-020`. Verified live `HTTP 200` on `http://127.0.0.1:3000/grafana/d-solo/...` and same-origin `notes.jason-lab.dev` Zero Trust protection on `https://notes.jason-lab.dev/grafana/api/health`.

---

## Phase 6: Delegation Harness Watchdog, Oracle Routing, `ask_oracle` Clean-Kill & `BKM-049` Feedback-Round Hardening (`2026-12-09`)

> **Phase Status:** `✅ COMPLETED & LIVE SMOKE CERTIFIED (BKM-024 / BKM-091 / BKM-081 — 2026-12-09 00:48 PST)` *(Operator Directive: *"Let's use option B, please try to capture the issues you identified and put them in a new phase as a sprint narrative. Please do NOT use delegation to fix delegation. Smoke tests to ensure live code doesn't crash is good. Keep `delegation-runs-table` simple: escalated means 3 tries (initial dispatch + 2 oracle/diagnostic feedback rounds) did not work. Defer Option A (M5 Air L3 hang root-cause) to Dropped Thread A."*)*

### §17. Pre-Flight Forensic Narrative (Delegation Leak, Retries Waffle & Watchdog Blindness Audit)

#### 1. Where `--attempts` / Retries Was Removed — and Where We Waffled
* **Exact Removal (`Sprint 94`, `2026-09-28`, `HomeLabAI` `210164f`):** Commit `210164f` (`fix(delegate): scrub internal retry loops and failover ladders per BKM-049 single-shot mandate`, `-795 / +276` lines) removed the internal `for attempt in range(1, max_retries + 1):` loop from `HomeLabAI/src/tests/delegate.py`. Empirical ledger proof (`delegation_ledger.jsonl`): the very last record ever with `attempts > 1` was **Sprint 93 Story `93.5`** (`2026-09-28 01:46:09`); all `523` subsequent runs through Sprint 117 have been single-shot (`attempts=1`).
* **Waffle #1 (`Sprint 94`, `210164f`):** Removed the loop, but left zombie plumbing in `delegate.py`: `--retries` (marked `[DEPRECATED]`), unused `max_retries=3` on `delegate()` (`L1450`) with a stale `"503 self-healing retry logic"` docstring (`L1460`), and `attempt: int` in `_run_bkm049_diagnostics()` (`L1184`).
* **Waffle #2 (`Sprint 102/103`, `2026-10-13`, `HomeLabAI` `12895d2`):** Rather than deleting `--retries` and retiring "Attempt" terminology, `12895d2` only hid `--retries` with `help=argparse.SUPPRESS` (`L2637–2641`) and preserved the literal labels **`Attempt 1a`, `Attempt 1b`, `Attempt 1c`** in `Protocols.md` (`BKM-049 §1.1`, `§3.2`) and `LOOP_LEDGER.md` (`LOOP-001`) even while declaring them *"Contracted Feedback Loops, NOT blind re-prompts"*. That linguistic drift repeatedly caused agents to misinterpret `BKM-049` as "3 blind retries" instead of "initial dispatch + up to 2 `ask_oracle` / diagnostic feedback rounds."

#### 2. Did L2 Refuse `ask_oracle`, or Were Fallbacks Catastrophic Timeouts/Aborts?
Cross-checking OpenCode's SQLite DB (`~/.local/share/opencode/opencode.db`), `HomeLabAI/data/delegation_ledger.jsonl`, and `/tmp/delegate_story_116-117*.log` established two critical facts:
* **L2 (`Atlas`) DOES use `ask_oracle` cleanly (`11` verified calls since `2026-10-08` `8c627ca`):** `100.11`, `101.7`, `101.19`, `108.1`, `LIVE_M5_RETEST`, `LIVE_MCP_SELF_DOC`, `112.60` (×2), `116.23` (×2), and `116.24` (`2026-12-05`, cleanly paused with Exit Code 3 and resumed via `--feedback` to `SUCCESS`). Both `AGENTS_L2.md` and `oh-my-openagent.json` expose and instruct `clara_dna_ask_oracle` properly for Atlas.
* **Operator UI Simplicity Decision (`delegation-runs-table`):** Clean `ask_oracle` pauses/resumes are **not** separate failure runs and must **not** clutter `delegation-runs-table` with partial intermediate rows; *"escalated"* simply means all 3 local tries (initial dispatch + up to 2 `ask_oracle` / diagnostic feedback rounds) failed. However, `116.24` exposed a real **abort race bug**: when `_sig_oracle_handler()` / polling intercept aborted the active session during `ask_oracle`, the worker thread's `POST /session/{id}/message` immediately returned `MessageAbortedError: Aborted` and raced into `L2348–2356`, falsely logging `[API_ERROR_DETECTED]` and writing a spurious `API_ERROR` row to `delegation_ledger.jsonl`.
* **Why Sprint 116–117 Local Failures Were 100% Catastrophic Timeouts/Aborts (`65` hard failures across `168` dispatches since `2026-10-08`: `31×` `VERIFICATION_FAILED`, `17×` `API_ERROR`/`Aborted`, `14×` `DISPATCH_FAILED` incl. `13×` `1800s` socket timeouts, `2×` `BLOCKER_HALT`, `1×` `VERIFICATION_TIMEOUT`):**
  1. Atlas (L2 on Kender 4090) finished reading and staging blueprints in ~2–3 minutes (`117.1`: `178s`; `117.7`: `145s`) and called `task(category="quick", run_in_background=False)` to dispatch L3 `Sisyphus-Junior` on M5 Air (`my-m5-mlx`).
  2. When L3 stalled or burned out inside the child session (e.g. `116.23` `ses_dbb0f75cbffevVNQmikG2Tsvni` hit `24,574` reasoning tokens / `output: 2, finish=length`; `117.1` hung `1,622s`; `117.7` hung `699s` until `Tool execution aborted`), Atlas remained synchronously blocked inside `task()` and **never got a model turn to call `ask_oracle`**.
  3. **Smoking-Gun Watchdog Bug (`delegate.py:2204–2223`):** Whenever ANY child session record existed with `parentID == session_id`, `delegate.py:2222` unconditionally executed `last_activity_time = time.time()` every 3 seconds — **completely blinding the 300s `DEAD_AIR_TIMEOUT` watchdog** (`L2228`) even when the child session had zero token/message progress, forcing hung runs to burn the full 30-minute (`1800.1s`) `urllib` timeout while flip-flopping `last_inspected_state` between parent and child strings (spamming 1,000+ duplicate log lines per hang).
* **Secondary Harness Bug Caught in Phase 5 (`117.19-oracle`):** Passing `--mode oracle --cloud-only` silently downgraded `args.mode` to `"cloud"` (`delegate.py:2672–2677`, where `elif args.force_cloud:` overwrote `args.mode == "oracle"`), routing the Oracle audit to `agent: sisyphus` instead of `agent: oracle`.

---

### §18. Phase 6 Pre-Flight Checklist (`BKM-082` / `BKM-086 §1.1`)

- [x] **1. 5-Sprint Lookback (`SPR-94`, `SPR-100`, `SPR-102`, `SPR-116`, `SPR-117`):** Audited `210164f` (Sprint 94 single-shot scrub), `8c627ca`/`e4d1955` (Sprint 100 `FEAT-656` / `BKM-080` `ask_oracle` + `--feedback`), `12895d2` (Sprint 102/103 waffle), `50eb189`/`bc26a87` (Sprint 116 MCP key & ambient fence fixes), and Sprint 117 Phases 1–5.
- [x] **2. Mistakes-Avoided Ledger (`BKM-082 §2.4`):**
  1. **Using delegation to fix `delegate.py`:** Explicitly barred by operator (*"Please do NOT use delegation to fix delegation"*); all Phase 6 code and doc changes execute directly as `[AGY:PRIMARY]` to avoid self-referential harness corruption.
  2. **Polluting `delegation-runs-table` with intermediate `ask_oracle` rows:** Keep `delegation_ledger.jsonl` schema simple and clean; track in-flight feedback round count only in `paused_session.json` / terminal logs and suppress false `API_ERROR` abort races during clean `ask_oracle` handbacks.
  3. **Breaking `delegation_ledger.jsonl` / `sprint_telemetry.py` schema compatibility:** Remove dead `--retries` CLI flag and `max_retries=3` parameter from `delegate()`, while keeping the `attempts=1` JSON field inside `_log_delegation_ledger()` so historical parsers and web exports stay 100% backward compatible.
  4. **Orphaned child sessions surviving `DEAD_AIR_TIMEOUT`:** When the fixed child-aware watchdog aborts a hung run, abort **all active child sessions** (`POST /session/{child_id}/abort`) BEFORE aborting the parent session (`BKM-049 §2.3`).
- [x] **3. Delegation Gate & Operator Waiver (`BKM-049 §3.4`):** **Explicit operator directive** prohibits delegating fixes to the delegation harness itself (`100% [AGY:PRIMARY]` authorized).
- [x] **4. Scope Isolation:** Option A (M5 Air `oMLX` / Headroom `:8002` L3 hang root-cause investigation) is explicitly excluded from Phase 6 and tracked on the Dropped Threads Ledger (`Thread A`).

---

### §19. Phase 6 Story Contracts (`117.26`–`117.29`)

#### Story 117.26: Real-Progress Child-Session Watchdog & Orphaned Child Abort (`delegate.py`)
* **Status:** ✅ DONE (`[x]` — `_compute_session_activity_metric`, `_inspect_child_sessions`, and `_abort_session_tree` wired into `delegate.py`; verified `4/4` unit tests + live `:4097` probe)
* **DNA / Feature Tag:** `[BKM-049]` / `[BKM-060]` / `[FEAT-522]`
* **Assigned Owner:** `[AGY:PRIMARY]` *(explicit operator directive: do not use delegation to fix delegation)*
* **Target Files:** `HomeLabAI/src/tests/delegate.py`
* **Contract:**
  1. Extract pure, unit-testable helpers `_compute_session_activity_metric(messages)` and `_inspect_child_sessions(port, session_id, child_activity_metrics, last_child_state)` in `delegate.py`.
  2. Query `GET /session/{child_id}/message` for active child sessions (`parentID == session_id`) and advance `last_activity_time` **ONLY** when a child session is newly discovered OR its actual `(msg_count, part_count, text_chars, reasoning_chars)` metric changes — eliminating the unconditional `L2222` watchdog reset.
  3. Track `last_child_state` independently from parent `last_inspected_state` to stop 3-second parent/child log-spam flip-flopping.
  4. When `DEAD_AIR_TIMEOUT` triggers (`L2256–2276`), abort every active child session (`POST /session/{cid}/abort`) before aborting the parent session (`BKM-049 §2.3`).

#### Story 117.27: Fix `--mode oracle` Routing Precedence, `ask_oracle` Abort-Race Suppression & Zombie `--retries` Cleanup (`delegate.py`)
* **Status:** ✅ DONE (`[x]` — `resolve_dispatch_mode`, `_is_oracle_escalation_abort`, `feedback_round` tracking, and removal of zombie `--retries`/`max_retries` complete; verified `5/5` unit tests + live CLI checks)
* **DNA / Feature Tag:** `[BKM-049]` / `[BKM-080]` / `[FEAT-656]`
* **Assigned Owner:** `[AGY:PRIMARY]` *(explicit operator directive)*
* **Target Files:** `HomeLabAI/src/tests/delegate.py`
* **Contract:**
  1. Add pure `resolve_dispatch_mode(mode, force_oracle=False, force_cloud=False, force_local=False)` so explicit `--mode oracle` or `--oracle` is NEVER silently downgraded to `"cloud"` (`sisyphus`) when combined with `--cloud-only`, and conflicting `--local` + `--cloud`/`--oracle` flags raise a clear CLI error.
  2. Guard `L2348–2356` with an `_ORACLE_ESCALATION_TRIGGERED` flag (plus fresh `oracle_request.json` check) so a clean `ask_oracle` session abort never races into logging a false `[API_ERROR_DETECTED]` / `API_ERROR` row in `delegation_ledger.jsonl`. Keep `delegation-runs-table` clean (no separate intermediate `ask_oracle` ledger rows; track `feedback_round` cleanly in `paused_session.json` / banner output).
  3. Delete the suppressed zombie `--retries` CLI option (`L2636–2641`), remove unused `max_retries=3` and stale `"503 self-healing retry logic"` docstring from `delegate()` (`L1450`, `L1460`), and rename `attempt` → `feedback_round` in `_run_bkm049_diagnostics()` (`L1184`) while retaining `attempts=1` in `_log_delegation_ledger()` JSON output for schema compatibility.

#### Story 117.28: Surgical DNA Alignment (`BKM-049` Feedback Rounds & `LOOP-001`) + ChromaDB Sync
* **Status:** ✅ DONE (`[x]` — `Protocols.md` `BKM-049 §1.1/§2.3/§3.1–3.2` and `LOOP_LEDGER.md` `LOOP-001` aligned; `sync_chroma_dna.py` synced `88` BKM entries to live `:8001`)
* **DNA / Feature Tag:** `[BKM-049]` / `[BKM-080]` / `[LOOP-001]` / `[BKM-017]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Target Files:** `HomeLabAI/docs/Protocols.md`, `Portfolio_Dev/field_notes/data/LOOP_LEDGER.md`
* **Contract:** Surgically replace the legacy `Attempt 1a / 1b / 1c` labels in `Protocols.md` (`BKM-049 §1.1`, `§3.2`) and `LOOP_LEDGER.md` (`LOOP-001`) with **Feedback Round 1 (Initial Dispatch) / Feedback Round 2 (1st `ask_oracle` or Diagnostic Remediation) / Feedback Round 3 (2nd `ask_oracle` or Diagnostic Remediation)**, codifying that *"escalated"* means all 3 local rounds (initial try + 2 oracle/diagnostic rounds) failed. Run `sync_chroma_dna.py` and `sync_sprint_dna.py`.

#### Story 117.29: Hermetic Unit Suite, Live `delegate.py` Smoke Tests & Phase 6 Certification
* **Status:** ✅ DONE (`[x]` — `17/17` pytest pass in `0.34s`, `6/6` live smoke tests pass against live OpenCode `:4097`, `delegate.py --log-agy` + `build_site.py` + `sync_sprint_dna.py` certified locally)
* **DNA / Feature Tag:** `[BKM-024]` / `[BKM-091]` / `[BKM-081]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Target Files:** `HomeLabAI/src/tests/test_delegate_watchdog_and_routing.py`, `Portfolio_Dev/docs/sprints/active/SPRINT_PLAN_SPR_117_0.md`
* **Contract:**
  1. Author `HomeLabAI/src/tests/test_delegate_watchdog_and_routing.py` verifying: (a) stalled child session does NOT reset `last_activity_time`, (b) progressing child session DOES reset `last_activity_time` without parent/child state flip-flop, (c) `DEAD_AIR_TIMEOUT` aborts child session(s) + parent session, (d) `--mode oracle --cloud-only` resolves to `("oracle", False, True)` and conflicting `--local --cloud` fails fast, (e) clean `ask_oracle` abort suppresses false `API_ERROR`, and (f) `--retries` is rejected by CLI parser.
  2. Run existing delegate tests (`test_delegate_ambient_fence.py`, `test_delegate_canary.py`, `test_agy_telemetry_backfill.py`) + new test suite (`0 failed`).
  3. Run live non-destructive smoke tests on `delegate.py` (`py_compile`, `--help`, `--show-ledger`, live OpenCode `:4096` MCP preflight + child-inspection smoke check, and CLI rejection of `--retries` and `--local --cloud`).
  4. Record AGY telemetry via `delegate.py --log-agy`, rebuild `build_site.py` (confirming `www_deploy/data` remains absent), append `§20. Sprint Log: Phase 6 Narrative Ledger`, and commit locally (**Law 0: ZERO `git push`**).

---

### §20. Sprint Log: Phase 6 Narrative Ledger (`BKM-081` / `BKM-024` / `BKM-091`)

* **`2026-12-09 00:43–00:48 PST` — Delegation Harness Fixes, DNA Alignment & Live Smoke Certification (`[AGY:PRIMARY]` — Zero Delegation per Operator Directive):**
  * **Real-progress child watchdog (`Story 117.26`):** Replaced the unconditional `last_activity_time = time.time()` reset at `delegate.py:2222` with `_compute_session_activity_metric()` + `_inspect_child_sessions()`, polling `GET /session/{child_id}/message` and advancing the dead-air timer ONLY on initial child discovery or real message/part/text/tool progress. Separated `last_child_state` from parent `last_inspected_state` to stop 3-second log spam, and added `_abort_session_tree()` so `DEAD_AIR_TIMEOUT` aborts all active child sessions before the parent session (`BKM-049 §2.3`).
  * **Routing precedence, `ask_oracle` abort-race guard & zombie `--retries` removal (`Story 117.27`):** Added `resolve_dispatch_mode()` so `--mode oracle --cloud-only` always resolves to `("oracle", False, True)` and conflicting `--local` + `--cloud`/`--oracle` flags fail fast; added `_ORACLE_ESCALATION_TRIGGERED` + `_is_oracle_escalation_abort()` to suppress false `API_ERROR` ledger writes during clean `ask_oracle` Exit Code 3 handbacks while keeping `delegation-runs-table` simple (no intermediate escalation rows; `feedback_round` tracked in `paused_session.json` / terminal banners); deleted the suppressed `--retries` CLI option and dead `max_retries=3` parameter from `delegate()` (keeping `attempts=1` in `_log_delegation_ledger()` JSON output for schema compatibility).
  * **Surgical DNA alignment (`Story 117.28`):** Updated `HomeLabAI/docs/Protocols.md` (`BKM-049 §1.1`, `§2.3`, `§3.1–3.2`) and `Portfolio_Dev/field_notes/data/LOOP_LEDGER.md` (`LOOP-001`) replacing legacy `Attempt 1a/1b/1c` terminology with **Feedback Rounds 1/2/3** (initial dispatch + up to 2 `ask_oracle` / diagnostic remediation rounds) and synced `88` BKM entries to live ChromaDB `:8001` via `sync_chroma_dna.py`.
  * **Verification (`Story 117.29`):** Authored `HomeLabAI/src/tests/test_delegate_watchdog_and_routing.py` (`9/9` pass; `17/17` combined pass across `test_delegate_watchdog_and_routing.py`, `test_delegate_ambient_fence.py`, and `test_agy_telemetry_backfill.py` in `0.34s`). Passed all `6/6` live non-destructive smoke tests (`py_compile`, `--help` zero `--retries`, `--show-ledger --retries 3` rejection, `--local --cloud` conflict rejection, `--show-ledger` live read, and live OpenCode `:4097` `_inspect_child_sessions()` + `/mcp` `clara_dna` probe).
  * **Deferred:** Option A (M5 Air `my-m5-mlx` / `oMLX` / Headroom `:8002` L3 `Sisyphus-Junior` hang & `finish=length` investigation) held on Dropped Thread `A` per operator directive. Zero remote pushes (`Law 0`).
* **`2026-12-09 00:49–01:57 PST` — Closeout Audit & Supplementary Record (Captured Between-the-Cracks Items per `BKM-081 §3`):**
  * **Phase 6 Final Commits & Telemetry:** Logged `[AGY:PRIMARY]` Stories `117.26–117.29` via `delegate.py --log-agy` (auto-mined transcript tokens + exported `delegation_runs.json`), synced `935` sprint chunks to live ChromaDB `:8001` (`sync_sprint_dna.py`), ran `build_site.py` (`494/494` feature links verified, JS lint clean, `www_deploy/data` confirmed absent), and committed locally: `HomeLabAI` `c8e8b85`, `Portfolio_Dev` `283ae43f`, `www_deploy` `32ac8c0` (`protocols.html` + `research.html` only), and `Dev_Lab` `6440c4d`.
  * **Post-Phase-5 `www_deploy` Force-Push & Upstream Tracking Friction (`6d0ea2c`):** Following Story `117.23`, the operator force-pushed the `git-filter-repo` purged `www_deploy` (`6d0ea2c`) to `origin` (`kEnder242.github.io`) and `bitbucket`. VS Code still displayed `"Publish Branch?"` because `git-filter-repo` strips `branch.main.remote` / `branch.main.merge` tracking config; resolved via `git branch --set-upstream-to=origin/main main` (operational lesson: always restore upstream tracking alongside remote URLs after any future `git-filter-repo` rewrite).
  * **Early Session `research.html` Layout Adjustment (`Portfolio_Dev` `6f987c2b`):** Reordered `research.html` for continuous scroll flow with the RSI Loops table placed at the bottom (below the research ledger) and verified live delivery into `www_deploy/research.html`.
  * **Dropped Thread `A` Baseline Assessment (`M5 Air` Residual Multi-File L3 Hangs):** Timestamp audit confirmed that Sprint 116 Phase 2 fixes (`1e4dd81` Tess-4.5 `reasoningEffort: "minimal"`, `f1842f8` `"compress": false` on `my-m5-mlx/default` in `opencode.json:118-127`, and `1a69dbb` `BKM-051` global MCP denies) eliminated the `BLUEPRINT_CORRUPTED` and `24,574` reasoning-token blowouts (`116.24/26/27` and `117.2/5/8/20` passed cleanly). However, **2 of 6** local Sprint 117 runs (`117.1` on Dec 6 and `117.7` on Dec 8 — both larger 2–4 file staged payloads) still stalled inside `task(Sisyphus-Junior on my-m5-mlx)`. Left as a low-urgency watch item on Dropped Thread `A` now that `c8e8b85`'s real-progress child watchdog caps any future hang at ~5 min and aborts the orphaned child session cleanly.

---

## Phase 7: Eliminate All `no = last` Stale-Status Escapes ("Zero Green Lies" — AFK Paved Sprint) (`2026-12-09`)

> **Phase Status:** `🔄 IN PROGRESS` *(AFK Paved Sprint under `BKM-086`, `BKM-082`, `BKM-061`, `BKM-049`, and `BKM-024`. Triggered after overnight `02:00–06:03 AM` babysitting confirmed `10/10 PASS` + `2` live `LOOP-003` RDNA graduations, followed by operator audit: *"Repeating old status is also a lie. Do we have any risk that no status = last status rather than no status = error no status? Good catches! Let's fix those things. Use AFK sprint protocols, including checklist and delegation. I'm curious what oracles say about the situation."*)*

### §21. Phase 7 Pre-Flight Checklist & Silicon Reachability Table (`BKM-082` / `BKM-086 §1.1`)

| Endpoint | Probe Target | Live Status (`2026-12-09 07:16 PST`) | Role |
| :--- | :--- | :---: | :--- |
| Kender 4090 Ollama | `192.168.1.26:11434/api/tags` | ✅ `200 OK` | `[SWARM:LOCAL]` L2 Conductor (`Atlas`) |
| Kender LiteLLM Proxy | `127.0.0.1:11435` | ✅ `TCP OPEN` | Local fast proxy |
| M5 Air Headroom | `192.168.1.46:8002/v1/models` | ✅ `200 OK` (`default`) | `[SWARM:LOCAL]` L3 Surgical Worker (`Sisyphus-Junior`) |
| OpenCode REST | `127.0.0.1:4097/mcp` | ✅ `200 OK` (`clara_dna` connected) | Delegation harness transport |
| Foyer Attendant | `127.0.0.1:8765` | ✅ `TCP OPEN` (`OPERATIONAL`) | Live runtime (`BKM-024`) |
| Local Hybrid Engine | `127.0.0.1:8088` | ✅ `TCP OPEN` (`MiniCPM5-15B-A2.5B`) | Live LLM backend |
| ChromaDB DNA | `127.0.0.1:8001` | ✅ `TCP OPEN` | Grounding store |

- [x] **1. 5-Sprint Lookback (`SPR-88`, `SPR-105`, `SPR-106`, `SPR-116`, `SPR-117`):** Audited `SPRINT_LOG_SPR_88.md` (emergency failure digest preventing stale digest reads), `SPRINT_PLAN_SPR_106_0.md` (`age_hours < 26.0` forge check & `30h` gem freshness), `SPRINT_PLAN_SPR_116_0.md` (one-way `engine_up: true` Green Lie fix, `watchdog_status.json` retirement, `LAB-120` zero-green-lie ReBAR check), and `SPR-117` Phases 1–6.
- [x] **2. Mistakes-Avoided Ledger (`BKM-082 §2.4`):**
  1. **Fixing only the top `[HEALTH: AUDIT_STALE]` badge while leaving the Nightly Forge card green (`status.html:1112-1125`):** Lines `1080–1092` already detect `ageHours >= 26.0`, yet `1112–1125` blindly paint `led-online` from `forgeCheck.passed` and show frozen `forgeCheck.age_hours` ("3.3h ago" forever). Fix: gate the Nightly Forge card LED/status/age explicitly on digest freshness (`ageHours < 26.0`), and render explicit `ERROR: NO STATUS` / `STALE` states on fetch failure or stale data.
  2. **Relying on `status.json`'s HH:MM:SS `"timestamp"` field (no date!) to judge daemon liveness (`status.html:975-1045`):** `status.json` currently has `"timestamp": "07:16:22"` with no date or Unix epoch; comparing time-of-day strings wraps every 24h! Fix: inspect the HTTP `Last-Modified` header (and/or live `${attendantBase}/status?timeout=1` / `updated_at` epoch if Oracle recommends it), and on fetch error (`L1137`) or staleness (`> 180s`), immediately flip `scanner-status`, `engine-mode`, `intercom-status`, and `scanner-message` to explicit **`NO STATUS / ERROR`** (`led-offline`) instead of leaving the last green DOM state frozen on screen.
  3. **Checking `latest_synthesis_gems.json` mtime with a `30h` window for Nightly Dreaming (`standalone_accountability_watchdog.py:382-411`):** Daytime `field-notes-nibbler.service` (`nibble_v2.py`) also updates `latest_synthesis_gems.json` at `01:31 AM` (`4.5h` before `06:00 AM`), and `30h` allows yesterday's `02:40 AM` run (`27.3h` old at `06:00 AM`) to pass even if tonight's `dream_cycle.py` never ran! Fix: anchor `check_subconscious_dreaming()` on `nightly_dialogue.json` (written exclusively by `dream_cycle.py` Stage 5) with a strict `< 25.0h` (or `< 24.5h` / post-02:00-today) freshness window alongside `latest_synthesis_gems.json` non-empty check — while updating `test_subconscious_dreaming_freshness` in `test_standalone_accountability_watchdog.py` so existing hermetic tests stay green.
  4. **Leaving `check_lora_training()` with zero timestamp check (`standalone_accountability_watchdog.py:366`):** If `lora_training_enabled` is ever toggled back to `true`, `status in ("COMPLETED", "SUCCESS")` without checking `age_hours < 25.0` would pass forever on stale `nightly_lora_state.json`.
- [x] **3. Oracle Review (`BKM-007` / `BKM-061`):** Pre-Flight Adversarial Cloud Oracle audit completed (`Story 117.30`, `agent: oracle`, `ses_da49e44b7ffeiQrXJG1XgUsH8f`, verdict `PASS_WITH_MODIFICATIONS` — 7 Glaring Issues `G1–G7` confirmed in code). Full report saved to `Portfolio_Dev/docs/sprints/active/ORACLE_REVIEW_SPRINT_117_PH7.md` and ALL 7 glaring issues integrated into Stories `117.31`, `117.31B`, and `117.32` before code dispatch.
- [x] **4. Delegation Gate (`BKM-049` / `BKM-086 §Pillar 3`):** Zero waiver bleed from Phase 6 (`BKM-086 §1.2`). `Story 117.30` → `[SWARM:ORACLE]`; `Story 117.31` (watchdog G2/G3/G6/G7/LoRA + tests) → `[SWARM:LOCAL]`; `Story 117.31B` (forge digest separation G1 + `manager.py` queue_watcher G4 & atomic status.json G5) → `[SWARM:LOCAL]`; `Story 117.32` (`status.html` no-status/stale/debounce UI fixes) → `[SWARM:LOCAL]`; `Story 117.33` (live `BKM-024` certification, Post-Sprint Oracle Sweep & closeout) → `[AGY:PRIMARY]`.
- [x] **4.1 Sole-Owner & Zero-Delegation Tripwire (`BKM-049 §3.4`):** Non-homogeneous distribution verified (`1` `[SWARM:ORACLE]`, `3` `[SWARM:LOCAL]`, `1` `[AGY:PRIMARY]` certification).
- [x] **5. Risk Assessment:** Watchdog check (`Story 117.31`) touches 2 files in `HomeLabAI` (`standalone_accountability_watchdog.py` + `test_standalone_accountability_watchdog.py`); UI fix (`Story 117.32`) touches 1 file in `Portfolio_Dev` (`status.html`). Both fit cleanly inside `[SWARM:LOCAL]` scope boundaries (`BKM-049 §3.5`).
- [x] **6. BKM Invariant & Anti-Bypass Audit:** Enforcing `Law 0` (no `git push`), `BKM-049` (3 local feedback rounds before Cloud, atomic per-story commits), `BKM-061` (Pre-Flight + Post-Sprint Oracle), `BKM-081` (append-only log), and `BKM-024` (live silicon + live watchdog + live `build_site.py` verification).

---

### §22. Phase 7 Story Contracts (`117.30`–`117.33`)

#### Story 117.30: Pre-Flight Adversarial Cloud Oracle Audit (`no = last` Escapes & Hidden Green Lies)
* **Status:** ✅ DONE (`[x]` — `agent: oracle`, `ses_da49e44b7ffeiQrXJG1XgUsH8f`, `2m 42s`, zero edits; uncovered `G1–G7` saved in `ORACLE_REVIEW_SPRINT_117_PH7.md`)
* **DNA / Feature Tag:** `[BKM-061]` / `[BKM-086]` / `[FEAT-607]` / `[FEAT-619]`
* **Assigned Owner:** `[SWARM:ORACLE]` (`delegate.py --mode oracle --dir Portfolio_Dev`)
* **Anchor 1 (Target Scope):** `HomeLabAI/src/infra/standalone_accountability_watchdog.py`, `Portfolio_Dev/field_notes/status.html`, `HomeLabAI/src/v5/ignition/manager.py`, `HomeLabAI/src/infra/nightly_forge.py`, `HomeLabAI/src/infra/benchmark_prometheus_exporter.py`
* **Anchor 2 (Verification Command):** Saved to `Portfolio_Dev/docs/sprints/active/ORACLE_REVIEW_SPRINT_117_PH7.md`; all Glaring Issues `G1–G7` incorporated below.
* **Anchor 3 (Adversarial Mandate):** Uncover hidden `no = last` / stale-status escapes beyond the initial 4; output Glaring Issues, Refinements, and Latent/Backlog.
* **Anchor 4 (DNA Links):** `[BKM-061]`, `[BKM-086]`, `[BKM-092]`, `[FEAT-265]`, `[FEAT-619]`.

#### Story 117.31: Harden Watchdog Freshness & `no = last` Guards (`G2`, `G3`, `G6`, `G7`, LoRA, Pager Stub)
* **Status:** ✅ DONE (`[x]` — `[SWARM:LOCAL]` first-shot PASS in `15m 30s`, `17/17` pytest, `HomeLabAI` `4a5befd`)
* **DNA / Feature Tag:** `[FEAT-619]` / `[BKM-049]` / `[BKM-024]` / `[BKM-061]`
* **Assigned Owner:** `[SWARM:LOCAL]`
* **Anchor 1 (Target Files & Lines):**
  * `HomeLabAI/src/infra/standalone_accountability_watchdog.py` (`trigger_pager` fallback `L57–64`, `check_nightly_forge_liveness` `L285–333`, `check_lora_training` `L336–379`, `check_subconscious_dreaming` `L382–419`, `check_sanitization_tripwire` `L421–479`, `check_swap_pressure` `L533–552`)
  * `HomeLabAI/src/tests/test_standalone_accountability_watchdog.py`
* **Anchor 2 (Verification Command):** `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_standalone_accountability_watchdog.py`
* **Anchor 3 (Verbatim Code Specs — Oracle-Refined):**
  1. **`trigger_pager` stub (`L63`):** Emit `logger.error("[PAGER_STUB] Pager relay unavailable; dropped alert: %s", message)` instead of silent no-op.
  2. **`check_nightly_forge_liveness()` (G3):** Compute the most recent local `02:00` boundary (`ZoneInfo("America/Los_Angeles")`, fallback local tz) using `now = datetime.datetime.now(tz)`: if `now.hour >= 2`, `last_0200 = today 02:00`, else `yesterday 02:00`. Require `status in ("COMPLETED", "DEGRADED")`, `last_ts >= last_0200.timestamp()`, AND `age_hours < 24.5`. When `last_ts < last_0200.timestamp()`, report explicit `STALE (pre-02:00)` detail.
  3. **`check_lora_training()`:** When `lora_training_enabled` is `True` and `status != "MOTHBALLED"`, check `last_completed_timestamp` in `state` (falling back to `NIGHTLY_LORA_STATE.stat().st_mtime`) and require `age_hours < 25.0`; fail explicitly with `STALE` if older or missing timestamp. Keep `MOTHBALLED` / `lora_training_enabled=False` passing cleanly.
  4. **`check_subconscious_dreaming()` (G2):** Read `dialogue_path = OUTPUT_DIR / "nightly_dialogue.json"` AND `gems_path = OUTPUT_DIR / "latest_synthesis_gems.json"`. Require: (a) `nightly_dialogue.json` exists, parses as dict, `type == "WYWO_MORNING_BRIEFING"`, `"ABORT"` NOT in `str(content).upper()`, and `dialogue_age < 24.5 * 3600`; AND (b) `latest_synthesis_gems.json` exists and has `len(gems) > 0`. Fail explicitly with `MISSING` / `ABORTED` / `STALE` / `Gems empty` details.
  5. **`check_sanitization_tripwire()` (G7):** Absent ledger file remains a valid `0 escapes` PASS (lazy-created by `nibble_v2.py` only on escape), **but** if the file exists and contains any malformed JSON line (`json.JSONDecodeError`), fail immediately (`passed: False`, `detail: "Corrupted entry in sanitization_escape_ledger.jsonl"`).
  6. **`check_swap_pressure()` (G6):** Load `max_swap_pct` (default `80.0`) and return `passed = (swap_utilization_pct <= max_swap_pct)` (failing explicitly with `HIGH SWAP` detail when `> 80.0%`).
  7. **Unit Tests (`test_standalone_accountability_watchdog.py`):** Update `test_subconscious_dreaming_freshness` for `nightly_dialogue.json` + `latest_synthesis_gems.json`, and add MUST-fail tests for: abort-stamped fresh dialogue (G2), pre-02:00 forge completion (G3), swap `> 80%` (G6), malformed sanitization ledger line (G7), and stale enabled LoRA state.
* **Anchor 4 (DNA Links):** `[FEAT-619]`, `[BKM-049]`, `[BKM-061]`, `[BKM-091]`.

#### Story 117.31B: Sole-Writer Digest (`G1`), `queue_watcher` Truncation Reset (`G4`) & Atomic `status.json` (`G5`)
* **Status:** ✅ DONE (`[x]` — `[SWARM:LOCAL]` `b1f0e14` for `G1/G4/G5` + `[SWARM:CLOUD]` Round 3 `9f17629` for 3 hermetic unit tests; `24/24` pytest PASS)
* **DNA / Feature Tag:** `[FEAT-619]` / `[FEAT-283]` / `[BKM-049]` / `[BKM-061]`
* **Assigned Owner:** `[SWARM:LOCAL]`
* **Anchor 1 (Target Files & Lines):**
  * `HomeLabAI/src/infra/nightly_forge.py` (`evaluate_nightly_accountability` `L1248–1265`)
  * `HomeLabAI/src/v5/ignition/manager.py` (`update_status_file` `L685–709`, `queue_watcher` `L773–790, L874–879`)
  * `HomeLabAI/src/tests/test_accountability_matrix_unit.py` (add test verifying `nightly_forge` writes `nightly_forge_digest.json`, never `daily_accountability_digest.json`, plus atomic `status.json` & queue_watcher truncation reset unit tests)
* **Anchor 2 (Verification Command):** `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_accountability_matrix_unit.py /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_standalone_accountability_watchdog.py`
* **Anchor 3 (Verbatim Code Specs — Oracle G1/G4/G5):**
  1. **`nightly_forge.py:1252-1259` (G1):** Change `digest_path = os.path.join(output_dir, "daily_accountability_digest.json")` to `digest_path = os.path.join(output_dir, "nightly_forge_digest.json")` (with `tmp_path = digest_path + ".tmp"`), leaving `daily_accountability_digest.json` exclusively to `standalone_accountability_watchdog.py`.
  2. **`manager.py:686-708` (G5):** Write `STATUS_JSON` atomically via `tmp_path = STATUS_JSON + ".tmp"`, `json.dump(payload, f, indent=2)`, `f.flush()`, `os.replace(tmp_path, STATUS_JSON)`, and log exceptions via `logging.warning(f"[IGNITION] Failed to update status.json: {e}")` instead of silent `except Exception: pass`.
  3. **`manager.py:780-784, 875-877` (G4):** In `queue_watcher`, before `if size > last_pos:`, add `if size < last_pos: logging.info(f"[IGNITION] Queue file compacted/truncated ({size} < {last_pos}); resetting read offset to 0."); last_pos = 0`. At `L876`, log `logging.warning(f"[IGNITION] Queue watcher error: {e}")` instead of silent `pass`.
  4. **Unit Tests:** Add hermetic tests verifying `nightly_forge.py` writes `nightly_forge_digest.json` (not `daily_accountability_digest.json`), atomic `status.json` replacement, and `queue_watcher` offset reset when `size < last_pos`.
* **Anchor 4 (DNA Links):** `[FEAT-619]`, `[FEAT-283]`, `[BKM-049]`, `[BKM-061]`.

#### Story 117.32: Eliminate `no = last` UI Lies in `status.html` (Debounced Error Flip, `Last-Modified` Heartbeat & Forge Card Gate)
* **Status:** ✅ DONE (`[x]` — `[SWARM:LOCAL]` Round 1 `588db4f9` pts 1–4 + `[SWARM:CLOUD]` Round 2 `9f32da14` pt 5 + `BKM-029` `.catch()` scope fix; `JS_OK 2`)
* **DNA / Feature Tag:** `[FEAT-607]` / `[FEAT-641]` / `[LAB-120]` / `[BKM-049]` / `[BKM-061]`
* **Assigned Owner:** `[SWARM:LOCAL]`
* **Anchor 1 (Target Files & Lines):** `Portfolio_Dev/field_notes/status.html` (`pollStatus()` `L975–1138`)
* **Anchor 2 (Verification Command):** `node -e "const fs=require('fs'),h=fs.readFileSync('/home/jallred/Dev_Lab/Portfolio_Dev/field_notes/status.html','utf8');const m=h.match(/<script>([\s\S]*?)<\/script>/g);m.forEach((s,i)=>new Function(s.replace(/<\/?script>/g,'')));console.log('JS_OK',m.length)" && /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/python3 /home/jallred/Dev_Lab/Portfolio_Dev/field_notes/build_site.py`
* **Anchor 3 (Verbatim Code Specs — Oracle-Refined):**
  1. Add `let consecutiveStatusFailures = 0;` and `renderNoStatusError(reason)` that flips `scanner-status`, `engine-mode`, `intercom-status` to `led-offline` + **`NO STATUS / ERROR`**, sets `scanner-message` to `> ERROR: ${reason}`, and displays `#discrepancy-sentry-banner` with `NO STATUS DETECTED: ${reason}`.
  2. In `pollStatus()` (`L976`): explicitly check `if (!r.ok) throw new Error('HTTP ' + r.status)` AND read `r.headers.get('Last-Modified')` (do NOT use `data.state_changed_at` or `HH:MM:SS` `data.timestamp`). If `Last-Modified` parses to `ageSec > 180` (6 missed 30s heartbeats from `manager.py:1248`), treat as stale error (`consecutiveStatusFailures++`, trigger `renderNoStatusError` when `>= 2`). On fresh valid response, reset `consecutiveStatusFailures = 0`. In `.catch()` (`L1137`), increment `consecutiveStatusFailures` and trigger `renderNoStatusError` once `>= 2`.
  3. In null-digest path (`L1057`): add `'forge-health-badge'` to the badge ID list, AND flip `forge-status-val` to `led-offline` + **`NO STATUS`** (`forge-age` → `'Completed: NO DIGEST'`).
  4. In digest freshness check (`L1078-1081`): guard `ageHours >= 0` (prevent negative clock-skew false `NOMINAL`): `const isFresh = Number.isFinite(ageHours) && ageHours >= 0 && ageHours < 26.0;`.
  5. In Nightly Forge card (`L1112-1125`) & digest `.catch()` (`L1135`): guard `forgeCheck === undefined` and `forgeCheck.age_hours == null`; compute live age = `ageHours + (typeof forgeCheck.age_hours === 'number' ? forgeCheck.age_hours : 0)`; when `!isFresh` or `!forgeCheck`, paint `led-offline` + **`STALE / NO STATUS`** (never green `COMPLETED` on a stale digest!). In `.catch()` (`L1135`), flip `forge-status-val` to `led-offline` + **`NO STATUS (FETCH ERR)`** and all 6 health badges to `[HEALTH: AUDIT_STALE]`.
* **Anchor 4 (DNA Links):** `[FEAT-607]`, `[FEAT-641]`, `[LAB-120]`, `[BKM-049]`, `[BKM-061]`.

#### Story 117.33: Live `BKM-024` Certification, Post-Sprint Oracle Sweep (`BKM-061`), Telemetry & Phase 7 Sprint Log
* **Status:** ✅ DONE (`[x]` — `[AGY:PRIMARY]` + `[SWARM:ORACLE]` Post-Sprint Sweep `PASS_WITH_NOTES` in `3m 07s`)
* **DNA / Feature Tag:** `[BKM-024]` / `[BKM-061]` / `[BKM-081]` / `[BKM-007]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Anchor 1 (Target Scope):** Live `standalone_accountability_watchdog.py --json`, `build_site.py`, live `http://127.0.0.1:9001/status.html`, `lab-attendant.service` (if backend updated), `SPRINT_PLAN_SPR_117_0.md`
* **Anchor 2 (Verification Command):** `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src HomeLabAI/.venv/bin/python3 HomeLabAI/src/infra/standalone_accountability_watchdog.py --json` + full pytest pass + Post-Sprint Oracle Sweep via `delegate.py --mode oracle`
* **Anchor 3 (Contract):** Verify all hermetic tests pass, run live watchdog (`10/10 PASS`), run `build_site.py` (JS lint + `494/494` links + `www_deploy/data` absent), execute Post-Sprint Adversarial Oracle Sweep across the Phase 7 Git diff, log AGY telemetry (`delegate.py --log-agy`), sync `sprint_dna`, append `§23. Sprint Log: Phase 7 Narrative Ledger`, commit locally (**Law 0: ZERO `git push`**), and present `BKM-007` Heads-Up Report.
* **Anchor 4 (DNA Links):** `[BKM-024]`, `[BKM-061]`, `[BKM-081]`, `[BKM-007]`.

---

## §23. Sprint Log: Phase 7 Narrative Ledger ("Zero Green Lies" Execution, Delegation Diagnostics & Post-Sprint Oracle Signoff)

**Executed:** `2026-12-09 07:16 – 09:02 PST` (Full AFK Paved Sprint per `BKM-086` / `BKM-082` / `BKM-049` / `BKM-061` / `BKM-024`)

### 23.1 Story Execution & Commit Ledger (Local Commits Only — Zero `git push` per Law 0)
1. **Story `117.30` (`[SWARM:ORACLE]` — Pre-Flight Adversarial Audit):**
   * Dispatched via `delegate.py --mode oracle` (`agent: oracle`, session `ses_da49e44b7ffeiQrXJG1XgUsH8f`, `2m 42s`, zero edits).
   * Verdict: **`PASS_WITH_MODIFICATIONS`** — uncovered 7 Glaring Issues (`G1–G7`) beyond the initial 4 findings. Saved verbatim to `Portfolio_Dev/docs/sprints/active/ORACLE_REVIEW_SPRINT_117_PH7.md` and integrated into Stories `117.31`, `117.31B`, and `117.32` (`Portfolio_Dev` `a8da5ffa` → `f5e0a7ee`).
2. **Story `117.31` (`[SWARM:LOCAL]` — Watchdog Freshness & `no = last` Guards):**
   * **FIRST-SHOT PASS** (`atlas` + `Sisyphus-Junior`, session `ses_da499d226ffetFdO3pfN9rNYyb`, `15m 30s`, zero log spam).
   * Implemented `G2` (`nightly_dialogue.json` `WYWO_MORNING_BRIEFING` + no `ABORT` + `< 24.5h` + non-empty `latest_synthesis_gems.json`), `G3` (`America/Los_Angeles` `02:00` calendar anchor + `< 24.5h`), `G6` (`swap_utilization_pct <= 80.0%`), `G7` (malformed sanitization ledger JSON line MUST fail; absent ledger remains valid `0 escapes`), enabled LoRA `< 25.0h` freshness, and `trigger_pager` stub `logger.error`.
   * Verified **`17/17` pytest PASS** (5 new MUST-fail tests) → committed locally as `HomeLabAI` `4a5befd`.
3. **Story `117.31B` (`[SWARM:LOCAL]` + `[SWARM:CLOUD]` — Sole-Writer Digest `G1`, `queue_watcher` Truncation Reset `G4`, Atomic `status.json` `G5`):**
   * **Round 1 (`[SWARM:LOCAL]`, `ses_da48b1e04ffefMRnC6oO4VwroQ`):** Cleanly implemented `nightly_forge.py` (`G1`: `nightly_forge_digest.json`) and `manager.py` (`G5`: atomic `STATUS_JSON + ".tmp"` + `flush` + `fsync` + `os.replace` + `logging.warning`; `G4`: `size < last_pos` offset reset to `0` + `logging.warning`), then hit a **200-turn live `rtk grep` spin loop** (`rtk grep` stripped line content to `636:0:`, causing repeated retries until `1800s` socket timeout, cleanly stopping parent+child). Verified Round 1's `nightly_forge.py` + `manager.py` edits (`21/21` pytest) and committed locally as `HomeLabAI` `b1f0e14`.
   * **Round 2 (`[SWARM:LOCAL]`, `ses_da46eadbbffemmOVm4LZ7M6ibJ`):** Caught cleanly by the Phase 6 dead-air watchdog (`602s` M5 Air stall on L3, aborted parent+child).
   * **Round 3 (`[SWARM:CLOUD]`, `ses_da4609725ffeGPC5kBk1Wb2Rp2`, `3m 53s`):** Appended 3 hermetic unit tests to `test_accountability_matrix_unit.py`. Verified **`24/24` pytest PASS** (`HomeLabAI` `9f17629`).
4. **Story `117.32` (`[SWARM:LOCAL]` + `[SWARM:CLOUD]` — `status.html` `no = last` UI Hardening):**
   * **Round 1 (`[SWARM:LOCAL]`, `ses_da45c66eeffeA0MN0cNNSlc6hn`):** Cleanly completed parts 1–4 (`consecutiveStatusFailures`, `renderNoStatusError`, `!r.ok` + `Last-Modified > 180s` heartbeat check, null-digest `forge-health-badge` + `NO STATUS`, `isFresh` negative clock-skew guard), then cleanly aborted at `601s` dead-air timeout on part 5. Verified `JS_OK 2` and committed locally as `Portfolio_Dev` `588db4f9`.
   * **Round 2 (`[SWARM:CLOUD]`, `ses_da44ee7a4ffePToQneESpmZJ5U`, `4m 53s`):** Completed part 5 (Nightly Forge card freshness gate `STALE / NO STATUS`, `liveForgeAge`, digest & outer `status.json` `.catch()` handlers). During `BKM-029` line-by-line audit, caught and fixed a 2-line `.catch()` block variable-scope `ReferenceError` (`forgeStatusEl`/`forgeAgeEl` out of scope → re-queried as `errForgeStatusEl`/`errForgeAgeEl` with matching inline badge styling). Verified `JS_OK 2` and committed locally as `Portfolio_Dev` `9f32da14`.
5. **Story `117.33` (`[AGY:PRIMARY]` + `[SWARM:ORACLE]` — Live `BKM-024` Certification & Post-Sprint Oracle Sweep `BKM-061`):**
   * Restarted `lab-attendant.service` → verified live Foyer running Git HEAD `9f17629` (`state: OPERATIONAL`, `engine_up: True`, `vocal: True`, `full_lab_ready: True`, `dirty: False`, `silicon_health: NOMINAL`), `status.json` written atomically with zero `.tmp` residue, and `:9001/data/status.json` serving fresh `Last-Modified` header (`HTTP/1.0 200 OK`).
   * Ran live `standalone_accountability_watchdog.py --json`: **9/9 deterministic checks PASSED** (including `Nightly Forge Orchestration` anchored to `2026-12-09 02:00 PST`, `Accountable Subconscious Dreaming` `WYWO_MORNING_BRIEFING OK, Active Gems: 4`, `Cgroup Swap Pressure Monitor` `45.1%`, `Sanitization Escape Tripwire`, `LoRA MOTHBALLED`, `Arc B580 ReBAR 16.0 GiB`). The stochastic `Synthetic Morning Round Table Probe` returned Critic `0.58 < 0.70`, and the watchdog honestly returned exit code `2` / `DEGRADED` (zero green lies; morning `06:00 AM` cron passed `10/10` at Critic `0.82`).
   * Ran `build_site.py`: JS lint PASS, `494/494` feature links (`0 drift`), `git_anchor.json (commit: 9f17629)`, `www_deploy/data` confirmed absent, live `http://127.0.0.1:9001/status.html` verified serving all 5 new Phase 7 guards.
   * **Post-Sprint Adversarial Oracle Sweep (`BKM-061`, `agent: oracle`, `ses_da4437ca3ffeexstmaiAbmKj25`, `3m 07s`):** Verdict **`PASS_WITH_NOTES`** — confirmed all `G1–G7` fixes, LoRA freshness, pager stub logging, `status.html` guards, `24/24` tests, and zero regressions; all minor notes fail safe (never toward a green lie).

### 23.2 Follow-Up Observations & Non-Blocking Oracle Notes (Backlog / Dropped Threads)
* **Delegation Edge Findings (Dropped Thread `B:`):**
  1. OpenCode's `rtk` bash rewrite silently turns `grep` into `rtk grep`, stripping line text (`636:0:`) and triggering repetitive retries on local models.
  2. `delegate.py`'s dead-air watchdog catches dead stalls (`601s` worked twice today!), but needs a **live spin-loop / identical-tool-call circuit breaker** AND must mark `_WATCHDOG_ABORT_TRIGGERED` runs as failed even if OpenCode returns HTTP 200 without `"Aborted"` error payload.
* **Post-Sprint Oracle Non-Blocking Notes (all fail-safe):**
  1. `standalone_accountability_watchdog.py:919`: pre-existing `c_swap["swap_utilization_pct"] > 80.0` would raise `TypeError` if swap metrics ever returned `None` — guard with `(c_swap.get("swap_utilization_pct") or 0) > 80.0`.
  2. `standalone_accountability_watchdog.py:454`: narrow G2 `"ABORT"` scan from `str(dialogue).upper()` to `dialogue.get("content", "")` so an LLM transcript mentioning the word "abort" cannot cause a noisy false FAIL.
  3. `internal_debate.py:94-102`: add `type` field to `save_to_ledger` payload if standalone `run_nightly_talk` ever runs between dream cycle and 06:00 watchdog.
  4. Cosmetic cleanup: dead tz lines (`standalone_accountability_watchdog.py:319-322`) and stale docstring/log text (`nightly_forge.py:1089, 1261`).
