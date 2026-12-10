# SPRINT PLAN: SPR-118.0 — Scheduled Maintenance Window (Travel Mothball) & Watchdog Polish

**Date:** `2026-12-10`
**Status:** 🔄 ACTIVE (AFK Paved Sprint — `BKM-086`)
**Target Travel Window (Pre-Armed Future-Dated):** `2026-12-13T18:00:00-08:00` → `2027-01-02T23:59:59-08:00` (Dec 14 departure → Jan 1 return + pack/unpack buffer)
**DNA / Feature Anchors:** `[FEAT-619]` / `[FEAT-641]` / `[FEAT-685]` / `[BKM-062]` / `[BKM-086]` / `[BKM-082]` / `[BKM-049]` / `[BKM-061]` / `[BKM-024]`

---

## §1. Executive Intent & Industry Pattern (Scheduled Maintenance Window / Alert Silence)

When the operator travels (`2026-12-14` → `2027-01-01`), both remote peer nodes (**Kender RTX 4090 `192.168.1.26`** and **M5 Air `192.168.1.46`**) will be powered off/absent while `z87-Linux` stays home running local Foyer (`:8765`), dual-GPU 15B MoE (`:8088`), Nightly Forge (`02:00 AM`), Nibbler, and Watchdog (`06:00 AM`).

Rather than mutating inference routing in `infrastructure.json` (which would sacrifice opportunistic use before departure or upon return) or silencing real failures (which would violate `BKM-062` Zero Green Lies), Sprint 118.0 implements the industry-standard SRE **Scheduled Maintenance Window / Scoped Alert Silence** pattern (Alertmanager / PagerDuty / Datadog):

1. **Mandatory Expiration (`starts_at` + `ends_at`, ISO-8601 with timezone):** Never an indefinite boolean. Auto-activates at `starts_at` and auto-expires back to full strictness after `ends_at`.
2. **Scoped Remote-Quorum-Only Suppression:** The `06:00 AM` Round Table probe still runs live against `z87` (`:8765` + `:8088`). Only remote-peer quorum failures (`sovereign_quorum=False` with `foyer_state` operational and local circuit completing as `DEGRADED`) are downgraded to `suppressed: true`. Any unsuppressed `z87` defect (Foyer down, `:8088` crash, Forge missed 02:00, Dreaming abort, Swap > 80%, ReBAR drop, Sanitization corruption) **still fails loudly, pages, and exits non-zero**.
3. **Honest 4th State (`MAINTENANCE`):** Never emits a fake green `PASS` when a check failed. Emits `overall_status: "MAINTENANCE"` (skips pager, exits `0` for clean systemd timer status), renders calm blue/slate `[HEALTH: MAINTENANCE]` badges + info banner on `status.html`, and immediately reverts to normal `PASS` whenever all 10 checks pass.
4. **Watchdog & Nightly Polish (Integrated Sprint 117 Phase 7 Post-Sprint Oracle Notes — Dropped Thread `C:`):** Fast-fail 2s TCP pre-check in `refine_wisdom.py` (preventing `35s × N` hangs when M5 Air is unplugged), `None`-safe swap warning check (`watchdog.py:919`), narrow G2 `"ABORT"` scan to `content` (`watchdog.py:454`), `type` field on `internal_debate.py:94-102`, and cosmetic tz/docstring cleanup (`watchdog.py:319-322`, `nightly_forge.py:1089,1261`).

---

## §2. Pre-Flight Grounding (`BKM-082`) & AFK Checklist (`BKM-086 §1.1`)

