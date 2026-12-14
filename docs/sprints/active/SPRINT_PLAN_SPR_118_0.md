# SPRINT PLAN: SPR-118.0 — Scheduled Maintenance Window (Travel Mothball) & Watchdog Polish

**Date:** `2026-12-10`
**Status:** ✅ CERTIFIED (AFK Paved Sprint — `BKM-086`, live `BKM-024` blocked-peer rehearsal & Post-Sprint Oracle Sweep `PASS_WITH_NOTES` closed)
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
- [x] Story 118.1: Scheduled Maintenance Window + CLI + Watchdog Oracle Polish (`[AGY:TAKEOVER]` after 3/3 swarm rounds — `HomeLabAI` `51bd7f7`, `23/23` pytest)
- [x] Story 118.2: `refine_wisdom.py` Fast-Fail + `internal_debate.py` & `nightly_forge.py` Polish (`[SWARM:CLOUD]` — `HomeLabAI` `abfdb3c`, `Portfolio_Dev` `745de8a8`, `9/9` pytest + `2.1s` live fast-fail)
- [x] Story 118.3: `status.html` Maintenance Window Banner & Badge Rendering (`[SWARM:CLOUD]` — `Portfolio_Dev` `dbd0de79`, JS lint & `494/494` feature links green)
- [x] Story 118.4: Pre-Arm Travel Window, Live `BKM-024` Certification, Post-Sprint Oracle Sweep (`BKM-061`), Telemetry & `BKM-007` Heads-Up Report (`[AGY:PRIMARY]` — `HomeLabAI` `51153b8`, live `MAINTENANCE` rehearsal + `10/10 PASS` restored)

---

## §3. Sprint Stories (4-Anchor Specification — `BKM-043`)

