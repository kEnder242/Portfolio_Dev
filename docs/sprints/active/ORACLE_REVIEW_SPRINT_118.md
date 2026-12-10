# Adversarial Oracle Audit — SPR-118.0 Scheduled Maintenance Window

**Session:** `ses_d9f2cb301ffeyhBY5xMf3w77bG` (`agent: oracle`, `244.4s`, read-only — zero files modified)
**Date:** `2026-12-10 08:43 PST`
**Verdict: `PASS_WITH_MODIFICATIONS`**

**Bottom line**: The design is sound and code-verified — Foyer's router unconditionally completes Stage 1 triage via local fallback (`router.py:700-705`), so with both remotes offline the probe deterministically returns `DEGRADED` with the exact error string the plan's token list matches, and suppression → `MAINTENANCE` works as designed. Three gaps must be folded into Stories 118.1–118.4 before dispatch: the suppression path is never live-rehearsed, the `status.html` banner style-reset is unspecified, and the probe subprocess timeout margin is too thin for the travel profile.

## Glaring Issues (must fix before signoff)

1. **Suppression path never exercised live; Story 118.4 certifies the wrong property.** Code trace supports the plan: `stage1_kender_triage` emits `COMPLETED` with `detail="local_fallback"` when the Kender ping fails (`src/v5/foyer/router.py:687-705`; live ledger confirms 2,733 COMPLETED vs 0 for `stage1_deep_thought_triage`), so the probe takes its DEGRADED fallback (`probe_round_table_accountability.py:436-444`, error `"Triage succeeded, but no genuine online judicial score was recorded"`) → token match → suppressed. But the end-to-end outcome also depends on Foyer judge-seat fallbacks (a local non-stub Pinky scoring <0.70 yields probe `FAIL` + `sovereign_quorum=True` → unsuppressed → daily pages) and the 06:00 Foyer `/health` state. Story 118.4 Anchor 3.2 only verifies "10/10 PASS with future-dated window" — non-interference, not suppression. **Fix:** add a pre-departure rehearsal to 118.4 — temporarily block `192.168.1.26`/`192.168.1.46` (firewall with auto-cleanup), run live `standalone_accountability_watchdog.py --json`, require `overall_status=MAINTENANCE`, exit 0, no pager entry; then unblock. This is the only BKM-024-grade evidence the travel configuration works.

2. **`status.html` banner style persistence unspecified; blue leaks into red paths.** Banner styling is inline (`status.html:190`); current JS sets only `display`/`innerHTML` (`status.html:1100-1107`). Once 118.3 sets blue inline `background`/`border`/`color`, the red branch must explicitly restore the L190 values — the plan says only "(red styling restored…)" parenthetically (Story 118.3 Anchor 3.1) with no verbatim assignments. Two further banner-show paths are unaddressed: `renderNoStatusError` (`status.html:987-990`) and the `!digest` branch (`status.html:1082-1086`) — a Foyer outage after a maintenance display would render red text on blue. **Fix:** verbatim-spec exact style assignments in all three paths (red: `rgba(248,81,73,0.15)` / `#f85149` / `#ff7b72`; blue only in the maintenance branch).

3. **Probe subprocess timeout margin too thin for travel.** Poll budget 150.0s (`lab_accountability_thresholds.json:26`) vs watchdog subprocess 165.0s (`:27`) leaves 15s shared by `verify_live_gate` git calls (`probe_round_table_accountability.py:504,507`), greeting (5s), and inject (10s). During travel the probe *always* burns the full 150s poll (no early `STAGE_5_PINKY` break, `probe_round_table_accountability.py:316-324`). `TimeoutExpired` lands in the watchdog fallback (`standalone_accountability_watchdog.py:825-834`) which carries no `remote_quorum_only` → `FAIL` + pager every morning. **Fix:** raise `watchdog_probe_subprocess_timeout_sec` to ≥185 (200.0) in Story 118.1 (one-line config change; G1 rehearsal validates).

## Refinements