### 2.1 Silicon Reachability Pre-Check (`2026-12-10 08:38 PST`)
| Endpoint | Target | Status | Role |
| :--- | :--- | :---: | :--- |
| Kender 4090 Ollama | `192.168.1.26:11434/api/tags` | `HTTP 200` | `[SWARM:LOCAL]` L2 Reasoner |
| M5 Air Headroom | `192.168.1.46:8002/health` | `SLEEP` (WoL auto-wake via `delegate.py`) | `[SWARM:LOCAL]` L3 Coder |
| OpenCode REST | `127.0.0.1:4097/mcp` | `HTTP 200` | Swarm Dispatch Gateway |
| Lab Foyer | `127.0.0.1:8765/status?timeout=2` | `HTTP 200` | Live Daemon (`13ef358`) |
| Local Dual-GPU Engine | `127.0.0.1:8088/health` | `HTTP 200` | Local 15B MoE (`z87`) |
| ChromaDB | `127.0.0.1:8001/api/v2/heartbeat` | `HTTP 200` | Federated DNA Vector Store |

### 2.2 5-Sprint Lookback (`Sprints 113–117`, `BKM-082`)
* **SPR-113–115:** Consolidated `LAB-126` dual-home networking, `LAB-127` async WoL priming, and M5 Air Headroom/oMLX upgrades.
* **SPR-116:** Fixed Arc B580 ReBAR (`16GB BAR2`), retired `watchdog_status.json` into single canonical `daily_accountability_digest.json`, and retired continuous `field-notes-nibbler` into sparse timer.
* **SPR-117 (Phases 1–7):** Wired `LOOP-003` autonomous RDNA graduation (`RDNA-FW-013` graduated live `2026-12-10 02:40 AM`), fixed `delegate.py` child watchdog / `--mode oracle` routing, and eliminated all `no = last` stale-status escapes (`G1–G7`, verified live `10/10 PASS` on `2026-12-10 06:02 AM` with Critic `0.95`).

### 2.3 Pre-Flight Mistakes Avoided Ledger (`BKM-081`)
1. **No routing mutation in `infrastructure.json`:** Disabling `M5_AIR`/`KENDER` seats in `infrastructure.json` would break opportunistic usage before Dec 14 and require manual undo on Jan 1; keeping the silence strictly in `lab_accountability_thresholds.json` preserves zero-churn opportunism.
2. **No bare boolean silence flag:** Bare `quiet: true` flags become permanent blind spots; `starts_at` + `ends_at` ISO-8601 timestamps guarantee automatic expiration on `2027-01-03`.
3. **No broad probe suppression:** Suppressing *all* failures of `Synthetic Morning Round Table Probe` would mask a dead local Foyer `:8765` or crashed `:8088` engine; suppression MUST require `foyer_state in ("OPERATIONAL", "ONLINE", "IDLE")`, `status == "DEGRADED"`, `sovereign_quorum == False`, and explicit remote-judge-offline error tokens.
4. **No fake `"PASS"` on suppressed failure:** `BKM-062` forbids lying green. Suppressed remote-peer failures MUST emit explicit `overall_status: "MAINTENANCE"` (with raw `passed: false, suppressed: true` preserved on the check entry).
5. **No `bash grep` in local delegation prompts:** OpenCode's `rtk grep` strips line text (`636:0:`); every `[SWARM:LOCAL]` dispatch prompt MUST instruct workers to use `clara_dna_jit_read` only.

### 2.4 Grounding Gap Declaration
* **Gaps:** `0` open gaps. All 5 design decisions (window schema + CLI flags, remote-quorum-only suppression, blue/slate `status.html` rendering, integrated Dropped Thread `C:` + `refine_wisdom.py` fast-fail, pre-armed Dec 14 → Jan 1 travel window) were locked with the operator via `/grill-me`.

### 2.5 AFK Operational Checklist (`BKM-086 §1.1`)
- [x] Silicon Reachability Pre-Check recorded (§2.1)
- [x] 5-Sprint Lookback & Mistakes Avoided Ledger documented (§2.2–§2.3)
- [x] Story 118.0: Pre-Flight Adversarial Cloud Oracle Audit (`ORACLE_REVIEW_SPRINT_118.md`)
- [ ] Story 118.1: Scheduled Maintenance Window + CLI + Watchdog Oracle Polish (`[SWARM:LOCAL]`)
- [ ] Story 118.2: `refine_wisdom.py` Fast-Fail + `internal_debate.py` & `nightly_forge.py` Polish (`[SWARM:LOCAL]`)
- [ ] Story 118.3: `status.html` Maintenance Window Banner & Badge Rendering (`[SWARM:LOCAL]`)
- [ ] Story 118.4: Pre-Arm Travel Window, Live `BKM-024` Certification, Post-Sprint Oracle Sweep (`BKM-061`), Telemetry & `BKM-007` Heads-Up Report (`[AGY:PRIMARY]`)