#### Story 118.0: Pre-Flight Adversarial Cloud Oracle Audit (`BKM-061`)
* **Status:** ✅ DONE (`[x]` — `agent: oracle`, `ses_d9f2cb301ffeyhBY5xMf3w77bG`, `244.4s`, verdict `PASS_WITH_MODIFICATIONS`; saved verbatim to `ORACLE_REVIEW_SPRINT_118.md`, all 3 Glaring Issues + Refinements #1–#9 integrated below)
* **DNA / Feature Tag:** `[BKM-061]` / `[BKM-086]` / `[BKM-062]`
* **Assigned Owner:** `[SWARM:ORACLE]` (`delegate.py --mode oracle --dir /home/jallred/Dev_Lab`)
* **Anchor 1 (Target Scope):** `Portfolio_Dev/docs/sprints/active/SPRINT_PLAN_SPR_118_0.md`, `HomeLabAI/config/lab_accountability_thresholds.json`, `HomeLabAI/src/infra/standalone_accountability_watchdog.py`, `Portfolio_Dev/field_notes/refine_wisdom.py`, `HomeLabAI/src/internal_debate.py`, `HomeLabAI/src/infra/nightly_forge.py`, `Portfolio_Dev/field_notes/status.html`
* **Anchor 2 (Verification Command):** Save verdict verbatim to `Portfolio_Dev/docs/sprints/active/ORACLE_REVIEW_SPRINT_118.md`; incorporate any Glaring Issues into Stories `118.1`–`118.3` before code dispatch.
* **Anchor 3 (Adversarial Mandate):** Challenge the `maintenance_window` design for green-lie escapes, timezone/DST bugs, probe-output mismatch when both Kender + M5 Air are offline, `status.html` rendering edge cases, and `refine_wisdom.py` / `internal_debate.py` side effects.
* **Anchor 4 (DNA Links):** `[BKM-061]`, `[BKM-062]`, `[BKM-086]`.

#### Story 118.1: Scheduled Maintenance Window, CLI Toggle & Watchdog Oracle Polish
* **Status:** ✅ DONE (`[x]` — `HomeLabAI` `51bd7f7`, `23/23` pytest green; `[AGY:TAKEOVER]` after 3/3 swarm rounds: R1 local M5 Air offline → `ask_oracle` exit 3, R2/R3 cloud `openrouter/free` `182s` dead-air stalls)
* **DNA / Feature Tag:** `[FEAT-619]` / `[FEAT-685]` / `[BKM-062]` / `[BKM-049]`
* **Assigned Owner:** `[SWARM:LOCAL]`
* **Anchor 1 (Target Files & Lines):**
  * `HomeLabAI/config/lab_accountability_thresholds.json` (add `maintenance_window` schema block)
  * `HomeLabAI/src/infra/standalone_accountability_watchdog.py` (`L318-328` dead tz cleanup, `L454` narrow G2 ABORT scan to `content`, `L761-815` attach `remote_quorum_only` metadata to `c_probe`, `L918-986` `None`-safe swap check + maintenance window evaluation + pager skip + `overall_status = "MAINTENANCE"`, `L989-1020` CLI `--maintenance-set` / `--maintenance-clear` / `--maintenance-status`)
  * `HomeLabAI/src/tests/test_standalone_accountability_watchdog.py` (unit tests for active/future/expired window, remote-quorum-only suppression → `MAINTENANCE` + no pager + exit 0, unsuppressed z87 failure inside active window → STILL `FAIL` + pager, CLI set/clear/status, `None` swap guard, G2 `"abort"` in non-content field)
* **Anchor 2 (Verification Command):** `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_standalone_accountability_watchdog.py`
* **Anchor 3 (Verbatim Code Specs):**
  1. **Schema & Timeout Margin in `HomeLabAI/config/lab_accountability_thresholds.json` (Oracle Glaring #3):**
     - Raise `"watchdog_probe_subprocess_timeout_sec"` from `165.0` → **`200.0`** (prevents `TimeoutExpired` during 150s travel poll + git/greeting/inject overhead).
     - Add `maintenance_window` block:
     ```json
     "maintenance_window": {
       "starts_at": null,
       "ends_at": null,
       "reason": "",
       "expected_offline_nodes": [],
       "suppress_checks": ["Synthetic Morning Round Table Probe"]
     }
     ```
  2. **Window Evaluator in `standalone_accountability_watchdog.py` (Oracle Refinement #2):**
     Add `get_active_maintenance_window(cfg: dict | None = None, now: datetime.datetime | None = None) -> dict | None`:
     - Wrap ALL parsing and comparison in an explicit `try: ... except Exception as e: logger.warning(...); return None` so malformed or mixed naive/aware timestamps can NEVER crash the watchdog.
     - Normalize `starts_dt`, `ends_dt`, and `now_dt` to timezone-aware (attaching local tz if naive) before checking `starts_dt <= now_dt <= ends_dt`.
     - Return `mw` dict if active, else `None`.
  3. **Remote-Quorum-Only Detection in `check_morning_round_table()` (`L761-834`, Oracle Refinements #1, #4, #5):**
     Compute `remote_quorum_only` right after parsing `probe_data` (and attach `"remote_quorum_only": False` on EVERY early/error/fallback return):
     ```python
     # [SPR-118.1 / Oracle R1] Matches probe_round_table_accountability.py:442 fallback error string
     err_lower = err_note.lower()
     remote_quorum_only = (
         (not passed)
         and (not quorum_ok)
         and probe_data.get("foyer_state") in ("OPERATIONAL", "ONLINE", "IDLE", "WAKING")
         and status == "DEGRADED"
         and any(
             tok in err_lower
             for tok in (
                 "no genuine online judicial score",
                 "sovereign_judges_offline",
                 "sovereign_quorum_absent",
                 "no genuine online judge",
                 "standby_stub",
             )
         )
     )
     ```
     Include `"remote_quorum_only": remote_quorum_only` on the returned check dict.
  4. **Suppression, Ledger Metadata & `overall_status = "MAINTENANCE"` in `audit_and_emit_digest()` & `append_accountability_ledger()` (`L846-986`, Oracle Refinements #3, #6):**
     - Call `active_mw = get_active_maintenance_window()`.
     - **Strict Scope (Oracle R3):** ONLY `"Synthetic Morning Round Table Probe"` is suppressible (and ONLY when in `active_mw.get("suppress_checks", [])` AND `c.get("remote_quorum_only") is True`). Any other check name in `suppress_checks` is ignored — critical z87 checks (GPU, Foyer, Locks, Forge, LoRA, Dreaming, Sanitization, Swap, ReBAR) are NEVER suppressible.
     - Mark suppressed check with `c["suppressed"] = True`, `c["maintenance_reason"] = active_mw.get("reason", "Scheduled maintenance")`, and prefix `c["detail"] = f"[MAINTENANCE SUPPRESSED] {c['detail']}"`.
     - Separate `discrepancies` (unsuppressed only) from `suppressed_discrepancies`, and include `"suppressed_discrepancies": suppressed_discrepancies` plus `"maintenance_window": active_mw` (when active) in both `digest` AND `append_accountability_ledger(digest)`.
     - Overall status logic:
       - If all checks passed and `not has_degradation` → `"PASS"`.
       - Else if any unsuppressed critical check failed → `"FAIL"`.
       - Else if any unsuppressed check failed or `has_degradation` → `"DEGRADED"`.
       - Else (every failure was suppressed by `active_mw`) → `"MAINTENANCE"`.
     - `trigger_pager(...)` runs ONLY when `overall_status not in ("PASS", "MAINTENANCE")`.
     - `main()` exits `0` for `"PASS"` and `"MAINTENANCE"`, `1` for `"FAIL"`, `2` for `"DEGRADED"`.
     - Include a unit test pinning `probe_round_table_accountability.py:442`'s exact fallback error string (`"Triage succeeded, but no genuine online judicial score was recorded"`) against `remote_quorum_only == True`.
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
* **Status:** ✅ DONE (`[x]` — `[SWARM:CLOUD]` `ses_d9f0f733bffecLlruj96lXvsj0`, `HomeLabAI` `abfdb3c` + `Portfolio_Dev` `745de8a8`, `9/9` pytest green + live `2.106s` fast-fail confirmed against offline M5 Air)
* **DNA / Feature Tag:** `[FEAT-619]` / `[BKM-062]` / `[BKM-049]`
* **Assigned Owner:** `[SWARM:LOCAL]`
* **Anchor 1 (Target Files & Lines):**
  * `Portfolio_Dev/field_notes/refine_wisdom.py` (`L196-222` `call_m5_air_qwen` + `main()` pre-flight TCP reachability check)
  * `HomeLabAI/src/internal_debate.py` (`L96-100` add `"type": "WYWO_MORNING_BRIEFING"` to `save_to_ledger` event dict)
  * `HomeLabAI/src/infra/nightly_forge.py` (`L1089` & `L1261` update stale docstring/log text from `daily_accountability_digest.json` / `authoritative` to `nightly_forge_digest.json` / `forge`)
  * `HomeLabAI/src/tests/test_accountability_matrix_unit.py` (add unit tests for `internal_debate.save_to_ledger` `type` field + `refine_wisdom` fast-fail helper)
* **Anchor 2 (Verification Command):** `PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest -v /home/jallred/Dev_Lab/HomeLabAI/src/tests/test_accountability_matrix_unit.py && /home/jallred/Dev_Lab/HomeLabAI/.venv/bin/python3 -m py_compile /home/jallred/Dev_Lab/Portfolio_Dev/field_notes/refine_wisdom.py /home/jallred/Dev_Lab/HomeLabAI/src/internal_debate.py /home/jallred/Dev_Lab/HomeLabAI/src/infra/nightly_forge.py`
* **Anchor 3 (Verbatim Code Specs):**
  1. **`Portfolio_Dev/field_notes/refine_wisdom.py` (Oracle R7):** Add `is_m5_air_reachable(host: str = "192.168.1.46", port: int = 8000, timeout: float = 2.0) -> bool` using `socket.create_connection((host, port), timeout=timeout)`. Insert the check in `main()` immediately AFTER the `if args.dedup_only:` return (`L333-334`) so BOTH `--id` (`L350`) and batch loop paths fast-fail cleanly in 2s and exit `0` when M5 Air is unreachable.
  2. **`HomeLabAI/src/internal_debate.py:96-100`:** Add `"type": "WYWO_MORNING_BRIEFING"` to `event` in `save_to_ledger()` so standalone `run_nightly_talk` never causes a G2 `wrong type: None` false-FAIL.
  3. **`HomeLabAI/src/infra/nightly_forge.py:1089,1261,1271-1275` (Oracle R8):** Update docstring `daily_accountability_digest.json` → `nightly_forge_digest.json`, log message `Wrote authoritative digest` → `Wrote forge digest`, and add `"type": "WYWO_MORNING_BRIEFING"` to the abort stamp dict (`L1271-1275`) so G2 reports explicit `"ABORTED"` instead of `"wrong type: None"`.
* **Anchor 4 (DNA Links):** `[FEAT-619]`, `[BKM-062]`, `[BKM-049]`.

#### Story 118.3: Render Calm Blue/Slate Maintenance Window State in `status.html`
* **Status:** ✅ DONE (`[x]` — `[SWARM:CLOUD]` `ses_d9f045224ffeIBPT66MdkfzGIG`, `Portfolio_Dev` `dbd0de79`, Node JS syntax clean across all inline scripts, `build_site.py` `494/494` links green, live `:9001/status.html` verified)
* **DNA / Feature Tag:** `[FEAT-607]` / `[FEAT-641]` / `[BKM-062]` / `[BKM-049]`
* **Assigned Owner:** `[SWARM:LOCAL]`
* **Anchor 1 (Target Files & Lines):** `Portfolio_Dev/field_notes/status.html` (`L975-995` `renderNoStatusError`, `L1080-1155` `pollStatus()`, `L1240-1255` ledger timeline severity)
* **Anchor 2 (Verification Command):** `node -e "const fs=require('fs'),h=fs.readFileSync('/home/jallred/Dev_Lab/Portfolio_Dev/field_notes/status.html','utf8');const m=h.match(/<script>([\s\S]*?)<\/script>/g);m.forEach((s,i)=>new Function(s.replace(/<\/?script>/g,'')));console.log('JS_OK',m.length);for(const tok of ['[HEALTH: MAINTENANCE]','MAINTENANCE WINDOW','setSentryBannerStyle','rgba(248,81,73,0.15)']){if(!h.includes(tok))throw new Error('Missing '+tok);}"`
* **Anchor 3 (Verbatim Code Specs — Oracle Glaring #2 & R6, R9):**
  1. Add a tiny helper `setSentryBannerStyle(banner, mode)` right beside `renderNoStatusError`:
     - When `mode === 'maintenance'`: `banner.style.background = 'rgba(56,139,253,0.12)'; banner.style.borderColor = 'rgba(56,139,253,0.4)'; banner.style.color = '#79c0ff';`
     - Otherwise (`'error'` / default): restore original L190 red styling (`banner.style.background = 'rgba(248,81,73,0.15)'; banner.style.borderColor = '#f85149'; banner.style.color = '#ff7b72';`).
     - Call `setSentryBannerStyle(sentryBanner, 'error')` in ALL THREE red banner-show paths: (a) `renderNoStatusError` (`L987-990`), (b) `!digest` silicon regression branch (`L1082-1086`), and (c) `allDiscrepancies.length > 0` (`L1100-1104`).
  2. Add small HTML-escape helper `escapeBannerText(s)` (`&`, `<`, `>`, `"`, `'`) for `mwReason` and `mwEnd`.
  3. In `pollStatus()` (`L1098-1135`):
     - Compute `const isMaintenance = !siliconDegradedLive && digest.overall_status === 'MAINTENANCE' && isFresh;`.
     - Banner priority: `allDiscrepancies.length > 0` → red error banner (`setSentryBannerStyle(sentryBanner, 'error')`); else if `isMaintenance` → blue maintenance banner (`setSentryBannerStyle(sentryBanner, 'maintenance')`, `🛠️ <strong>MAINTENANCE WINDOW</strong> (until ${escapeBannerText(mwEnd)}): ${escapeBannerText(mwReason)}`); else hide banner.
     - Badge branch (`L1121-1128`): add `else if (isMaintenance)` setting `badgeText = '[HEALTH: MAINTENANCE]'` and blue/slate inline badge style (`rgba(56,139,253,0.15)` / `#79c0ff` / `rgba(56,139,253,0.35)`).
  4. In `pollPager()` timeline rendering (`L1240-1255`, Oracle R6): map `overall_status === 'MAINTENANCE'` to calm `'info'` severity instead of `'warning'`.
* **Anchor 4 (DNA Links):** `[FEAT-607]`, `[FEAT-641]`, `[BKM-062]`, `[BKM-049]`.

#### Story 118.4: Pre-Arm Travel Window, Live `BKM-024` Certification, Post-Sprint Oracle Sweep (`BKM-061`) & Heads-Up Report
* **Status:** ✅ DONE (`[x]` — `[AGY:PRIMARY]`, `HomeLabAI` `51153b8`, `lab-attendant.service` restarted at `51153b8`, live `iptables DROP` travel rehearsal certified `MAINTENANCE`/exit `0`/zero pager, normal `10/10 PASS` restored under `SCHEDULED` Dec 13–Jan 2 window, Post-Sprint Oracle `ses_d9efbbe7effe5weI7rom3IdtNr` `PASS_WITH_NOTES` closed)
* **DNA / Feature Tag:** `[BKM-024]` / `[BKM-061]` / `[BKM-081]` / `[BKM-007]`
* **Assigned Owner:** `[AGY:PRIMARY]`
* **Anchor 1 (Target Scope):** `lab_accountability_thresholds.json` (pre-arm via `--maintenance-set`), live `standalone_accountability_watchdog.py`, `build_site.py`, `:9001/status.html`, `ORACLE_REVIEW_SPRINT_118.md`, `SPRINT_PLAN_SPR_118_0.md`
* **Anchor 2 (Verification Command):** `standalone_accountability_watchdog.py --maintenance-status` + full pytest pass + live `standalone_accountability_watchdog.py --json` (`10/10 PASS` today with future-dated window!) + `build_site.py` + Post-Sprint Oracle Sweep (`delegate.py --mode oracle`)
* **Anchor 3 (Contract):**
  1. **Live Travel Suppression Rehearsal (`BKM-024`, Oracle Glaring #1):** Temporarily arm an active window (`--maintenance-set --days 1 --reason "Pre-Departure Live Rehearsal"`), temporarily block egress to `192.168.1.26` & `192.168.1.46` with `iptables` + `trap` cleanup + 240s `systemd-run` dead-man unblock, run live `standalone_accountability_watchdog.py --json`, certify `overall_status == "MAINTENANCE"`, exit code `0`, `remote_quorum_only == True`, `suppressed == True`, and zero pager alerts; then unblock immediately and verify connectivity restored.
  2. **Pre-Arm Future Travel Window:** Run `--maintenance-set --starts-at 2026-12-13T18:00:00-08:00 --ends-at 2027-01-02T23:59:59-08:00 --reason "Holiday Travel — Kender & M5 Air offline (Dec 14 - Jan 1)" --nodes M5_AIR,KENDER` and verify `--maintenance-status` shows `SCHEDULED` (inactive today).
  3. **Certify Live Normal Mode (`BKM-024`):** Run live `standalone_accountability_watchdog.py --json` with Kender unblocked (restoring normal `daily_accountability_digest.json` `PASS` today!), verify `build_site.py` (JS lint + `494/494` feature links + `www_deploy/data` absent) and live `:9001/status.html`.
  4. Execute Post-Sprint Adversarial Cloud Oracle Sweep (`BKM-061`) across Sprint 118.0 Git diffs.
  5. Log AGY telemetry (`delegate.py --log-agy`), sync `sprint_dna`, update `SPRINT_PLAN_SPR_118_0.md` narrative ledger, commit locally (**Law 0: ZERO `git push`**), and present `BKM-007` Heads-Up Report.
* **Anchor 4 (DNA Links):** `[BKM-024]`, `[BKM-061]`, `[BKM-081]`, `[BKM-007]`.


---

## §4. Execution Narrative Ledger & Live Certification Telemetry (`BKM-024`)

### 4.1 Atomic Commit Ledger (All Local — Law 0 `DONT PUSH` Enforced)
| Repo | Commit | Story | Owner / Route | Summary |
| :--- | :---: | :---: | :--- | :--- |
| `Portfolio_Dev` | `bed7f260` | Pre-Flight | `[AGY:PRIMARY]` | Draft `SPRINT_PLAN_SPR_118_0.md` |
| `Portfolio_Dev` | `a2f19831` | `118.0` | `[SWARM:ORACLE]` | Save `ORACLE_REVIEW_SPRINT_118.md` (`PASS_WITH_MODIFICATIONS`) & integrate 3 Glaring + 9 Refinements |
| `HomeLabAI` | `51bd7f7` | `118.1` | `[AGY:TAKEOVER]` | Watchdog Scheduled Maintenance Window, CLI helpers, `200.0s` probe timeout, Oracle polish (`23/23` pytest) |
| `HomeLabAI` | `abfdb3c` | `118.2` | `[SWARM:CLOUD]` | Stamp `"type": "WYWO_MORNING_BRIEFING"` in `internal_debate.py` & `nightly_forge.py` abort + log polish (`9/9` pytest) |
| `Portfolio_Dev` | `745de8a8` | `118.2` | `[SWARM:CLOUD]` | 2s TCP fast-fail `is_m5_air_reachable()` in `refine_wisdom.py` (verified `2.106s` live against offline M5 Air) |
| `Portfolio_Dev` | `dbd0de79` | `118.3` | `[SWARM:CLOUD]` | `status.html` blue/slate `MAINTENANCE` banner & badges, `setSentryBannerStyle` on all 3 red paths, HTML escaping, `'info'` ledger severity |
| `HomeLabAI` | `51153b8` | `118.4` | `[AGY:PRIMARY]` | Pre-arm Holiday Travel window (`2026-12-13T18:00:00-08:00` → `2027-01-02T23:59:59-08:00`) & restart `lab-attendant.service` |

### 4.2 Live `BKM-024` Verification Matrix
1. **Negative Proof (Local Defect Inside Active Maintenance Window):** Running live watchdog under an active maintenance window while `lab-attendant.service` had stale `boot_commit` (`13ef358` vs `abfdb3c`) produced `remote_quorum_only=false`, refused suppression, emitted `overall_status="DEGRADED"`, exited `2`, and triggered the pager — empirically proving `BKM-062` local failures are never masked.
2. **Positive Proof (Live Blocked-Peer Travel Rehearsal — Oracle Glaring #1):** After restarting `lab-attendant.service` at `boot_commit=51153b8`, armed temporary active window + `iptables -I OUTPUT -d 192.168.1.26,192.168.1.46 -j DROP` (with `trap` + 240s `systemd-run` dead-man timer):
   - `REHEARSAL_EXIT=0`, `ELAPSED_SEC=150` (within `200.0s` subprocess timeout)
   - `OVERALL_STATUS=MAINTENANCE`, `PASSED_CHECKS=9/10`, `DISCREPANCIES=[]`
   - `PROBE_CHECK`: `remote_quorum_only=true`, `suppressed=true`, `detail="[MAINTENANCE SUPPRESSED] Status: DEGRADED, Critic Score: 0.00, Latency: 0.95ms (exit 1; sovereign_quorum=False; Triage succeeded, but no genuine online judicial score was recorded)"`
   - `PAGER_WD_BEFORE=0` → `PAGER_WD_AFTER=0` (zero pager alerts fired)
   - Immediately unblocked and verified `KENDER_11434_AFTER=200`.
3. **Normal Pre-Departure State Restored:** Restored committed future-dated travel window (`--maintenance-status` → `SCHEDULED`), ran live unblocked `standalone_accountability_watchdog.py --json` → **`PASS` (`10/10`, `discrepancies=[]`)**, ran `build_site.py` (JS lint clean, `494/494` feature links verified, `www_deploy/data` absent), and confirmed live `http://127.0.0.1:9001/status.html` serves `setSentryBannerStyle` and `[HEALTH: MAINTENANCE]`.
4. **Post-Sprint Adversarial Oracle Sweep (`BKM-061`):** `ses_d9efbbe7effe5weI7rom3IdtNr` returned **`PASS_WITH_NOTES`** with zero code defects; all 3 operational/truncation notes closed with live evidence above.

### 4.3 Operator Quick-Reference CLI Commands
- **Check state:** `/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/python3 /home/jallred/Dev_Lab/HomeLabAI/src/infra/standalone_accountability_watchdog.py --maintenance-status`
- **Clear early (if returning early):** `... --maintenance-clear`
- **Set/extend window:** `... --maintenance-set --days 5 --reason "Extended travel"` (or `--starts-at ... --ends-at ...`)


---

## Phase 2: Delegation Harness Hygiene (`B.1`/`B.3`/`B.4`/`B.5`), Port 8000 Audit (`A.2`) & M5 Air Multi-File Reasoning Forensics (`A.1`) (`2026-12-10`)

> **Phase Status:** `✅ LIVE FIXES CERTIFIED & FORENSIC EXPERIMENTS COMPLETE` *(Operator Directive: document live fixes & approved tasks directly into a new phase of Sprint 118.0 per `BKM-081`; no delegation used to fix `delegate.py`.)*

### §5. Live Fixes Applied & Verified

| ID | Target | Change | Verification |
| :--- | :--- | :--- | :--- |
| **B.1** | `~/.config/rtk/config.toml` | Added `exclude_commands = ["grep", "rg", "egrep", "fgrep"]` under `[hooks]` so `rtk` keeps token compression for `git`/`pytest`/`ls` without stripping `grep`/`rg` line text to `636:0:`. | `rtk rewrite "grep -rn foo bar.py"` → `RC=1` (unchanged); `rtk rewrite "rg foo bar.py"` → `RC=1` (unchanged); `rtk rewrite "git status"` → `rtk git status` (`RC=3`). |
| **B.3** | `HomeLabAI/src/tests/delegate.py` | Added `_WATCHDOG_ABORT_TRIGGERED` guard checked **ahead of** `if post_result is not None:` (and blocking `_is_oracle_escalation_abort`), preventing partial HTTP 200 OpenCode abort responses from running post-verification or exiting `0`; logs explicit `"DEAD_AIR_TIMEOUT"` ledger status and exits `1`. | `test_b3_watchdog_abort_blocks_oracle_false_positive_and_exists_in_delegate` (`12/12` pytest PASS in `0.26s`). |
| **B.4** | `HomeLabAI/src/tests/delegate.py` | Replaced naive `<120s` file check with `_should_trigger_oracle_file_fallback(oracle_file, start_time, agent)` requiring `agent == "atlas"` AND `mtime >= dispatch_start_time` (plus `dispatch_start_time` gate in `_is_oracle_escalation_abort`). Keeps `oracle_request.json` inspectable on disk until overwritten by a new ask and makes parallel `--mode oracle` / `--mode cloud` workers immune to cross-kills. | `test_b4_oracle_file_fallback_epoch_and_agent_isolation` (`12/12` pytest PASS). |
| **B.5** | `HomeLabAI/src/tests/delegate.py`, `HomeLabAI/docs/Protocols.md` (`BKM-080`), `Portfolio_Dev/FeatureTracker.md` (`FEAT-656`) | Added `_save_paused_session` (writes both `paused_session_<session_id>.json` and latest `paused_session.json`), `_load_paused_session_for_resume` (loads only session-matched metadata when `--resume <sid>` is passed), and `_merge_resume_params` (explicit CLI flags always override cached values); fixed `--mode cloud` resume agent/prompt handling. | `test_b5_session_keyed_paused_session_and_cli_override_precedence` (`12/12` pytest PASS) + live `delegate.py --show-ledger` smoke test + `py_compile` clean. |

### §6. Forensic Findings & Controlled Silicon Experiments

#### 6.1 Port `8000` Silent Green Lie in `refine_wisdom.py` (`A.2`)
* Checked `Portfolio_Dev/dna/wisdom_data.json`: `mtime = 2026-12-03 02:50:52 PST` (**zero cards refined since Dec 3**, `489/492` cards still have `refinement_version < 2`).
* Checked `/tmp/nightly_forge_step.log` (`Dec 6–10`): `[WISDOM_REFINE_START]` → `[WISDOM_REFINE_COMPLETE] returncode=0` in `5.0–8.5s` every night!
* **Why we never saw an error:** `nightly_forge.py:907` runs `refine_wisdom.py` with `capture_output=True` and never prints `res.stderr`; `refine_wisdom.py:303-305` caught `ConnectionRefusedError` on `192.168.1.46:8000` (loopback-only since oMLX v0.8.5), returned `False`, and exited `0`. Repointing `refine_wisdom.py` to Headroom `192.168.1.46:8002` + `model: "default"` remains tracked on Dropped Thread `D:`.

#### 6.2 M5 Air Multi-File L3 Failure Root Cause & 9-Cell Controlled Experiment (`A.1`)
* **Historical Autopsy (`opencode.db` + `/tmp/delegate_story_117*.log`):**
  * `ses_dbb0f75cbffevVNQmikG2Tsvni` (`116.23`): burned **`24,574` reasoning tokens** (`65,179` chars, ending in an infinite `<div` bullet repetition loop) for `977.9s` (`16.3m`) until hitting `opencode.json`'s `limit.output = 24576` (`finish=length`, `output=2`).
  * `117.31B R2` (`602s`) & `117.32 R1` (`601s`): TCP socket to `:8002` stayed `ESTAB` streaming an unbounded `<think>` spiral until `delegate.py:2401`'s `600s` silicon-active ceiling expired and aborted parent+child.
* **Live Controlled Matrix on `http://192.168.1.46:8002/v1/chat/completions` (`Tess-4.5-26B-A3B-oQ3e` + `dflash2`, `max_tokens=2048` safety cap):**

| Trial | Prompt / Treatment | Wall | TTFT | Decode | Prompt Tok | Comp Tok | Reas Tok | Finish | Tool Calls |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: |
| `E1A` | Clean 3-file patch, **no `reasoning_effort`** | `20.2s` | `0.70s` | `37.4 t/s` | `324` | `547` | `291` | `tool_calls` | `3` |
| `E1B` | Clean 3-file patch, `reasoning_effort="minimal"` | **`7.7s`** | `0.68s` | `41.4 t/s` | `324` | `288` | **`44`** | `tool_calls` | `3` |
| `E2A` | **27.3k** context (cold), no `reasoning_effort` | `45.3s` | `37.78s` | `38.5 t/s` | `27,326` | `286` | `42` | `tool_calls` | `3` |
| `E2B` | **27.3k** context (KV-warm), `reasoning_effort="minimal"` | **`9.0s`** | **`2.13s`** | `41.5 t/s` | `27,326` | `281` | **`37`** | `tool_calls` | `3` |
| `E3A` | Ambiguous 3-file trap, **no `reasoning_effort`** (`rp=1.0`) | `63.5s` | `0.97s` | `32.8 t/s` | `410` | `2048` | **`2046`** | **`length`** | **`0`** |
| `E3B` | Ambiguous 3-file trap, `reasoning_effort="minimal"` + `pp=0.5` | **`14.1s`** | `1.05s` | `32.4 t/s` | `410` | `421` | `247` | `tool_calls` | **`2`** |
| `E4A` | Ambiguous 3-file trap, **`reasoning_effort="minimal"` ONLY** | **`11.5s`** | — | `35.9 t/s` | `410` | `405` | **`231`** | `tool_calls` | **`2`** |
| `E4B` | Ambiguous 3-file trap, `presence_penalty=0.5` ONLY (no effort) | `64.5s` | — | `32.1 t/s` | `410` | `2048` | **`2046`** | **`length`** | **`0`** |
| `E4C` | Ambiguous 3-file trap, `repetition_penalty=1.08` ONLY (no effort) | `61.8s` | — | `33.5 t/s` | `410` | `2048` | **`2046`** | **`length`** | **`0`** |

* **Root-Cause Conclusion:** Multi-file context size is **NOT** the bottleneck (`27.3k` tokens prefilled in `2.13s` warm / `37.8s` cold and emitted 3 tool calls in `9.0s`). The root cause is an **unbounded `<think>` reasoning spiral** whenever a multi-file blueprint has friction/ambiguity AND OpenCode omits `reasoning_effort` on the wire (`oh-my-openagent.json` sets camelCase `reasoningEffort: "minimal"`, which `@ai-sdk/openai-compatible` does not forward; `opencode.json` omits `reasoning_effort` from `provider.my-m5-mlx.models.default.options` and sets `limit.output = 24576`; `control_api.py:77-80` only defaults `reasoning_effort = "minimal"` for `wants_suppress` or `response_format`, not tool-calling requests). Scaling `E3A`'s `2046/2048` spiral (`63.5s`) to `limit.output = 24576` reproduces the exact `601s–978s` hangs observed in Sprints 116–117.


### §7. Follow-Up Live Fixes Applied (`A/B.2` Anti-Loop Knobs & `D` `refine_wisdom.py` `:8002` Repoint — `2026-12-10 12:54 PST`)

| ID | Target | Change | Live Verification (`BKM-024`) |
| :--- | :--- | :--- | :--- |
| **A / B.2 (z87)** | `~/.config/opencode/opencode.json` | Added `"doom_loop": "deny"` to global `permission`, `"maxSteps": 14` to `Sisyphus-Junior`/`sisyphus-junior`/`Hephaestus`/`hephaestus`, `"reasoning_effort": "minimal"` to `provider.my-m5-mlx.models.{default,Tess-4.5-26B-A3B-oQ3e}.options`, and lowered `limit.output` from `24576` → `6144`. | `systemctl --user restart opencode-core.service` → `active`, `http://127.0.0.1:4097/session` `HTTP 200` (zero `opencode.json` schema errors). |
| **A / B.2 (M5 Air repo)** | `/home/jallred/M5-Local-oMLX/control_api.py` | Updated `normalize_chat_payload()` (`L79`) so tool-calling requests (`bool(data.get("tools"))`) lacking an explicit `reasoning_effort` default to `"minimal"` while preserving explicit efforts (`high`/`medium`/`low`). | `py_compile` clean + `CONTROL_API_TESTS=PASS`; **deployed & restarted on M5 Air** → live `BKM-024` verification of the exact `E3A` ambiguous 3-file trap with **NO client `reasoning_effort`** dropped from `63.5s / 2046 reas / fin=length / 0 tool_calls` to **`14.0s / 0.08s TTFT / 35.9 tok/s / 323 reas / fin=tool_calls / 2 tool_calls`**. |
| **D (`refine_wisdom.py`)** | `Portfolio_Dev/field_notes/refine_wisdom.py` | Repointed `is_m5_air_reachable()` and `call_m5_air_qwen()` from loopback-only `192.168.1.46:8000` (`Qwen3.8-27B-4bit`) to Headroom LAN gateway `192.168.1.46:8002` (`model: "default"`, `reasoning_effort: "minimal"`, `compress: false`, `max_tokens: 1200`, `Authorization: Bearer mlx`). | `test_accountability_matrix_unit.py` `9/9` PASS (`2.05s`) + live `refine_wisdom.py --dry-run --id WIS-003` refined `[WIS-003]` in `18.5s` against live M5 Air `:8002` (first successful refinement since Dec 3). |

---

## Phase 3: `LOOP-005` Unambiguous Prep — Turn-Artifact Cache, Test Isolation & Ledger Sync (`2026-12-10` — AFK `BKM-086`)

> **Scope:** Execute the 3 zero-ambiguity prep fixes while keeping all architectural design forks (consumer/actuator design, autonomous Judge `< 0.70` wiring, `BKM-015` LLM-grounded attribution, and `STAGED → ACTIVE` promotion) parked in `TODO-017` (`00_FEDERATED_STATUS.md`) for `/grill-me`.

### §8. Phase 3 Pre-Flight Grounding (`BKM-082`) & AFK Checklist (`BKM-086 §1.1`)

#### 8.1 Silicon Reachability Pre-Check (`2026-12-10 13:09 PST`)

| Endpoint | Physical Target | Result | Latency |
| :--- | :--- | :---: | ---: |
| **Kender Ollama** | `http://192.168.1.26:11434/api/tags` | `HTTP 200` | `130ms` |
| **M5 Air Headroom** | `http://192.168.1.46:8002/v1/models` | `HTTP 200` | `26ms` |
| **OpenCode Core** | `http://127.0.0.1:4097/global/health` | `HTTP 200` | `1.2ms` |
| **ChromaDB** | `http://127.0.0.1:8001/api/v2/heartbeat` | `HTTP 200` | `0.6ms` |
| **Foyer Daemon** | `http://127.0.0.1:8765/health` (`lab-attendant.service`: `active`) | `HTTP 200` | `0.6ms` |

#### 8.2 Pre-Flight Mistakes Avoided Ledger (`BKM-081`)
1. **Python Truthiness Fallback Trap (`cognitive_hub.py:4403`):** `artifacts = dict(turn_artifacts or getattr(self, "last_turn_artifacts", {}) or {})` treats an explicit empty dict `{}` (returned on a `request_id` cache miss) as falsy and silently falls back to `self.last_turn_artifacts` (a *different* turn's artifacts!). Must check `if turn_artifacts is not None:` instead of `or`.
2. **Confirmed Live Cross-Turn Contamination:** In live `Portfolio_Dev/field_notes/data/negative_exemplars.json`, real downvotes `UI_z39exc` (`"How are you guys?"`) and `UI_07v0kn` (`"any dreams?"`) were both stamped with `step_artifacts.request_id = "UI_4wxyw0"` (an unrelated WYWO turn) because `router.py:1723` read `last_turn_artifacts` without checking `request_id`.
3. **Production Data Pollution by Unit Tests:** `HomeLabAI/src/tests/test_foyer_feedback.py` isolates `FEEDBACK_LEDGER_PATH` but NOT `negative_exemplars.json`, so every pytest run appends fake `r2` and `r_down` rows into production `Portfolio_Dev/field_notes/data/negative_exemplars.json`.
4. **Backward Compatibility (`CognitiveHub.__new__` in tests):** Existing unit tests in `test_step_trace_attribution.py` construct `hub = CognitiveHub.__new__(CognitiveHub)` without running `__init__`, so `cache_turn_artifacts()` / `get_turn_artifacts()` must lazily initialize `self._turn_artifacts_cache` via `getattr` rather than assuming `__init__` ran, and must keep `self.last_turn_artifacts` synced to the newest cached entry.
5. **No Premature `STAGED → ACTIVE` Flip:** `LOOP_LEDGER.md` must stay `STAGED` until `TODO-017` `/grill-me` closes the consumer loop (`BKM-024`).

#### 8.3 Phase 3 AFK Operational Checklist (`BKM-086 §1.1`)
- [x] Silicon Reachability & Dispatch Port Pre-Check (`13:09 PST` — Kender `:11434`, M5 Air `:8002`, OpenCode `:4097`, ChromaDB `:8001`, Foyer `:8765` all `HTTP 200`)
- [x] Story 118.5: Pre-Flight Adversarial Cloud Oracle Audit (`[ORACLE]` — `ORACLE_REVIEW_SPRINT_118_PH3.md`, Verdict: `PASS_WITH_MODIFICATIONS`, all 7 findings folded into §9)
- [x] Story 118.6: Bounded `request_id`-Keyed Turn Artifact Cache + `NEGATIVE_EXEMPLARS_PATH` Constant (`[SWARM:LOCAL]` — `HomeLabAI` `1d5c2a3`, Round 1 + Round 2 L1 polish, `11/11` pytest green)
- [x] Story 118.7: Feedback Unit Test & Live E2E Probe Isolation (`[SWARM:LOCAL]` — `HomeLabAI` `402b7d1`, Round 1 first-pass green, `17/17` combined pytest, zero prod writes)
- [x] Story 118.8: Sanitize `negative_exemplars.json`, Sync `LOOP_LEDGER.md`, Live `BKM-024` Certification & `BKM-007` Heads-Up Report (`[AGY:PRIMARY]` — `boot_commit=402b7d1`, `state=OPERATIONAL`, `2.29ms` live probe verified & cleaned)

---

### §9. Phase 3 Sprint Stories (4-Anchor Specification — `BKM-043`, Oracle-Hardened)

#### Story 118.5: Pre-Flight Adversarial Cloud Oracle Audit (`BKM-061`)
* **Delegation Tag:** `[ORACLE]` (`python3 HomeLabAI/src/tests/delegate.py --mode oracle --dir Portfolio_Dev`)
* **Result:** `PASS_WITH_MODIFICATIONS` (`ses_d9e343536ffebKraPIYNvckDit`, `88.0s`, saved to `ORACLE_REVIEW_SPRINT_118_PH3.md`). All 7 findings folded into Stories `118.6`–`118.8` below.

#### Story 118.6: Bounded `request_id`-Keyed Turn Artifact Cache & `NEGATIVE_EXEMPLARS_PATH` Constant
* **Delegation Tag:** `[SWARM:LOCAL]` (`--mode local --dir HomeLabAI`)
* **Anchor 1 (Target Files & Line Numbers):**
  * `HomeLabAI/src/logic/cognitive_hub.py` (`L716-760` `record_negative_exemplar`, `L1118-1135` `__init__`, `L4372-4410` `last_turn_artifacts` & `step_trace_attribution`)
  * `HomeLabAI/src/v5/foyer/router.py` (`L1720-1742` `handle_feedback` step-trace lookup, `L5472-5479` MLX judge `raw_bedrock` lookup)
  * `HomeLabAI/src/tests/test_step_trace_attribution.py` (`L1-119`, append new cache/lookup unit tests)
* **Anchor 2 (Verification Command):**
  * `/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest HomeLabAI/src/tests/test_step_trace_attribution.py -v`
* **Anchor 3 (Verbatim Code Specs — Oracle-Hardened):**
  1. In `HomeLabAI/src/logic/cognitive_hub.py`:
     - Add module constant immediately above `record_negative_exemplar`:
       `NEGATIVE_EXEMPLARS_PATH = os.path.expanduser("~/Dev_Lab/Portfolio_Dev/field_notes/data/negative_exemplars.json")`
       and inside `record_negative_exemplar(...)` replace hardcoded `os.path.expanduser(...)` with `target_path = output_path or NEGATIVE_EXEMPLARS_PATH`.
     - In `CognitiveHub.__init__` (`L1118-1135`), initialize `self._turn_artifacts_cache = OrderedDict()` (`from collections import OrderedDict, defaultdict, deque`) and `self._turn_artifacts_max_size = 20`.
     - Add two methods to `CognitiveHub` right above `step_trace_attribution`:
       ```python
       def cache_turn_artifacts(self, request_id: str, artifacts: dict) -> dict:
           """[FEAT-671 / LOOP-005] Store turn artifacts in a bounded LRU cache keyed by request_id."""
           from collections import OrderedDict
           cache = getattr(self, "_turn_artifacts_cache", None)
           if cache is None:
               cache = OrderedDict()
               self._turn_artifacts_cache = cache
           try:
               max_size = int(getattr(self, "_turn_artifacts_max_size", 20))
           except (TypeError, ValueError):
               max_size = 20
           entry = dict(artifacts or {})
           req_key = str(request_id or entry.get("request_id") or "").strip()
           if req_key:
               entry["request_id"] = req_key
               cache[req_key] = entry
               cache.move_to_end(req_key)
               while len(cache) > max(0, max_size):
                   cache.popitem(last=False)
           self.last_turn_artifacts = entry
           return entry

       def get_turn_artifacts(self, request_id: str | None) -> dict:
           """[FEAT-671 / LOOP-005] Exact request_id lookup; never returns a different turn's artifacts."""
           req_key = str(request_id or "").strip()
           if not req_key:
               return {}
           cache = getattr(self, "_turn_artifacts_cache", None)
           if cache and req_key in cache:
               return dict(cache[req_key])
           last_art = getattr(self, "last_turn_artifacts", None)
           if isinstance(last_art, dict) and str(last_art.get("request_id") or "").strip() == req_key:
               return dict(last_art)
           return {}
       ```
     - At `cognitive_hub.py:4373`, replace `self.last_turn_artifacts = { ... }` with `self.cache_turn_artifacts(request_id, { ... })`.
     - At `cognitive_hub.py:4403`, fix the falsy `{}` fallback bug:
       ```python
       if turn_artifacts is not None:
           artifacts = dict(turn_artifacts)
       else:
           artifacts = dict(getattr(self, "last_turn_artifacts", {}) or {})
       ```
  2. In `HomeLabAI/src/v5/foyer/router.py`:
     - At `L1721-1723`, replace blind `last_turn_artifacts` read with exact `request_id` lookup:
       ```python
       turn_artifacts = payload.get("turn_artifacts")
       if turn_artifacts is None and hasattr(self, "cognitive"):
           if hasattr(self.cognitive, "get_turn_artifacts"):
               turn_artifacts = self.cognitive.get_turn_artifacts(record["request_id"])
           else:
               last_art = getattr(self.cognitive, "last_turn_artifacts", {}) or {}
               turn_artifacts = dict(last_art) if last_art.get("request_id") == record["request_id"] else {}
       ```
     - At `L5473-5476`, upgrade `raw_bedrock` lookup with exact match guard:
       ```python
       cog = getattr(self, "cognitive", None)
       if cog is not None and hasattr(cog, "get_turn_artifacts"):
           matched_artifacts = cog.get_turn_artifacts(request_id)
       else:
           last_art = getattr(cog, "last_turn_artifacts", {}) or {}
           matched_artifacts = last_art if last_art.get("request_id") == request_id else {}
       raw_bedrock = matched_artifacts.get("bedrock_payload", "") if matched_artifacts else ""
       ```
  3. In `HomeLabAI/src/tests/test_step_trace_attribution.py`:
     - Add tests verifying: (a) `cache_turn_artifacts` / `get_turn_artifacts` returns exact matching turn even after newer turns are cached, (b) missing/evicted `request_id` returns `{}` and never leaks another turn's artifacts, (c) bounded eviction at `max_size = 20` evicts oldest entry and re-caching an existing `request_id` refreshes LRU recency via `move_to_end`, (d) discriminating assertion: set `hub.last_turn_artifacts` to Stage-3-shaped artifacts (`candidate_count=2, kept_ids=[], drop_ids=[1, 2], vibe="TECHNICAL"`), call `hub.step_trace_attribution({})`, and assert `defect_stage == "STAGE_5_VOICE_DRIFT"` with `confidence == 0.60` (NOT `STAGE_3_FALSE_DROP`).
* **Anchor 4 (DNA Links):** `[FEAT-671]`, `[FEAT-638]`, `[LOOP-005]`, `[BKM-035]`, `[BKM-086]`

#### Story 118.7: Feedback Unit Test & Live E2E Probe Isolation (`negative_exemplars.json`)
* **Delegation Tag:** `[SWARM:LOCAL]` (`--mode local --dir HomeLabAI`)
* **Anchor 1 (Target Files & Line Numbers):**
  * `HomeLabAI/src/tests/test_foyer_feedback.py` (`L28-65` fixtures, `L190-198` end of file)
  * `HomeLabAI/src/debug/test_live_handover_e2e.py` (`L19-106`)
* **Anchor 2 (Verification Command):**
  * `/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest HomeLabAI/src/tests/test_foyer_feedback.py -v`
* **Anchor 3 (Verbatim Code Specs — Oracle-Hardened):**
  1. In `HomeLabAI/src/tests/test_foyer_feedback.py`:
     - Add fixture `mock_negative_exemplars_path` (temp `.json` file cleaned up on teardown) and wire it into `test_app` so ALL tests patch `logic.cognitive_hub.NEGATIVE_EXEMPLARS_PATH` inside `try...finally` (mirroring `FEEDBACK_LEDGER_PATH`).
     - Add async test `test_downvote_isolates_exemplars_and_prevents_cross_turn_artifact_leak(test_app, feedback_handler, mock_negative_exemplars_path)` that instantiates `hub = CognitiveHub.__new__(CognitiveHub)`, attaches `feedback_handler.__self__.cognitive = hub`, caches `"UI_older"` and `"UI_newer"`, posts `DOWN` for `"UI_unmatched"` and `"UI_older"`, and asserts: (a) exemplar rows are written to `mock_negative_exemplars_path` (zero writes to prod), (b) `"UI_unmatched"` records `step_artifacts == {}` (no cross-turn bleed from `"UI_newer"`), and (c) `"UI_older"` records `"UI_older"`'s exact `step_artifacts`.
     - Add offline unit test `test_cleanup_probe_exemplar_removes_only_matching_probe_row(tmp_path)` importing `cleanup_probe_exemplar` from `debug.test_live_handover_e2e` and verifying it removes strictly the target `(request_id, ts)` row atomically while preserving all other rows.
  2. In `HomeLabAI/src/debug/test_live_handover_e2e.py`:
     - Add pure helper `cleanup_probe_exemplar(exemplars_path: str, request_id: str, stamped_ts: float | None = None, min_ts: float | None = None) -> bool` that reads `exemplars_path`, removes at most the matching probe row (`entry.get("request_id") == request_id` and matching `stamped_ts` or `ts >= min_ts`), and atomically writes via a unique tmp filename (`f"{exemplars_path}.cleanup.{os.getpid()}.tmp"` + `fsync` + `os.replace`).
     - In `run_live_e2e_certification()`, wrap the POST `/feedback` + assertion block in `try...finally:` that calls `cleanup_probe_exemplar(EXEMPLARS_PATH, "live-cert-108", stamped_ts=captured_ts, min_ts=run_start_ts - 5)` inside a guarded `try/except` so cleanup errors never mask original test failures.
* **Anchor 4 (DNA Links):** `[FEAT-671]`, `[LOOP-005]`, `[BKM-024]`, `[BKM-086]`

#### Story 118.8: Live Data Sanitization, `LOOP_LEDGER.md` Sync, Daemon Restart & `BKM-024` Certification
* **Delegation Tag:** `[AGY:PRIMARY]`
* **Anchor 1 (Target Files):**
  * `Portfolio_Dev/field_notes/data/negative_exemplars.json` — Filter-based sanitization: remove rows where `request_id in {"live-cert-108", "r2", "r_down"}`; explicitly null `step_artifacts` to `{}` on any preserved real row whose `step_artifacts.get("request_id")` mismatches `entry["request_id"]` (cleans the confirmed `UI_4wxyw0` cross-turn contamination on `UI_z39exc` & `UI_07v0kn` while preserving real user queries/responses/timestamps), write atomically via unique tmp file, and log pre/post counts.
  * `Portfolio_Dev/field_notes/data/LOOP_LEDGER.md` (`L51`): replace retired `.round_table_evals.json` with `judge_backpressure.jsonl` / `step_entailment_audit`; keep `Lifecycle State: STAGED`.
* **Anchor 2 (Verification Commands):**
  * Full offline pytest (`--noconftest` on `test_step_trace_attribution.py` + `test_foyer_feedback.py`)
  * Restart live `lab-attendant.service` and assert `boot_commit == HEAD` via `http://127.0.0.1:8765/status` (`FEAT-524`)
  * Live `BKM-024` probe against `http://127.0.0.1:8765/feedback` confirming unmatched `request_id` records `step_artifacts: {}` without cross-turn leak, followed by atomic cleanup of both the probe row in `negative_exemplars.json` AND the probe lines appended to `validation_ledger.jsonl` (zero probe residue!)
  * `build_site.py` + ChromaDB `sprint_dna` sync + Sprint 118.0 Phase 3 closure + `BKM-007` Heads-Up Report
* **Anchor 4 (DNA Links):** `[LOOP-005]`, `[FEAT-671]`, `[FEAT-524]`, `[BKM-024]`, `[BKM-007]`, `[Law-12]`

---

### §10. Phase 3 Execution Ledger & Live `BKM-024` Certification Telemetry (`2026-12-10 13:46 PST`)

| Story | Tier | Commit | Verification Result |
| :--- | :---: | :--- | :--- |
| **118.5** | `[ORACLE]` | `Portfolio_Dev` `041d8167` | `PASS_WITH_MODIFICATIONS` (`ses_d9e343536ffebKraPIYNvckDit`, `88.0s`); all 7 findings folded into §9 (`ORACLE_REVIEW_SPRINT_118_PH3.md`). |
| **118.6** | `[SWARM:LOCAL]` | `HomeLabAI` `1d5c2a3` | `Atlas` 4090 + `Sisyphus-Junior` M5 Air (`ses_d9e31c2baffekD68ogEqamPhfc`, R1 + R2 L1 edge-case polish): `11/11` pytest green (`test_step_trace_attribution.py`, `0.10s`). |
| **118.7** | `[SWARM:LOCAL]` | `HomeLabAI` `402b7d1` | `Atlas` 4090 + `Sisyphus-Junior` M5 Air (`ses_d9e23750fffevNzhRs4MArQFkN`, Round 1 first-pass): `17/17` combined pytest green (`test_step_trace_attribution.py` + `test_foyer_feedback.py`), prod `negative_exemplars.json` mtime unchanged (`1796721078`). |
| **118.8** | `[AGY:PRIMARY]` | `Portfolio_Dev` (closure) | Sanitized `negative_exemplars.json` (`11 → 3` genuine `UI_*` rows; purged 8 synthetic debris rows; nulled cross-turn `UI_4wxyw0` bleed on `UI_z39exc` & `UI_07v0kn`); updated `LOOP_LEDGER.md:51` (`STAGED` preserved); restarted `lab-attendant.service` → `state=OPERATIONAL`, `boot_commit=402b7d1`; live `POST /feedback` probe (`live-cert-118-ph3`, `2.29ms`) verified `step_artifacts == {}` and atomically cleaned both `negative_exemplars.json` (`1` row) and `foyer_feedback_ledger.jsonl` (`4` lines). |

---

## Phase 4: Telemetry, Delegation Graphs & `status.html` Consolidation (Narrative Phase — No Stories Until Roll-Up) (`2026-12-10 15:52 PST`)

> **Mode:** Heads-Up Architectural Discovery & Narrative Tracking (`BKM-081` / `BKM-064`). Stories/tasks intentionally deferred until design alignment and roll-up.

### §11. Sprint Narrative: Telemetry & Dashboard Archaeology + Oracle Consultation

#### Lane 1 — `benchmarks.html`: Sovereign Swarm Token Trajectory (Stacked Bars + Deprecate Continuous Trend)
* **Sprint / DNA Provenance:**
  * `SPRINT_PLAN_SPR_113_0.md` (`Story 113.85`, Item `1.3`): Introduced the Canvas A/B toggle (`📈 Continuous Trend` vs `📊 Grouped Bars`) in `benchmarks.html:773-779` / `benchmarks.js:919-1070`.
  * `SPRINT_PLAN_SPR_116_0.md` (`HomeLabAI` `0b17ff3`, `Portfolio_Dev` `421d7fa8` & `a247ede0`): Replaced Grafana Panel 9's broken rolling-max plateau with native Grafana v12.3.1 `barchart` (`stacking: "normal"`, `groupingToMatrix` + `sortBy` + `organize` transformation enforcing bottom→top stack order `Local Silicon` → `Opencode Cloud` → `Fallback AGY`, `xTickLabelRotation: 0`, `xTickLabelSpacing: 50`, static `📊 Categorical (All Sprints · Stacked)` badge).
* **Current Gap:** Canvas `renderSwarmTokenChart()` still defaults to `📈 Continuous Trend` (`swarmChartMode = 'line'`), and its `📊 Grouped Bars` mode draws 3 side-by-side bars per sprint (`40 sprints × 3 tiers = 120` narrow ~8px bars) instead of matching Grafana Panel 9's single stacked bar per sprint (`40` clean stacks).

#### Lane 2 — Portraying & Stacking Aborted/Failed Runs (Delegation Oracle Consultation `Story 118.9`)
* **Oracle Session:** `ses_d9da25ec9ffe5wj3y9BnOKkNRW` (`openrouter/openrouter/free`, `126.8s`, read-only audit of `benchmarks.js`, `delegation_runs.json` [610 runs], `delegation_ledger.jsonl`, and `federated_benchmarks_dashboard.json`).
* **Key Empirical Findings:**
  * **`86/86` `ABORTED` runs (`DISPATCH_FAILED` / `API_ERROR` / `FAILURE`) have structurally `0` tokens**, yet burned **`1,367` wall-minutes** (more than all `356` `CERTIFIED` runs combined at `1,298` min). Tokens cannot encode aborts.
  * **`142/168` `ESCALATED` runs (`VERIFICATION_FAILED` + `COMPLETED_UNVERIFIED`) burned `10.4M` real tokens (`17%` of lifetime total)** — currently blended indistinguishably into productive token bars.
  * **Watch-outs:** (1) `AGY` `198/198` (`100%`) `SUCCESS` is a logging artifact (`--log-agy` only writes on completion); (2) `36/53` `DISPATCH_FAILED` durations are watchdog-censored at `1800s` (floor → tooltip-grade, not axis-grade); (3) `summary.successful_runs` (`451`) conflates `SUCCESS` (`356`) + `COMPLETED_UNVERIFIED` (`95`).
* **Oracle Recommendation:**
  1. Deprecate `Continuous Trend`; make **Stacked Bars (Sprint × Tier tokens)** matching Grafana Panel 9 the Canvas default.
  2. Use **solid vs. diagonal hatch** inside each tier stack to separate `CERTIFIED` tokens from `ESCALATED` wasted tokens.
  3. Add a **paired Outcome-Count subplot** directly below sharing the exact Sprint X-axis (`CERTIFIED` / `ESCALATED` / `ABORTED` run counts), with hover tooltips surfacing wasted wall-time minutes + raw status breakdown and a footnote noting `--log-agy` completion-only logging.

#### Lane 3 — `status.html` Tab Archaeology & Consolidation (`3.1`–`3.4`)
* **`3.1` `SYSTEM` Tab (`3e38f52d`, `2026-06-25`, `SPRINT_PLAN_SPR_34_0.md` Task `20.5` / `[FEAT-T20.5]`):**
  * Replaced legacy hidden Grafana `LOAD` (`panelId=2`) & `THERMAL` (`panelId=4`) gauges with a client-side raw `<canvas>` polling `/sys_metrics` every `5s` (`MAX_POINTS = 60` = 5 min window), wiped on tab switch (`_stopSysGraph()`), zero hover tooltips.
  * **7-Day Polling Math:** `7d @ 5s = 120,960` samples × 7 series = `846,720` values (far too heavy for client JSON/canvas). Meanwhile `pinky-status-01` Grafana panels (`MEMORY` `panelId=8`, `POWER / THERMAL` `panelId=6`, `NETWORK` `panelId=10`) ALREADY persist Prometheus/DCGM 7-day history with full interactive hover. A Grafana "System Overview" panel (or Prometheus `1m`/`5m` downsample = `2k–10k` pts) solves both persistence and hover cleanly.
* **`3.2` `LEDGER` Tab (`f4f90bfa`, `2026-05-10`, `[SPR-28.0]`):**
  * Renders a 60-row monospace table from `/telemetry_kpi?n=100` (`TIME | NODE | TTFT | TOK/S | TOKENS | POWER | J/TOK`) — exact same endpoint and columns duplicated inside `KPI`'s bottom `RECENT GENERATIONS` table.
  * **Live Clustering Evidence (`/telemetry_kpi?n=100`):** 100 samples span `33h` across 4 nodes (`pinky: 48`, `thought: 22`, `brain: 16`, `lab: 14`) with multi-hour idle voids (top inter-sample gap = `63,567s` / `17.7h`, plus multiple `3.5h` gaps). Linear wall-clock time compresses active bursts into unreadable vertical spikes; ordinal/turn-index X-axis (`#1..#N` with timestamp in tooltip) or session-compressed axis de-clusters cleanly. Strong candidate to relocate as a multi-node per-metric line graph under `benchmarks.html` → **Live Round Table** tab.
* **`3.3` `KPI` Tab (`211da1fc`, `2026-06-25`, `SPRINT_PLAN_SPR_34_0.md` Task `20.4` / `[FEAT-T20.4]`):**
  * Built from `/telemetry_kpi?n=100` to fuse streaming token metrics with DCGM GPU watts (`TTFT`, `THROUGHPUT`, `GPU POWER`, `J / TOKEN`, `SYNTHETIC TCO µ$`) as 5 sparkline cards + duplicate 15-row `LEDGER` table.
  * Complements `benchmarks.html` (which tracks per-model silicon curves) by giving a live operational **blended lab cost & efficiency pulse** on `status.html`; removing its duplicate bottom table and optionally adding a normalized multi-metric trend view keeps `status.html` clean without losing the 5 KPI cards.
* **`3.4` `RAG EVAL` Tab (`83be0638`, `2026-07-02`, Sprint `36` Phase 2 / `[FEAT-401]` Semantic Annealing Pipeline):**
  * Originally built to display `evaluate_rag.py` (`kender_audit` pass rate & keyword recall from `validation_ledger.jsonl`) plus "Pending Draft Insights (Rank < 4)" from `2022–2024.json`.
  * **Live Schema Pollution Discovery:** `validation_ledger.jsonl` (`296` rows) now mixes `55` legacy `kender_audit` RAG eval rows (mostly July 2026), **`166` LoRA training rows** (`final_loss`, `adapter_dir`), **`45` Fourth-Wall feedback intercepts**, and `30` raw rows — so `status.html:494` falsely counts all `211` non-RAG rows as `FAIL/ERRORS` (inflating error count to `249/296` and crushing Pass Rate to `5.7%`!).
  * Belongs out of `status.html` (operational uptime): strong fit for **`dna_forge.html`** (alongside Rank < 4 Draft Insights & DNA quality metrics) or **`research.html`** (alongside RSI Loops `LOOP-001`–`LOOP-006`) after filtering strictly by record type.

---

### §12. Phase 4 Roll-Up Audit (`BKM-097` / `BKM-077` / `BKM-086`) — Staged for AFK Approval

#### 12.1 Authoritative `ANCHOR_TRACK` Reconciliation Table (`BKM-077 §2` — 1:1 Swim Lane Parity)

| Swim Lane | Origin Prompt Summary | Agreed Architecture & Decisions | Mapped Story | Owner Tag | Status |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **Phase 4: `#0`** | Open Phase 4 narrative; forgo stories until roll-up | Phase 4 narrative logged in §11; rolled up into Stories `118.10`–`118.18` on explicit roll-up command (`BKM-097`). | `§11–§12` | `[AGY:PRIMARY]` | `DONE` |
| **Phase 4: `#1`** | Stack Sovereign Swarm Token Trajectory like Grafana; deprecate Continuous Trend | Mirror Grafana Panel 9 (`stacking: normal`, bottom→top `Local` → `Cloud` → `AGY`) on Canvas `renderSwarmTokenChart()`, solid (`CERTIFIED`) vs. diagonal hatch (`ESCALATED`), deprecate `📈 Continuous Trend` toggle. | **Story `118.12`** | `[SWARM:LOCAL]` | `DONE` |
| **Phase 4: `#2`** | Portray/stack aborts (red) & track local success rate improvement/degradation | Add paired `Local Swarm Reliability & Outcomes` chart directly below sharing the Sprint X-axis (`Local Silicon` default / `All Swarm` toggle): Green `CERTIFIED` / Amber `ESCALATED` / Red `ABORTED` stacked count bars + `0–100%` Success Rate overlay line + wasted-min tooltips + `--log-agy` footnote (grounded in Oracle `118.9`). | **Story `118.13`** | `[SWARM:LOCAL]` | `DONE` |
| **Phase 4: `#3.1`** | Fix `status.html` `SYSTEM` tab (no 5s client-only polling; match Prometheus/Grafana; `PERCENT` unification) | Replace ephemeral 5s client `<canvas>` with persisted Grafana `0–100%` `"System Triage (%)"` panel on `pinky-status-01` combining `CPU Load %`, `GPU Util %`, `GPU Mem Copy %`, `RAM %`, `VRAM %`, `Swap %`, and `PSI %` on one unified `%` axis across `1H/8H/24H/7D` with full hover. | **Story `118.14`** | `[SWARM:LOCAL]` | `DONE` |
| **Phase 4: `#3.2`** | Pivot `LEDGER` to `Decode Generation Efficiency`-style X/Y scatters under `benchmarks.html` Round Table tab | Rename `"Live Round Table Elapsed Time"` → `"Live Round Table Telemetry"`, quietly hide choppy Grafana Round Table panel (Canvas takes over), add sub-tabs: **`Elapsed Time`** (existing Canvas unchanged, default) \| **`Joules`** (`Total Joules vs. Output Tokens`, J/tok ray) \| **`TTFT`** (`TTFT ms vs. Output Tokens`, slope ray; `prompt_tokens` deferred to Dropped Thread `A:`) \| **`Watts`** (`tok/s vs. GPU Watts`, tok/s/W ray); retire redundant `LEDGER` tab from `status.html`; update `SCR-082` Playwright test. | **Story `118.11`** (backend) + **Story `118.15`** (UI) | `[SWARM:LOCAL]` / `[SWARM:CLOUD]` | `DONE` |
| **Phase 4: `#3.3`** | Keep spikey `1H–7D` blended multi-Y-axis timeline on `status.html`; rename `KPI` → `INFERENCE` | Rename `KPI` tab → **`INFERENCE`**, keep 5 sparkline cards, drop duplicate 15-row `RECENT GENERATIONS` table, add spikey wall-clock `1H–7D` blended multi-Y-axis timeline graph synced to `1H/8H/24H/7D` controls via `/telemetry_kpi?hours=`. | **Story `118.11`** (backend) + **Story `118.16`** (UI) | `[SWARM:LOCAL]` | `DONE` |
| **Phase 4: `#3.4`** | Move `RAG EVAL` to top of `dna_forge.html`; fix schema/draft bugs; run Oracle sweep | Dedicated Pre-Implementation Cloud Oracle sweep (`Story 118.10`); relocate to top of Review Cards tab in `dna_forge/templates/dna_forge.html` (source template!), fix `validation_ledger.jsonl` schema collision (splitting RAG vs. LoRA vs. feedback), surface live `judge_backpressure.jsonl` (`4,827` rows), fix hardcoded `2022–2024` draft scan (`__LAKEHOUSE_YEARS__`), inline expandable rows, normalize `validation_ledger.jsonl` perms (`600→644`), remove `RAG EVAL` tab from `status.html`. | **Story `118.10`** (`[ORACLE]`) + **Story `118.17`** (UI) | `[SWARM:ORACLE]` / `[SWARM:CLOUD]` | `DONE` |

#### 12.2 Pre-Flight Mistakes Avoided Ledger (`BKM-081` / `BKM-082`)
1. **Compiled Template Clobber Trap (`dna_forge.html`):** `Portfolio_Dev/field_notes/dna_forge.html` is compiled by `dna_forge_build.py` from `Portfolio_Dev/dna_forge/templates/dna_forge.html` (`+ dna_forge/js/dna_forge.js` & `dna_forge/css/dna_forge.css`). Editing the compiled output directly would be overwritten on the next `build_site.py` run.
2. **Stale vs. Live Telemetry Ledger Path:** Active `/telemetry_kpi` reads `HomeLabAI/logs/telemetry_ledger.jsonl` (`14,412` rows; `387` rows in trailing `7d`), NOT stale `HomeLabAI/data/telemetry_ledger.jsonl` (frozen June 2026).
3. **`SCR-082` Playwright Regression Trap:** `HomeLabAI/src/tests/test_benchmarks_elapsed_time_ui.py:29` asserts `button.tab-btn:has-text('LIVE ROUND TABLE ELAPSED TIME')`. Renaming the tab to `"Live Round Table Telemetry"` MUST update `SCR-082` in lockstep.
4. **Oracle `118.9` Data Pitfalls:** Never derive pass-rate from `summary.successful_runs` (`451` conflates `SUCCESS` + `COMPLETED_UNVERIFIED`), never put watchdog-censored `1800s` durations on a chart axis (tooltip-only), and always annotate `--log-agy`'s completion-only `100%` artifact.
5. **Grafana Container Provisioning Reload (`BKM-057` / `BKM-024`):** Editing `pinky_dashboard.json` on disk requires restarting `field_grafana` (and verifying live `HTTP 200` + Playwright `0` console errors on both `status.html` and `benchmarks.html`).

#### 12.3 Phase 4 AFK Operational Checklist (`BKM-086 §1.1`)
- [x] Pre-AFK Grounding Gap Resolution (`17:05 PST` — Ambiguity 1: `prompt_tokens` deferred to Dropped Thread `A:`; Ambiguity 2: live `/attendant/telemetry_kpi?hours=168` confirmed for internal `benchmarks.html`; Ambiguity 3: Story `118.10` Oracle to weigh 5th tab vs. inside Review Cards for `dna_forge.html`)
- [x] Silicon Reachability Pre-Check (`17:06 PST` — Kender `:11434` `124ms`, M5 Air `:8002` `31ms`, OpenCode `:4097` `1ms`, ChromaDB `:8001` `1ms`, Prometheus `:9090` `7ms`, Grafana `:3000` `2ms`, Foyer `:8765` `1ms` — all 7/7 `HTTP 200`)
- [x] Story `118.10`: Pre-Implementation Cloud Oracle Sweep — Phase 4 Plan + `3.4` (`RAG EVAL` → DNA Forge) Architecture (`[SWARM:ORACLE]` — `ORACLE_REVIEW_SPRINT_118_PH4.md`, Verdict: `PASS_WITH_MODIFICATIONS`, `ses_d9d5cb906ffeuIzEg30MF8tvtM`, `195.4s`; recommends top-of-Review-Cards placement for contextual adjacency + strict `validation_ledger.jsonl` type partitioning + verified `0–100%` PromQL)
- [x] Story `118.11`: Backend `/telemetry_kpi?hours=` Time-Windowing (`[SWARM:LOCAL]` — `HomeLabAI` `e8fd5a7`)
- [x] Story `118.12`: Lane `1` — Stacked Sovereign Swarm Token Trajectory + Deprecate Continuous Trend (`[SWARM:LOCAL]` — `Portfolio_Dev` `9707f348`)
- [x] Story `118.13`: Lane `2` — Paired Local Swarm Reliability & Outcomes Chart with Red Aborts & Success Rate % (`[SWARM:LOCAL]` — `Portfolio_Dev` `a630128c`)
- [x] Story `118.14`: Lane `3.1` — Persisted Grafana `0–100%` `System Triage (%)` Panel Replacing 5s Canvas (`[SWARM:LOCAL]` — `Portfolio_Dev` `4fd0fd62`)
- [x] Story `118.15`: Lane `3.2` — `Live Round Table Telemetry` Sub-Tabs (`Elapsed Time` / `Joules` / `TTFT` / `Watts` Scatters) + Retire `LEDGER` + Update `SCR-082` (`[SWARM:CLOUD]` — `Portfolio_Dev` `ccf5e242`, `HomeLabAI` `dc20c7b`)
- [x] Story `118.16`: Lane `3.3` — Rename `KPI` → `INFERENCE` + Spikey `1H–7D` Multi-Axis Blended Timeline (`[SWARM:LOCAL]` — `Portfolio_Dev` `f1a3996b`)
- [x] Story `118.17`: Lane `3.4` — Relocate & Repair `RAG EVAL` at Top of DNA Forge + Retire `status.html` Tab (`[SWARM:CLOUD]` — `Portfolio_Dev` `c307c435`)
- [x] Story `118.18`: Live Silicon & Daemon Certification (`lab-attendant`, `field_grafana`, Playwright DOM/Zero-Error Sweep, `SCR-082`, `build_site.py`, `sprint_dna` sync, `BKM-007` Heads-Up Report) (`[AGY:PRIMARY]`)

#### 12.4 Phase 4 Sprint Stories (4-Anchor Specification — `BKM-043`)

* **Story `118.10` (`[SWARM:ORACLE]`):** Pre-Flight Adversarial Cloud Oracle Audit (`BKM-061`) on Phase 4 (`Stories 118.11–118.18`) with dedicated third-eye deep dive on **Lane `3.4`** (`validation_ledger.jsonl` vs. `judge_backpressure.jsonl` vs. `evaluate_rag.py` lifecycle, top-of-Forge UX placement, and cross-page consistency). Output: `Portfolio_Dev/docs/sprints/active/ORACLE_REVIEW_SPRINT_118_PH4.md`.
* **Story `118.11` (`[SWARM:LOCAL]` — Backend Plumbing for `3.2` & `3.3`):**
  * *Anchor 1:* `HomeLabAI/src/v5/foyer/router.py` (`L4490-4515` `handle_telemetry_kpi`), `HomeLabAI/src/tests/test_telemetry_kpi_window.py` (new unit tests). *(Note: `prompt_tokens` plumbing deferred to Dropped Thread `A:` per operator directive.)*
  * *Anchor 2:* `/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest --noconftest HomeLabAI/src/tests/test_telemetry_kpi_window.py -v`
  * *Anchor 3:* Extend `handle_telemetry_kpi` to accept optional `?hours=<float>` (`0.1..168`, returning all samples with `timestamp >= now - hours*3600`, capped at `max_rows=1000`, backward-compatible with `?n=`).
  * *Anchor 4:* `[FEAT-T20.3]`, `[FEAT-641]`, `[BKM-024]`, `[WIS-015]`
* **Story `118.12` (`[SWARM:LOCAL]` — Lane `1`):**
  * *Anchor 1:* `Portfolio_Dev/field_notes/benchmarks.html` (`L772-795`, `L1077-1115`), `Portfolio_Dev/field_notes/benchmarks.js` (`L919-1115`).
  * *Anchor 2:* `node --check Portfolio_Dev/field_notes/benchmarks.js` + `build_site.py` JS lint gate.
  * *Anchor 3:* Remove `📈 Continuous Trend` button/branch; make Canvas `renderSwarmTokenChart()` default to single stacked bars per sprint (bottom→top `Local Silicon` `#3fb950` → `Opencode Cloud` `#f778ba` → `Fallback AGY` `#bc8cff`), split each tier solid (`CERTIFIED`) vs. diagonal hatch (`ESCALATED`), filter outlier sprint keys (`5`, `_116`, `_118`, `(none)`), add interactive hover tooltip.
  * *Anchor 4:* `[FEAT-496]`, `[FEAT-522]`, `[BKM-049]`
* **Story `118.13` (`[SWARM:LOCAL]` — Lane `2`):**
  * *Anchor 1:* `Portfolio_Dev/field_notes/benchmarks.html` (directly below `#swarm-token-chart`), `Portfolio_Dev/field_notes/benchmarks.js` (new `renderSwarmReliabilityChart(runs)` invoked from `loadDelegationRuns()`).
  * *Anchor 2:* `node --check Portfolio_Dev/field_notes/benchmarks.js` + `build_site.py` JS lint gate.
  * *Anchor 3:* Add paired canvas `#swarm-reliability-chart` sharing the exact Sprint X-axis with toggle `Local Silicon` (default) \| `All Swarm`: left Y-axis stacked run counts (Green `#3fb950` `CERTIFIED`, Amber `#d29922` `ESCALATED`, Red `#f85149` `ABORTED`), right Y-axis `0–100%` Success Rate line (`CERTIFIED / total`), hover tooltip with `N/M (X%)`, raw abort split (`DISPATCH_FAILED` vs. `API_ERROR`), wasted wall-minutes floor, and `--log-agy` completion-only footnote.
  * *Anchor 4:* `[FEAT-522]`, `[FEAT-552]`, `[BKM-049]`
* **Story `118.14` (`[SWARM:LOCAL]` — Lane `3.1`):**
  * *Anchor 1:* `Portfolio_Dev/monitor/grafana/provisioning/dashboards/pinky_dashboard.json` (new `panelId=12` `"System Triage (%)"`), `Portfolio_Dev/field_notes/status.html` (`L269`, `L285`, `L351-354`, `L674-820` retire client 5s canvas loop).
  * *Anchor 2:* `python3 -m json.tool Portfolio_Dev/monitor/grafana/provisioning/dashboards/pinky_dashboard.json > /dev/null` + `build_site.py` JS lint gate.
  * *Anchor 3:* Add persisted Grafana timeseries `panelId=12` (`unit: percent`, `min: 0`, `max: 100`) combining `hw_cpu_load_percent`, `DCGM_FI_DEV_GPU_UTIL`, `DCGM_FI_DEV_MEM_COPY_UTIL`, `RAM %`, `VRAM %`, `Swap %`, and `CPU/Mem/IO PSI %`; wire `status.html` `SYSTEM` tab to `updatePanel(12, this)` so `1H/8H/24H/7D` buttons and Grafana hover work natively; delete dead 5s `/sys_metrics` canvas poller.
  * *Anchor 4:* `[FEAT-099]`, `[FEAT-T20.5]`, `[FEAT-641]`, `[BKM-057]`
* **Story `118.15` (`[SWARM:CLOUD]` — Lane `3.2`):**
  * *Anchor 1:* `Portfolio_Dev/field_notes/benchmarks.html` (`L687-735` `#tab-delta-t`), `Portfolio_Dev/field_notes/benchmarks.js` (new scatter renderer reusing Theil-Sen median ray math), `Portfolio_Dev/field_notes/status.html` (`L270`, `L283`, `L349`, `L374-420` retire `LEDGER` tab), `HomeLabAI/src/tests/test_benchmarks_elapsed_time_ui.py` (`L28-31` update tab label assertion).
  * *Anchor 2:* `node --check Portfolio_Dev/field_notes/benchmarks.js` + `build_site.py` + `SCR-082` Playwright test.
  * *Anchor 3:* Rename tab & section heading `"Live Round Table Elapsed Time"` → `"Live Round Table Telemetry"`; quietly hide choppy Grafana Round Table toggle/embed (Canvas `#delta-t-chart` takes over); add 4 sub-tabs: **`Elapsed Time`** (unchanged Canvas, default) \| **`Joules`** (`Energy Efficiency: Total Joules vs. Output Tokens`) \| **`TTFT`** (`Prefill Efficiency: TTFT (ms) vs. Prompt/Input Tokens`) \| **`Watts`** (`Perf-per-Watt: Throughput (tok/s) vs. GPU Power (W)`), colored by node (`pinky`/`brain`/`thought`/`lab`) with Theil-Sen rays & hover tooltips; remove redundant `LEDGER` tab from `status.html`.
  * *Anchor 4:* `[FEAT-525]`, `[FEAT-T20.4]`, `[WIS-015]`, `[SCR-082]`
* **Story `118.16` (`[SWARM:LOCAL]` — Lane `3.3`):**
  * *Anchor 1:* `Portfolio_Dev/field_notes/status.html` (`L271`, `L274-279` `updateTime`, `L581-672` `showKpi` → `showInference`).
  * *Anchor 2:* `build_site.py` JS lint gate + live Playwright check on `status.html`.
  * *Anchor 3:* Rename `KPI` tab → **`INFERENCE`**; retain the 5 sparkline cards (`TTFT`, `THROUGHPUT`, `GPU POWER`, `J / TOKEN`, `SYNTHETIC TCO`); remove duplicate 15-row `RECENT GENERATIONS` table; render a spikey wall-clock multi-Y-axis blended timeline canvas right beneath the cards wired to `/attendant/telemetry_kpi?hours=<1|8|24|168>` and synced with `status.html`'s `1H/8H/24H/7D` time controls (interactive hover crosshair showing native units + clickable legend toggles).
  * *Anchor 4:* `[FEAT-T20.4]`, `[FEAT-641]`, `[WIS-015]`
* **Story `118.17` (`[SWARM:CLOUD]` — Lane `3.4`):**
  * *Anchor 1:* `Portfolio_Dev/dna_forge/templates/dna_forge.html` (`L30-55`), `Portfolio_Dev/dna_forge/js/dna_forge.js`, `Portfolio_Dev/dna_forge/css/dna_forge.css`, `Portfolio_Dev/field_notes/status.html` (`L272`, `L286`, `L352`, `L462-579` retire `RAG EVAL` tab).
  * *Anchor 2:* `python3 Portfolio_Dev/field_notes/dna_forge_build.py` + `build_site.py` JS lint & link gate.
  * *Anchor 3:* Incorporate Story `118.10` Oracle guidance; add top-of-Forge Quality / RAG Eval panel/tab in `dna_forge/templates/dna_forge.html`, fix `validation_ledger.jsonl` schema partitioning (RAG `kender_audit` vs. LoRA training vs. feedback), surface live `judge_backpressure.jsonl` health, replace hardcoded `2022–2024` draft scan with dynamic lakehouse scan, add inline expandable rows, and remove `RAG EVAL` tab from `status.html`.
  * *Anchor 4:* `[FEAT-401]`, `[FEAT-596]`, `[LOOP-004]`, `[LOOP-005]`
* **Story `118.18` (`[AGY:PRIMARY]`):** Restart `lab-attendant.service` & `field_grafana`, fix `validation_ledger.jsonl` perms (`600→644`), run live `BKM-024` probes (`/telemetry_kpi?hours=168`, Grafana `panelId=12`), run headless Playwright zero-error verification on `benchmarks.html`, `status.html`, `dna_forge.html` + `SCR-082`, run `build_site.py` + `sync_sprint_dna.py`, log `--log-agy`, and deliver `BKM-007` Heads-Up Report.

---

### §13. Phase 4 Execution Ledger & Live `BKM-024` Certification Telemetry (`2026-12-10 19:41 PST`)

| Story | Tier | Commit | Verification Result |
| :--- | :---: | :--- | :--- |
| **118.10** | `[SWARM:ORACLE]` | `Portfolio_Dev` `f1fe7343` | `PASS_WITH_MODIFICATIONS` (`ses_d9d5cb906ffeuIzEg30MF8tvtM`, `195.4s`); saved to `ORACLE_REVIEW_SPRINT_118_PH4.md` (top-of-Review-Cards Forge placement, strict `validation_ledger.jsonl` partitioning, verified `0–100%` PromQL, `SCR-082` alignment). |
| **118.11** | `[SWARM:LOCAL]` | `HomeLabAI` `e8fd5a7` | `Atlas` 4090 + `Sisyphus-Junior` M5 Air (R2 `--resume`): `/telemetry_kpi?hours=` (`0.1..168h`, `?max=` cap, backward-compat `?n=`), `5/5` `test_telemetry_kpi_window.py` + `6/6` `test_foyer_feedback.py` green. |
| **118.12** | `[SWARM:LOCAL]` | `Portfolio_Dev` `9707f348` | `Atlas` 4090 + `Sisyphus-Junior` M5 Air (R2 `--resume`): stacked Sprint×Tier Canvas bars (`Local` `#3fb950` → `Cloud` `#f778ba` → `AGY` `#bc8cff`), solid (`CERTIFIED`) vs. diagonal hatch (`ESCALATED`), outlier filter, deprecated `Continuous Trend`. |
| **118.13** | `[SWARM:LOCAL]` | `Portfolio_Dev` `a630128c` | `Atlas` 4090 + `Sisyphus-Junior` M5 Air (R1 first-pass): paired `#swarm-reliability-chart` (`Local Silicon` default \| `All Swarm`), Green/Amber/Red stacked counts + Cyan `0–100%` Success Rate line + wasted-min tooltip + `--log-agy` footnote. |
| **118.14** | `[SWARM:LOCAL]` | `Portfolio_Dev` `4fd0fd62` | `Atlas` 4090 + `Sisyphus-Junior` M5 Air (R1 first-pass): Grafana `panelId=12` `"System Triage (%)"` (`0–100%`, 9 live-verified PromQL targets) + retired `-201` lines of ephemeral 5s `/sys_metrics` canvas poller from `status.html`. |
| **118.15** | `[SWARM:CLOUD]` | `Portfolio_Dev` `ccf5e242`, `HomeLabAI` `dc20c7b` | `Sisyphus` Cloud (R1 first-pass + L1 hover closure/scaling polish): `Live Round Table Telemetry` 4-subtab view (`Elapsed Time` / `Joules` / `TTFT` / `Watts` X/Y scatters with Theil-Sen rays from live `/telemetry_kpi?hours=168`), Grafana Round Table embed quietly hidden, `status.html` `LEDGER` retired, `SCR-082` updated (`test_benchmarks_elapsed_time_ui.py`). |
| **118.16** | `[SWARM:LOCAL]` | `Portfolio_Dev` `f1a3996b` | `Atlas` 4090 + `Sisyphus-Junior` M5 Air (R1 L2→L1 Oracle escalation resolved + R2 pass + L1 `scaleX` polish): `status.html` `KPI` → `INFERENCE`, removed duplicate `RECENT GENERATIONS` table, added spikey wall-clock `1H–7D` multi-Y blend timeline synced with `updateTime()`. |
| **118.17** | `[SWARM:CLOUD]` | `Portfolio_Dev` `c307c435` | `Sisyphus` Cloud (R2 pass after R1 upstream OpenRouter dead-air stall): top-of-Review-Cards `🛡️ Quality & RAG Evaluation Health` panel in `dna_forge/templates/dna_forge.html` + `dna_forge.js` + `dna_forge.css` + dynamic `__LAKEHOUSE_YEARS__` in `dna_forge_build.py`, retired `RAG EVAL` from `status.html`. |
| **118.18** | `[AGY:PRIMARY]` | `Portfolio_Dev` / `HomeLabAI` / `Dev_Lab` (closure) | Normalized `validation_ledger.jsonl` perms (`600→644`); fixed 2 pre-existing `status.html` console errors (`vram` null guard + localhost `iframeMain` init); restarted `lab-attendant.service` (`boot_commit == HEAD`) & `field_grafana` (`panelId=12` verified `HTTP 200`, 9 targets); probed `/telemetry_kpi?hours=168` (`HTTP 200`, `387` samples); `pytest` `6/6` (`test_telemetry_kpi_window.py` + `SCR-082`); headless Playwright `0` console/page errors across `benchmarks.html` (`371–381` live samples), `status.html` (`panelId=12` + `INFERENCE 7D`), and `dna_forge.html` (`Judge: 93.6% live (8 24h) | RAG Pass: 30.9% | Avg Recall: 22.9% | Pending Drafts: 5253`, `0` 404s); `build_site.py` (`494/494` code links, JS lint clean). |

#### Phase 4 Side-Effects & Harness Observations (`BKM-082 §2.7`)
1. **`clara_dna_safe_patch` empty-string deletion rejection:** Observed on Stories `118.14` and `118.17` — `safe_patch` rejects empty `new_pattern` strings for pure deletions (workers used clean relocation comments or `sed`, all verified by diff + lint).
2. **`clara_dna_jit_stage` key-prefix mismatch & single-key overwrite (`Story 118.16`):** When `delegate.py --dir Portfolio_Dev` runs, `.jit_cache/clara_conductor_notes.json` keys strictly by the literal `file_path` string passed (`field_notes/status.html` vs. `Portfolio_Dev/field_notes/status.html`), and a second `jit_stage` call on the same key overwrites the first. Resolved cleanly via L2→L1 Oracle escalation.
3. **`delegate.py` false `[BLOCKER_DETECTED]` regex on reflection text (`Story 118.16`):** Atlas's handover reflection quoted its earlier resolved `[BLOCKER REPORT: EMPTY_CONTRACT]` retry, which triggered `delegate.py`'s exit-1 blocker detector even though all 4 edits and `node --check` passed.
4. **`delegate.py --verification` working directory (`Story 118.17`):** `--verification` executes from `Dev_Lab` root rather than `--dir` (`Portfolio_Dev`), requiring explicit repo-relative paths or `cd` in verification commands.
5. **Pre-existing `status.html` console errors fixed during live `BKM-024` sweep (`Story 118.18`):** Fixed missing `if (vram)` null guard on `status.html:805` and initial `<iframe id="grafana-main" src="about:blank">` localhost resolution (`getStatusGrafanaBase()`) so `status.html` achieves strict `0` console/page errors in headless Playwright.

---

## Phase 5: Delegation Harness Hardening & DNA Forge Collapsible HUD Ergonomics (`2026-12-10 21:26 PST`)

### §14. Phase 5 Execution Log (`BKM-081` — Direct Non-Delegated Harness Fix + Forge UX Iteration)

1. **Delegation Harness Hardening (`HomeLabAI` `26d6394` — Direct `[AGY:PRIMARY]` per Sprint 117 no-delegation-to-fix-delegation rule):**
   - `delegate.py`: Extracted `_detect_active_blocker()` (ignores retrospective quotes inside `[HANDOVER REFLECTION]` and inline backticks; matches only top-level start-of-line blocker reports) and `_resolve_verification_cwd()` (matches only relative `(?:Portfolio_Dev|HomeLabAI|www_deploy)/` tokens so absolute `.venv` paths never override explicit `--dir`).
   - `clara_dna_mcp_server.py`: Canonicalized `jit_stage`/`jit_research` path keys across subrepo prefixes, added `append=True` multi-blueprint merge + overwrite warning + richest/newest recall selection; changed `safe_patch` `new_pattern` default to `None` + `allow_delete: bool = False`, permitting explicit `new_pattern=""` deletions for unique blocks `>= 8` non-whitespace chars while preserving omitted-parameter protection.
   - Added hermetic unit suite `HomeLabAI/src/tests/test_harness_hardening.py` (`6/6 PASSED` in `0.98s`).
   - Updated `OPENAGENT_HANDOVER_PLAYBOOK.md` (§2.2 `safe_patch` + `jit_stage` contract sync; appended Sprint 118.0 Ph5 row to §7 Operational Calibration Ledger; §0/`BKM-071` verified already in sync).
2. **DNA Forge Collapsible HUD Stack (`Portfolio_Dev` — `dna_forge/templates/dna_forge.html`, `dna_forge/css/dna_forge.css`, `dna_forge/js/dna_forge.js`):**
   - Moved `🛡️ Quality & RAG Evaluation Health` (`#forge-rag-eval-panel`) **above** `dna-census-hud` and defaulted it rolled-up (1-line live KPI summary strip + Refresh button) so card controls sit directly above the cards.
   - Converted `🧬 Federated DNA Registry` (`#dna-census-hud`) into a matching collapsible `<details>` HUD (open by default) keeping total count, sprint delta, active filter pill badge (`#censusActiveFilterBadge`), compact watchdog status, and live `#dnaSearchInput` accessible even when rolled up.
   - Converted `📑 ACTIVE KABAL STAGING` (`#bone-rack`) directly above the card grid into a matching collapsible `<details>` dock (collapsed to a slim 1-line action bar when `0 Cards Staged`, auto-expanding in `updateBoneRackUi()` whenever cards are staged).
3. **Live Visual Calibration Pass (`Portfolio_Dev` — `status.html`, `benchmarks.html`, `benchmarks.js`):**
   - **Item 5 (`status.html` `INFERENCE`):** Replaced sparse wall-clock point/stem plot with a continuous glowing echocardiogram/waveform overlay (`drawInferenceBlendTimeline`) matching the 5 sparkline cards above it (translucent area fills + crisp continuous strokes + chronological sample timestamp ticks + interactive vertical crosshair & hover tooltip with active dots only at the hovered index).
   - **Item 6 (`benchmarks.html`/`benchmarks.js` `Live Round Table Telemetry`):** Removed uncorrelated Theil-Sen trend rays & labels from `Joules`, `TTFT`, and `Watts` scatters; aligned legend & scatter palette 1:1 with the Δt1–Δt5 elapsed-time colors (`#58a6ff` Blue Lab/Triage → `#f778ba` Pink Brain → `#f85149` Red Deep Thought → `#bc8cff` Purple Pinky → `#3fb950` Green Sovereign Critic); added numeric X/Y axis ticks.
   - **Item 7 (`benchmarks.html`/`benchmarks.js` `Swarm Reliability & Outcomes`):** Removed the `Success Rate %` right-axis & Cyan line overlay (`Run Count` only) and flipped stacked bar order to a bottom→top flame stack: **Red `Aborted` (bottom baseline)** → **Amber `Escalated` (middle)** → **Green `Certified` (top)**.
   - **Item 8 (`status.html` `Live Lab Vitals` surgical restoration — zero revert):** Restored the 5 distinct labeled vital cards (`Bicameral State`, `Active Model`, `Web Intercom`, `Scanner Engine`, `Nightly Forge & Gem Flow`), re-exposing `#scanner-health-badge`, `#model-health-badge`, and `#intercom-health-badge` for existing 6:00 AM / `[MAINTENANCE]` JS updaters while preserving 100% of `Story 117.32` & `Story 118.3` anti-green-lie guards; removed dead static `Closed-Loop Health` (`L1–L6`) card and redundant `#scanner-message` (`> Systems Nominal`) line (with `if (msg)` null guard). Also wrapped `benchmarks.html` Sprint Delegation charts & ledger in `.chart-card` containers matching `Model Throughput`.
   - **Item 9 (`benchmarks.html` Unified Sprint Delegation Chart Card):** Blended `Sovereign Swarm Token Trajectory` and `Swarm Reliability & Outcomes` into one `.chart-card` driven by `setDelegationSubTab('tokens' | 'local' | 'swarm')` with 3 sub-tabs (`📊 Tokens per Sprint`, `🟢 Local Reliability`, `🌐 Swarm Reliability`), retired the Grafana Panel toggle/iframe from `#tab-delegation`, matched canvas heights (`260px`) for zero vertical jump, and dynamically swapped title, subtitle, legend, canvas, and `--log-agy` footnote (live Playwright certified: `2` `.chart-card` containers, `0` Grafana remnants, `37` token bars / `27` local / `37` swarm reliability bars, `0` console/page errors).
   - **Item 10 (`status.html` `INFERENCE` Card Removal & Pure `TOKENS` Series):** Deleted the 5 redundant top KPI sparkline cards (`drawSparkline`, `kpiCard`, `cardsHtml`) so `INFERENCE` opens directly to the metadata bar + blended waveform (`height="290"`), and replaced the second-derivative `TOK/S` series with pure **`TOKENS`** (`total_tokens`) across the toggle pills (`TOKENS 1–973`), canvas waveform, and hover tooltip (live Playwright certified: `0` sparkline cards, `387` live 7D samples, `0` console/page errors).
   - **Item 11 (`benchmarks.html` / `benchmarks.js` `Live Round Table Telemetry` → `Watts` Scatter):** Switched `Watts` from `tok/s vs. GPU W` to **`GPU Power Draw (W)` (Y) vs. `Output Tokens` (X)** so all 3 scatter views (`Joules`, `TTFT`, `Watts`) share a unified `Output Tokens` horizontal axis; updated hover tooltip to surface `Tokens` and aligned `SCR-082` (`test_benchmarks_elapsed_time_ui.py`) title assertion (`1/1 PASSED` + live Playwright `381` points, `0` console/page errors).
   - **Item 12 (`prompt_tokens` End-to-End Plumbing — Exits Dropped Thread `A:`):** Plumbed exact tokenizer `prompt_tokens` from `BicameralNode._stream_vllm` (`usage.prompt_tokens`) and `_stream_ollama` (`prompt_eval_count`) through `_emit_telemetry` → `CognitiveHub._collect_telemetry` + `FoyerRouter.handle_telemetry_ingest` → `TelemetrySample.prompt_tokens` (`telemetry_ledger.jsonl`, additive JSONL key, zero backfill needed). Updated `benchmarks.js` `TTFT` scatter to automatically plot `TTFT (ms) vs. Prompt Tokens (Input Context)` once `prompt_tokens > 0` samples enter the 7-day window (with seamless `Output Tokens` fallback until then) and surfaced `Prompt tok` in hover tooltips. Made `test_router_handle_telemetry_ingest_wiring` hermetic (purged `11` historical leaked `test_req_123` rows from prod `telemetry_ledger.jsonl`) and added 3 new roundtrip unit tests (`19/19` telemetry pytest + `1/1` `SCR-082` + dual-mode Playwright green).

---

### §15. Phase 5 Commit & Live `BKM-024` Certification Ledger (Closure — `2026-12-10 22:21 PST`)

> **Note on `b6834a79` DNA Forge Follow-Up (Additive Clarification to §14.2):** Following operator live review, `📑 ACTIVE KABAL STAGING` (`#bone-rack`) was elevated directly **above** `🧬 Federated DNA Registry`, and the `#wisdom-container` card grid was nested **inside** the collapsible `🧬 Federated DNA Registry` `<details>` body so rolling up the Registry cleanly folds its cards too; `OPENAGENT_HANDOVER_PLAYBOOK.md` §5.4 was simultaneously clarified with the historical KENDER note.

| Area | Repo & Commit(s) | Live Verification (`BKM-024`) |
| :--- | :--- | :--- |
| **Delegation Harness Hardening** | `HomeLabAI` `26d6394` | `test_harness_hardening.py` `6/6 PASSED` (`0.98s`), `12/12` combined pytest green; `OPENAGENT_HANDOVER_PLAYBOOK.md` synced (§2.2, §5.4, §7). |
| **DNA Forge Collapsible HUD Stack** | `Portfolio_Dev` `9181e24e`, `b6834a79` | `dna_forge_build.py` + `build_site.py` clean; Playwright verified top→bottom order (`Quality & RAG Health` → `Active Kabal Staging` → `Federated DNA Registry` w/ nested cards), `0` console/page errors, `0` 404s. |
| **`status.html` `Live Lab Vitals` + `INFERENCE`** | `Portfolio_Dev` `92c1ed6a`, `2d0eb5b4`, `ff792dab` | Restored 5 labeled vital cards with live 6:00 AM health badges (zero revert of `Story 117.32`/`118.3` guards); removed dead `Closed-Loop Health` & `#scanner-message`; rebuilt `INFERENCE` as a 5-series glowing waveform (`height="290"`), removed redundant top KPI sparkline cards, swapped `TOK/S` → pure `TOKENS`. Playwright: `0` sparkline cards, `387` live 7D samples, `0` errors. |
| **`benchmarks.html` `Sprint Delegation` & `Round Table`** | `Portfolio_Dev` `92c1ed6a`, `3c15eaa9`, `c51cfb58`, `71105157`, `3248e28d` | Blended `Sovereign Swarm Token Trajectory` + flame-stacked `Swarm Reliability` into one `.chart-card` (`Tokens per Sprint` \| `Local Reliability` \| `Swarm Reliability`, Grafana retired); aligned Round Table scatters to Δt1–Δt5 colors without trendlines, switched `Watts` to `GPU Power (W) vs. Output Tokens`, and switched `TTFT` to auto-plot `TTFT (ms) vs. Prompt Tokens` with `Output Tokens` fallback. Playwright + `SCR-082`: `2` delegation cards, `0` Grafana remnants, `381` scatter points, `0` errors. |
| **`prompt_tokens` Backend Plumbing + Test Leak Fix** | `HomeLabAI` `44beda7`, `23b5bcc` | Plumbed `usage.prompt_tokens` (vLLM/oMLX) & `prompt_eval_count` (Ollama) → `TelemetrySample.prompt_tokens` (`telemetry_ledger.jsonl`); purged `11` historical leaked `test_req_123` rows and made `test_router_handle_telemetry_ingest_wiring` hermetic. `19/19` telemetry pytest (`1.28s`) + `1/1` `SCR-082` (`4.49s`); restarted `lab-attendant.service` → live `boot_commit == 23b5bcc`, `/telemetry_kpi?hours=168` `HTTP 200` (`387` samples). |

* **Dropped Threads Exit:** Thread **`A:`** (`prompt_tokens` plumbing) cleanly exited as **Addressed** (`HomeLabAI` `23b5bcc`, `Portfolio_Dev` `3248e28d`). Zero open dropped threads remain.
* **Submodule Roll-Up (Local Only — Law 0 `DONT PUSH`):** `HomeLabAI` `23b5bcc` · `Portfolio_Dev` (Phase 5 closure) · `Dev_Lab` synced locally.
* **Status:** **PHASE 5 CERTIFIED & CLOSED (`BKM-024` / `BKM-081`)**
* **Post-Closure Live Intercom Co-Pilot Fix (`2026-12-10 22:36 PST` — WYWO Roleplay Framing & Overnight Vignette Synthesis):**
  * **Root Cause (Turns 220–221):** WYWO routing (`FEAT-409`/`FEAT-692`) *did* fire, but (1) `nightly_forge.py` Stage 5 wrote only a dry pass/fail receipt to `nightly_dialogue.json` (causing Brain to `DROP` it), and (2) `cognitive_hub.py` `[MODE]: STANDUP` omitted both WYWO conversational catch-up framing and `BKM-092` temporal provenance headers, causing 2024 Kayak+Montana archive gems to read like today's work.
  * **Fix:** Added `BKM-092` provenance labels (`Overnight Mice Dialogue`, `Overnight Dream Excavation (from <year> archive)`, `Live Lab Runtime (2026)`) + date-tagged gems + warm WYWO catch-up `[MODE]: STANDUP` prompt in `cognitive_hub.py`; tracked `refined_topics` in `dream_cycle.py`; added `build_wywo_nightly_dialogue()` in `nightly_forge.py` (dynamic `/v1/models` lookup + local vocal LLM 4-line Pinky & Brain banter + telemetry footer + factual offline fallback); added `test_wywo_briefing.py` (`35/35` combined pytest green), generated tonight's live `nightly_dialogue.json` (`G2 Watchdog: passed=True`), and restarted `lab-attendant.service`.
* **Post-Closure Continuous `INFERENCE` Waveform (`2026-12-10 22:40 PST` — Option A Zero-Baseline Wall-Clock Buckets):**
  * Replaced sample-index X-axis in `status.html` `INFERENCE` with uniform wall-clock time bucketing (`buildInferenceBuckets`: `120` buckets for `1H`/`8H`/`24H`, `168` hourly buckets for `7D`) scaled strictly `0–max` so idle spans and completely quiet windows render as a continuous flat `0` baseline matching Grafana tabs.
  * Swapped ratio `J/TOK` + linear duplicate `TCO` off the canvas for 4 non-redundant zero-when-idle curves (`TTFT (ms)`, `TOKENS`, `GPU W`, `JOULES (J)`), keeping divide-by-zero-safe derived `J/TOK` (`—` when idle) + `TCO µ$` in the crosshair hover tooltip (Playwright certified across `1H`, `7D`, idle bucket hover, active bucket hover, and 0-sample idle window, `0` console/page errors).
  * **`INFERENCE` Panel Parity Pass (`2026-12-10 22:55 PST`):** Removed the `ENGINE | MODEL | QUERIES | TOTAL TOKENS | WINDOW` strip and the `CONTINUOUS INFERENCE WAVEFORM` caption; kept only the 4 selection pills. `#kpi-container` now matches the Grafana iframe box (`400px`, `#111217`, flex column) and the canvas is sized to its wrapper (`1076×365` px = box width) so it fills like the other telemetry tabs. Playwright: no header noise, `0` console/page errors, tab round-trip clean. (Picked up after an AGY quota interruption mid-edit; file integrity verified before continuing.)
  * **`INFERENCE` Hold-Last (LOCF) Step Lines + `p95` Normalization (`2026-12-10 23:14 PST`):** Switched idle filling from `0` to Hold-Last / Last-Observation-Carried-Forward (`priorHeld` seeded from the latest turn `< tMin` via minimum `24h` fetch so `1H`/`8H` left edges never start blank), drawing crisp horizontal plateaus that step to a new level on each turn (with baseline arrival ticks marking buckets that received fresh turns). Replaced fragile `max` scaling with per-series **`p95` linear scaling** (`104%` soft headroom ceiling so outliers peek cleanly above the `p95` gridline without colliding with borders; pills display `p95 <val>`) and added a window `resize` redraw listener. Visually & Playwright certified across `1H`, `8H`, and `7D` (`0` console/page errors).
  * **6-Series `INFERENCE` Expansion + `[FEAT-693]`–`[FEAT-697]` DNA Registration (`2026-12-10 23:35 PST`):** Expanded `status.html` → `INFERENCE` to **6 toggleable `p95`-normalized Hold-Last series** (`TTFT (ms)`, `IN TOK` via `prompt_tokens` with independent `heldInTok` tracking so pre-22:19 legacy rows remain `null` instead of zero-flattening, `OUT TOK` via `total_tokens`, `TOK/S` via `tokens_per_sec`, `GPU W`, and `JOULES (J)`). Registered `[FEAT-693]` through `[FEAT-697]` (plus additive Sprint 118.0 notes on `[FEAT-638]` and `[FEAT-647]`) in `Portfolio_Dev/FeatureTracker.md`; rebuilt via `build_site.py` (`532` Feature cards, `verify_feature_links: 499/499`, `0` drift), synced ChromaDB `feature_dna` (`522` active entries uploaded, `HTTP 201`), and certified live via Playwright across `1H`, `8H`, and `7D` + `features.html` (`0` console/page errors, zero `NaN`).

---

## 📜 Sprint Log: Phase 6 — `INFERENCE` Tab Simplification & Power-Attribution Findings (`2026-12-14 12:49–13:15 PST`)

* **Trigger (operator feedback):** (1) hover should show the *closest* line, not a full list; (2) review duplicate stats (watts vs Joules, TTFT vs total time, token pairs); (3) question whether M5 Air / Kender power is real.
* **Hover (`Portfolio_Dev` `980b5a15`):** `drawInferenceBlendTimeline` now picks the series nearest the cursor in Y; only that line gets a dot and the tooltip shows time, last turn, node/engine and that one metric (value + % of p95).
* **Measured redundancy (186 real turns, `telemetry_ledger.jsonl`):** `Joules ≡ watts × duration` (r=1.00), `Joules~duration` r=0.95, `duration~output tokens` r=0.91, `TTFT~prompt tokens` r=0.69, TTFT ≈ 20 % of total time (median). Joules and TOK/S therefore carry little independent signal.
* **Power-attribution finding (important):** Prometheus scrapes only local sources (DCGM, node-exporter, RAPL validation). The ledger stamps `gpu_power_w` from the **local** `DCGM_FI_DEV_POWER_USAGE` on *every* turn (`telemetry_collector.py:154`), including turns answered by the M5 Air (oMLX) or Kender — so per-turn wattage/Joules are only meaningful for local-engine turns. M5 `:8002/metrics` exposes no power counters; Kender has no power exporter on the usual ports. The benchmark cards' `power_watts` (M5 `18`, Kender `290`, z87 `85`) are hardcoded constants in `bench_models.py:SEATS_CONFIG`, i.e. **estimates, not measurements**.
* **Decision (operator):** do not tease tokens or power apart per turn. The tab lives on `status.html` beside Power/Thermal, so show honest, labeled series: time pair on one seconds scale, token pair on one token scale, local GPU watts.
* **Implementation (`status.html`):** `INFERENCE` series are now `TOTAL TIME (s)` + `TTFT (s)` (shared p95 seconds scale), `IN TOK` + `TOTAL TOK` (= `prompt_tokens + total_tokens`, shared p95 token scale, `null` for legacy rows without `prompt_tokens`), and `GPU W (local)`. Removed `OUT TOK`, `TOK/S`, `JOULES`. Tooltip adds `node · engine` so remote-engine turns are identifiable without filtering. No backend change.
* **Live verification (`BKM-024`):** `build_site.py` clean (`verify_feature_links 499/499`, JS lint pass); headless Playwright against `localhost:9001/status.html` over `1H`/`8H`/`7D`: 5 pills render, nearest-line hover returns `TOTAL TIME`/`TTFT` with `NODE: pinky · VLLM`, `0` console/page errors.
* **Parked / deferred (explicitly closed by operator "we're good here"):** per-turn engine field + nulling remote wattage in the ledger; real `powermetrics` (M5) and `nvidia-smi`/DCGM (Kender) exporters; labeling or replacing the benchmark-card power constants (still unlabeled estimates — recommended follow-up: add an "est." tag).
* **Side thread (non-sprint, Jellyfin):** Roku `Force Transcoding` client workaround adopted; Last Exile (`LastExile MKV-`, 26 eps) fixed to `S1E1–26` via in-house `Jellyfin-Server/fix_episode_index.py` (Jellyfin API, `AGY` key); 36 other clean series identified but **not** applied; Shoko/Shokofin staged but not started. Delete the `AGY` API key when finished.

* **Phase 6 addendum — Round Table scatters (`2026-12-14 13:54–14:10 PST`):** Operator found the `Watts` scatter ("GPU Power vs Output Tokens") misleading (it plots the *local* GPU's wattage against every turn, including remote-engine turns — see attribution finding above) and redundant with `Joules`. **Removed the `Watts` tab** (`benchmarks.html` button + sub-tab title/subtitle maps, `benchmarks.js` renderer branch) and dropped its assertion from `test_benchmarks_elapsed_time_ui.py` (`SCR-082`, `1/1 PASSED`, now 3 sub-tabs). **Added trend lines to the `TTFT` and `Joules` scatters** using the same outlier-resistant Theil-Sen family as `Decode Generation Efficiency`: dashed white through-origin ray `y = median(y/x)·x`, plus dotted orange Theil-Sen fit with intercept (pairwise slopes, sampled to ≤500 points), legend fixed top-left. Live 7-day readings: **TTFT** (186 turns) median `0.91 ms / prompt token`, fit `−290 + 1.045·x` (≈ proportional prefill, no positive fixed floor); **Joules** (337 turns) median `3.39 J / output token`, fit `−46 + 3.75·x` (energy ≈ linear in output tokens, wide scatter above the line from the purple `pinky`/`brain` seats). Verified headless against `localhost:9001` (`0` console errors, `btn-rt-watts` count `0`); `build_site.py` lint clean.

* **Phase 6 addendum 2 — trend lines reverted (`2026-12-14 14:00 PST`):** Operator reviewed the Theil-Sen trend lines on the `TTFT` and `Joules` Round Table scatters and found the intercepts uninformative (fits came out `TTFT −290 + 1.045·x`, `Joules −46 + 3.75·x`, i.e. no meaningful fixed floor beyond the proportional ray). **Reverted the trend-line block in `benchmarks.js`**; scatters are back to plain points. The `Watts` tab removal (and `SCR-082` 3-sub-tab assertion) is retained. Verified headless on `localhost:9001`: `btn-rt-watts` count `0`, meta text shows only sample counts (`337` Joules / `186` TTFT), `0` console errors, `build_site.py` lint clean. If a trend overlay is ever wanted again, the through-origin median ray (`y = median(y/x)·x`) alone is the one that mirrors Decode Generation Efficiency.