1. **Token list is mostly dead.** Only `"no genuine online judicial score"` (`probe_round_table_accountability.py:442`) can fire on the DEGRADED path; `"sovereign_judges_offline"`/`"sovereign_quorum_absent"`/`"standby_stub"` live in `judge_critique` (`probe_round_table_accountability.py:204,216`) which never reaches the probe `error`. Add a unit test pinning the probe fallback string ↔ watchdog token, and comment the dependency at the attach site.
2. **`get_active_maintenance_window` needs an explicit try/except → `None`.** Mixed naive/aware inputs raise `TypeError` on comparison; uncaught, the watchdog crashes before writing any digest — worse than no suppression.
3. **Suppression scope is ambiguous** (Story 118.1 Anchor 3.4): State explicitly that only `Synthetic Morning Round Table Probe` is suppressible (gated on `remote_quorum_only`); other names are ignored.
4. **Early returns bypass `remote_quorum_only`** in `check_morning_round_table`: compute the flag once after probe parse and include `"remote_quorum_only": False` on every early/error return for auditability.
5. **`foyer_state` tuple excludes `"WAKING"`** though probe greeting treats WAKING as PASS (`probe_round_table_accountability.py:143`). Add `"WAKING"` to allowed `foyer_state` tuple.
6. **Ledger/timeline lose the reason.** Add `maintenance_window` / `suppressed_discrepancies` to `append_accountability_ledger` entry (`standalone_accountability_watchdog.py:846-852`).
7. **`refine_wisdom.py` fast-fail:** pin insertion after the `dedup_only` return (`refine_wisdom.py:333-334`) so both `--id` (`:350`) and loop paths are covered.
8. **Forge abort stamp lacks `type`** (`nightly_forge.py:1271-1275`) → G2 reports `"wrong type: None"` instead of `"ABORTED"`. Still FAILs correctly; adding `"type": "WYWO_MORNING_BRIEFING"` in 118.2 improves diagnostics.
9. **Story 118.3 verification:** extend the node check to assert all 3 red style-reset paths and HTML escaping of `mwReason`.

## Verified sound (no change needed)

- Swap `None` guard fixes a real crash (`standalone_accountability_watchdog.py:618` → `:919`).
- Dead tz block removal safe (`:319-322`); `internal_debate.py:96-100` type fix correct; forge docstring/log staleness confirmed (`nightly_forge.py:1089,1261`).
- Overall-status logic is correct: critical checks (`:933`) are never suppressible; probe-suppressed + forge-DEGRADED → `DEGRADED` + pager; MAINTENANCE exit 0 already handled by `else` (`:1011-1016`); `passed_checks` stays honest at 9/10 during maintenance.


---

# Post-Sprint Adversarial Oracle Audit (`BKM-061` — Story 118.4)

- **Session:** `ses_d9efbbe7effe5weI7rom3IdtNr` (`agent: oracle`, `openrouter/openrouter/free`, `189.4s`, read-only)
- **Diffs Audited:** `HomeLabAI` `13ef358..51153b8`, `Portfolio_Dev` `4f6531da..dbd0de79`
- **Verdict:** **`PASS_WITH_NOTES`** (zero code defects; all 3 Glaring Issues + 9 Refinements verified in Git diff)

## Adversarial Oracle Audit Verdict: Sprint 118.0 Post-Implementation Review

### Bottom Line: `PASS_WITH_NOTES`

All **3 Glaring Issues** and **9 Refinements** from the Pre-Flight Oracle Review have been faithfully implemented in code. The changes are structurally sound, test-covered, and address the identified risks (XSS, timezone crashes, green-lie escapes, suppression scope leaks).

### Glaring Issues — Implementation Status