---

## §3. Sprint Stories (4-Anchor Specification — `BKM-043`)

#### Story 118.0: Pre-Flight Adversarial Cloud Oracle Audit (`BKM-061`)
* **Status:** 🔄 IN PROGRESS
* **DNA / Feature Tag:** `[BKM-061]` / `[BKM-086]` / `[BKM-062]`
* **Assigned Owner:** `[SWARM:ORACLE]` (`delegate.py --mode oracle --dir /home/jallred/Dev_Lab`)
* **Anchor 1 (Target Scope):** `Portfolio_Dev/docs/sprints/active/SPRINT_PLAN_SPR_118_0.md`, `HomeLabAI/config/lab_accountability_thresholds.json`, `HomeLabAI/src/infra/standalone_accountability_watchdog.py`, `Portfolio_Dev/field_notes/refine_wisdom.py`, `HomeLabAI/src/internal_debate.py`, `HomeLabAI/src/infra/nightly_forge.py`, `Portfolio_Dev/field_notes/status.html`
* **Anchor 2 (Verification Command):** Save verdict verbatim to `Portfolio_Dev/docs/sprints/active/ORACLE_REVIEW_SPRINT_118.md`; incorporate any Glaring Issues into Stories `118.1`–`118.3` before code dispatch.
* **Anchor 3 (Adversarial Mandate):** Challenge the `maintenance_window` design for green-lie escapes, timezone/DST bugs, probe-output mismatch when both Kender + M5 Air are offline, `status.html` rendering edge cases, and `refine_wisdom.py` / `internal_debate.py` side effects.
* **Anchor 4 (DNA Links):** `[BKM-061]`, `[BKM-062]`, `[BKM-086]`.

#### Story 118.1: Scheduled Maintenance Window, CLI Toggle & Watchdog Oracle Polish
* **Status:** 📋 PLANNED
* **DNA / Feature Tag:** `[FEAT-619]` / `[FEAT-685]` / `[BKM-062]` / `[BKM-049]`
* **Assigned Owner:** `[SWARM:LOCAL]`
* **Anchor 1 (Target Files & Lines):**
  * `HomeLabAI/config/lab_accountability_thresholds.json` (add `maintenance_window` schema block)
  * `HomeLabAI/src/infra/standalone_accountability_watchdog.py` (`L318-328` dead tz cleanup, `L454` narrow G2 ABORT scan to `content`, `L761-815` attach `remote_quorum_only` metadata to `c_probe`, `L918-986` `None`-safe swap check + maintenance window evaluation + pager skip + `overall_status = "MAINTENANCE"`, `L989-1020` CLI `--maintenance-set` / `--maintenance-clear` / `--maintenance-status`)
  * `HomeLabAI/src/tests/test_standalone_accountability_watchdog.py` (unit tests for active/future/expired window, remote-quorum-only suppression → `MAINTENANCE` + no pager + exit 0, unsuppressed z87 failure inside active window → STILL `FAIL` + pager, CLI set/clear/status, `None` swap guard, G2 `"abort"` in non-content field)