| # | Issue | Status | Evidence |
|---|-------|--------|----------|
| 1 | Suppression path never exercised live; Story 118.4 certifies wrong property | **CODE READY → LIVE REHEARSAL CERTIFIED (see below)** | All suppression logic implemented (`remote_quorum_only` gate, `get_active_maintenance_window`, atomic config, ledger fields). |
| 2 | `status.html` banner style persistence; blue leaks into red paths | **FIXED** | Added `escapeBannerText()` + `setSentryBannerStyle(banner, 'error'\|'maintenance')`. All 3 red paths (`renderNoStatusError`, silicon regression sentry, green-lie sentry) call `setSentryBannerStyle(..., 'error')`. |
| 3 | Probe subprocess timeout margin too thin (`165s` vs `150s` poll) | **FIXED** | `watchdog_probe_subprocess_timeout_sec`: `165.0` → `200.0` in `lab_accountability_thresholds.json:27`. |

### Refinements — Implementation Status

| # | Refinement | Status | Evidence |
|---|------------|--------|----------|
| 1 | Pin probe fallback string ↔ watchdog token | **FIXED** | `test_probe_remote_quorum_only_detection_and_pinning` pins `"Triage succeeded, but no genuine online judicial score was recorded"` → `remote_quorum_only=True`. |
| 2 | `get_active_maintenance_window` try/except → `None` | **FIXED** | Wrapped in `try/except Exception` returning `None` with warning log; handles naive/aware mixed, malformed ISO, inverted windows. |
| 3 | Strict suppression scope | **FIXED** | Exact name match (`"Synthetic Morning Round Table Probe"`) + `remote_quorum_only is True`. |
| 4 | Early returns carry `remote_quorum_only` | **FIXED** | All 6 early/error returns in `check_morning_round_table` include `"remote_quorum_only": False`. |
| 5 | `foyer_state` tuple includes `"WAKING"` | **FIXED** | `("OPERATIONAL", "ONLINE", "IDLE", "WAKING")`. |
| 6 | Ledger/timeline carry maintenance reason | **FIXED** | `append_accountability_ledger` includes `suppressed_discrepancies` and `maintenance_window`; `status.html` maps `MAINTENANCE` → `'info'` severity. |
| 7 | `refine_wisdom.py` fast-fail after `--dedup-only` return | **FIXED** | `is_m5_air_reachable()` check inserted after `dedup_only` return (`L342-345`). |
| 8 | Forge abort stamp & `internal_debate.py` carry `type` | **FIXED** | Both stamp `"type": "WYWO_MORNING_BRIEFING"`. |
| 9 | 3 red style-reset paths + HTML escaping | **FIXED** | Verified across `renderNoStatusError`, `!digest`, and `allDiscrepancies.length > 0`. |

### Post-Audit Operational & Verification Notes Closure

1. **Glaring #1 Live Firewall Rehearsal (`BKM-024`):** Executed live on `2026-12-10 09:30–09:32 PST` against `lab-attendant.service` (`boot_commit=51153b8`) with `iptables -I OUTPUT -d 192.168.1.26,192.168.1.46 -j DROP` + 240s `systemd-run` dead-man timer + `trap` cleanup:
   - `REHEARSAL_EXIT=0`, `ELAPSED_SEC=150`, `OVERALL_STATUS=MAINTENANCE`, `PASSED_CHECKS=9/10`, `DISCREPANCIES=[]`
   - `PROBE_CHECK`: `remote_quorum_only=true`, `suppressed=true`, `maintenance_reason="Pre-Departure Live Rehearsal (Sprint 118.4)"`
   - `PAGER_WD_BEFORE=0` → `PAGER_WD_AFTER=0` (zero pager alerts fired)
   - Immediate unblock verified (`KENDER_11434_AFTER=200`), followed by live unblocked run restoring `PASS` (`10/10`) under `SCHEDULED` future window.
   - Bonus negative proof: earlier active-window run with stale daemon `boot_commit` (`13ef358` vs `abfdb3c`) returned `remote_quorum_only=false`, stayed `DEGRADED`, exited `2`, and fired the pager — proving local defects are never masked.
2. **`describe_maintenance_window` & CLI Roundtrip Test:** Verified present at `standalone_accountability_watchdog.py:180-204`, tested via `test_maintenance_window_cli_helpers_roundtrip` (`23/23` pytest green), and exercised live via `--maintenance-status` (`INACTIVE` and `SCHEDULED`).