* **Anchor 2 (Verification Command):** `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_standalone_accountability_watchdog.py`
* **Anchor 3 (Verbatim Code Specs):**
  1. **Schema in `HomeLabAI/config/lab_accountability_thresholds.json`:**
     ```json
     "maintenance_window": {
       "starts_at": null,
       "ends_at": null,
       "reason": "",
       "expected_offline_nodes": [],
       "suppress_checks": ["Synthetic Morning Round Table Probe"]
     }
     ```
  2. **Window Evaluator in `standalone_accountability_watchdog.py`:**
     Add `get_active_maintenance_window(cfg: dict | None = None, now: datetime.datetime | None = None) -> dict | None`:
     - Loads `mw = (cfg or load_thresholds()).get("maintenance_window") or {}`.
     - Requires both `starts_at` and `ends_at` to be non-empty ISO-8601 strings parsed via `datetime.datetime.fromisoformat(...)`.
     - If naive timestamps are provided, attach local timezone (`datetime.datetime.now().astimezone().tzinfo`); compare timezone-aware `now` (`now or datetime.datetime.now().astimezone()`) against `starts_dt <= now <= ends_dt`.
     - Returns `mw` dict if active, else `None` (fail-safe: malformed/missing dates never activate suppression!).
  3. **Remote-Quorum-Only Detection in `check_morning_round_table()` (`L795-813`):**
     Compute `remote_quorum_only`:
     ```python
     err_lower = err_note.lower()
     remote_quorum_only = (
         (not passed)
         and (not quorum_ok)
         and probe_data.get("foyer_state") in ("OPERATIONAL", "ONLINE", "IDLE")
         and status == "DEGRADED"
         and any(
             tok in err_lower
             for tok in (
                 "sovereign_judges_offline",
                 "sovereign_quorum_absent",
                 "no genuine online judge",
                 "no genuine online judicial score",
                 "standby_stub",
             )
         )
     )
     ```
     Include `"remote_quorum_only": remote_quorum_only` on the returned check dict.
  4. **Suppression & `overall_status = "MAINTENANCE"` in `audit_and_emit_digest()` (`L930-986`):**
     - Call `active_mw = get_active_maintenance_window()`.
     - When `active_mw` is active, for each failed check whose `name` is in `active_mw.get("suppress_checks", [])`:
       - If `c["name"] == "Synthetic Morning Round Table Probe"`, suppress ONLY if `c.get("remote_quorum_only") is True`.
       - Mark `c["suppressed"] = True`, `c["maintenance_reason"] = active_mw.get("reason", "Scheduled maintenance")`, and prefix `c["detail"] = f"[MAINTENANCE SUPPRESSED] {c['detail']}"`.
     - Separate `unsuppressed_discrepancies` from `suppressed_discrepancies`. Keep `discrepancies` containing ONLY `unsuppressed_discrepancies` (so `status.html` doesn't fire red `GREEN LIE DETECTED` on expected silence) and emit `suppressed_discrepancies` + `maintenance_window` (when active) in the digest JSON!
     - Overall status logic:
       - If all checks passed and `not has_degradation` → `"PASS"`.
       - Else if any unsuppressed critical check failed → `"FAIL"`.
       - Else if any unsuppressed check failed or `has_degradation` → `"DEGRADED"`.
       - Else (every failure was suppressed by `active_mw`) → `"MAINTENANCE"`.
     - `trigger_pager(...)` runs ONLY when `overall_status not in ("PASS", "MAINTENANCE")`.
     - `main()` exits `0` for `"PASS"` and `"MAINTENANCE"`, `1` for `"FAIL"`, `2` for `"DEGRADED"`.
  5. **CLI Helpers on `standalone_accountability_watchdog.py` (`main()`):**
     - `--maintenance-status`: prints active/scheduled/inactive status from `lab_accountability_thresholds.json` and exits `0`.
     - `--maintenance-clear`: resets `starts_at=None, ends_at=None, reason="", expected_offline_nodes=[]` atomically and exits `0`.
     - `--maintenance-set` (with `--starts-at`, `--ends-at` or `--days N`, `--reason`, `--nodes` default `M5_AIR,KENDER`): validates ISO timestamps (`ends_at > starts_at`), writes `lab_accountability_thresholds.json` atomically (`tmp + fsync + os.replace`), prints confirmation, and exits `0`.
  6. **Dropped Thread `C:` Watchdog Polish:**
     - `L319-322`: remove dead `datetime.timezone(datetime.timezone.utc)` try/except block.
     - `L454`: narrow `"ABORT" in str(dialogue).upper()` to `"ABORT" in str(dialogue.get("content", "")).upper() or "ABORT" in str(dialogue.get("topic", "")).upper()`.
     - `L919`: guard `if (c_swap.get("swap_utilization_pct") or 0.0) > 80.0:`.
* **Anchor 4 (DNA Links):** `[FEAT-619]`, `[FEAT-685]`, `[BKM-062]`, `[BKM-049]`.

#### Story 118.2: `refine_wisdom.py` Fast-Fail TCP Pre-Check & Nightly Polish (Dropped Thread `C:`)
* **Status:** 📋 PLANNED
* **DNA / Feature Tag:** `[FEAT-619]` / `[BKM-062]` / `[BKM-049]`
* **Assigned Owner:** `[SWARM:LOCAL]`
* **Anchor 1 (Target Files & Lines):**
  * `Portfolio_Dev/field_notes/refine_wisdom.py` (`L196-222` `call_m5_air_qwen` + `main()` pre-flight TCP reachability check)
  * `HomeLabAI/src/internal_debate.py` (`L96-100` add `"type": "WYWO_MORNING_BRIEFING"` to `save_to_ledger` event dict)
  * `HomeLabAI/src/infra/nightly_forge.py` (`L1089` & `L1261` update stale docstring/log text from `daily_accountability_digest.json` / `authoritative` to `nightly_forge_digest.json` / `forge`)
  * `HomeLabAI/src/tests/test_accountability_matrix_unit.py` (add unit tests for `internal_debate.save_to_ledger` `type` field + `refine_wisdom` fast-fail helper)
* **Anchor 2 (Verification Command):** `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_accountability_matrix_unit.py && /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/python3 -m py_compile /home/jallred/Dev_Lab/Portfolio_Dev/field_notes/refine_wisdom.py /home/jallred/Dev_Lab/HomeLabAI/src/internal_debate.py /home/jallred/Dev_Lab/HomeLabAI/src/infra/nightly_forge.py`
* **Anchor 3 (Verbatim Code Specs):**
  1. **`Portfolio_Dev/field_notes/refine_wisdom.py`:** Add `is_m5_air_reachable(host: str = "192.168.1.46", port: int = 8000, timeout: float = 2.0) -> bool` using `socket.create_connection((host, port), timeout=timeout)`. Before entering the LLM card refinement loop in `main()` (when not `--dedup-only`), check `is_m5_air_reachable()`; if `False`, log a single `[WISDOM] M5 Air unreachable (fast-fail 2.0s TCP check); skipping remote refinement pass cleanly.` and exit `0` instead of stalling `35s × N`.
  2. **`HomeLabAI/src/internal_debate.py:96-100`:** Add `"type": "WYWO_MORNING_BRIEFING"` to `event` in `save_to_ledger()` so standalone `run_nightly_talk` never causes a G2 `wrong type: None` false-FAIL.
  3. **`HomeLabAI/src/infra/nightly_forge.py:1089,1261`:** Update docstring `daily_accountability_digest.json` → `nightly_forge_digest.json` and log message `Wrote authoritative digest` → `Wrote forge digest`.
* **Anchor 4 (DNA Links):** `[FEAT-619]`, `[BKM-062]`, `[BKM-049]`.

#### Story 118.3: Render Calm Blue/Slate Maintenance Window State in `status.html`
* **Status:** 📋 PLANNED
* **DNA / Feature Tag:** `[FEAT-607]` / `[FEAT-641]` / `[BKM-062]` / `[BKM-049]`
* **Assigned Owner:** `[SWARM:LOCAL]`
* **Anchor 1 (Target Files & Lines):** `Portfolio_Dev/field_notes/status.html` (`L1098-1160` inside `pollStatus()`)
* **Anchor 2 (Verification Command):** `node -e "const fs=require('fs'),h=fs.readFileSync('/home/jallred/Dev_Lab/Portfolio_Dev/field_notes/status.html','utf8');const m=h.match(/<script>([\s\S]*?)<\/script>/g);m.forEach((s,i)=>new Function(s.replace(/<\/?script>/g,'')));console.log('JS_OK',m.length);for(const tok of ['[HEALTH: MAINTENANCE]','MAINTENANCE WINDOW']){if(!h.includes(tok))throw new Error('Missing '+tok);}"`
* **Anchor 3 (Verbatim Code Specs):**
  1. In `pollStatus()` (`L1098-1135`):
     - Compute `const isMaintenance = !siliconDegradedLive && digest.overall_status === 'MAINTENANCE' && isFresh;`.
     - **Banner priority (`L1099-1108`):**
       - If `allDiscrepancies.length > 0` (any live silicon warning OR any unsuppressed discrepancy): display red `#discrepancy-sentry-banner` with `🚨 <strong>DISCREPANCY SENTRY [GREEN LIE DETECTED]:</strong> ...` (red styling restored in case banner was previously styled blue!).
       - Else if `isMaintenance`: display `#discrepancy-sentry-banner` with calm blue/slate styling (`background: rgba(56,139,253,0.12); color: #79c0ff; border-color: rgba(56,139,253,0.4);`) and text: `🛠️ <strong>MAINTENANCE WINDOW</strong> (until ${mwEnd}): ${mwReason}` (using `digest.maintenance_window?.ends_at` and `digest.maintenance_window?.reason`, HTML-escaped).
       - Else: hide `#discrepancy-sentry-banner`.
     - **Badge branch (`L1121-1128`):**
       - Add `else if (isMaintenance)` setting `badgeText = '[HEALTH: MAINTENANCE]'` and calm blue/slate style (`background:rgba(56,139,253,0.15);color:#79c0ff;border:1px solid rgba(56,139,253,0.35);font-size:0.6rem;padding:1px 4px;border-radius:3px;margin-left:4px;font-family:monospace;font-weight:normal;`).
* **Anchor 4 (DNA Links):** `[FEAT-607]`, `[FEAT-641]`, `[BKM-062]`, `[BKM-049]`.

#### Story 118.4: Pre-Arm Travel Window, Live `BKM-024` Certification, Post-Sprint Oracle Sweep (`BKM-061`) & Heads-Up Report
* **Status:** 📋 PLANNED
* **DNA / Feature Tag:** `[BKM-024]` / `[BKM-061]` / `[BKM-081]` / `[BKM-007]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Anchor 1 (Target Scope):** `lab_accountability_thresholds.json` (pre-arm via `--maintenance-set`), live `standalone_accountability_watchdog.py`, `build_site.py`, `:9001/status.html`, `ORACLE_REVIEW_SPRINT_118.md`, `SPRINT_PLAN_SPR_118_0.md`
* **Anchor 2 (Verification Command):** `standalone_accountability_watchdog.py --maintenance-status` + full pytest pass + live `standalone_accountability_watchdog.py --json` (`10/10 PASS` today with future-dated window!) + `build_site.py` + Post-Sprint Oracle Sweep (`delegate.py --mode oracle`)
* **Anchor 3 (Contract):**
  1. Pre-arm the travel window using the new CLI: `--maintenance-set --starts-at 2026-12-13T18:00:00-08:00 --ends-at 2027-01-02T23:59:59-08:00 --reason "Holiday Travel — Kender & M5 Air offline (Dec 14 - Jan 1)" --nodes M5_AIR,KENDER`.
  2. Certify live `BKM-024`: verify `--maintenance-status` shows `SCHEDULED (inactive until 2026-12-13)`, verify live `standalone_accountability_watchdog.py --json` executes cleanly with normal strictness today, verify `build_site.py` (JS lint + `494/494` feature links + `www_deploy/data` absent) and live `:9001/status.html`.
  3. Execute Post-Sprint Adversarial Cloud Oracle Sweep (`BKM-061`) across Sprint 118.0 Git diffs.
  4. Log AGY telemetry (`delegate.py --log-agy`), sync `sprint_dna`, update `SPRINT_PLAN_SPR_118_0.md` narrative ledger, commit locally (**Law 0: ZERO `git push`**), and present `BKM-007` Heads-Up Report.
* **Anchor 4 (DNA Links):** `[BKM-024]`, `[BKM-061]`, `[BKM-081]`, `[BKM-007]`.
