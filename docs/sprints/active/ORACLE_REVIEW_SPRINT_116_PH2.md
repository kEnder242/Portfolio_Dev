# 🔮 Cloud Oracle Pre-Flight Adversarial Audit — Sprint 116.0 Phase 2 (`BKM-061`)

* **Date:** `2026-12-04 11:15 PST`
* **Session ID:** `ses_dbd8c9ea3ffeiJgMHXRC5vMEjY` (`openrouter/openrouter/free`, `565.7s`, `169,125` total tokens)
* **Scope:** Read-only audit of `Portfolio_Dev/docs/sprints/active/SPRINT_PLAN_SPR_116_0.md` Phase 2 (`Story 116.17`–`116.25`, lines `399–675`) against live filesystem.

## Findings & Immediate Pre-Dispatch Remediations

| # | Severity | Story | Oracle Finding | Pre-Dispatch Remediation Applied |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **HIGH** | `116.17` | `evaluate_grounding()` is at `cognitive_hub.py:2710-2859` (caller `step_entailment_audit:3917`, `.round_table_evals.json` at `2829-2859`), not `2324-2498`. Also `self.session_buffers` has **3** `buf_key` sites (`1416` `handle_stream_token`, `1712`, `1862` reset) and `stream_id` MUST flow into `handle_stream_token`'s `data` dict. | Re-anchored all exact line numbers and explicitly mandated `stream_id` propagation across all 3 `buf_key` sites (`1416`, `1712`, `1862`) in `Story 116.17`. |
| 2 | **MEDIUM** | `116.18` | `dream_cycle.py` is at `HomeLabAI/src/dream_cycle.py` (not `src/forge/`), lines `302-401`. | Re-anchored exact path `HomeLabAI/src/dream_cycle.py` lines `302-401`. |
| 3 | **LOW** | `116.19` | Confirmed `lab_accountability_thresholds.json` flat `power_clamp_watts: 165` ignored by `watchdog.py:107-108` nested `gpu_power_clamp`; writer at `874-891`; stale file at `Portfolio_Dev/field_notes/data/watchdog_status.json`; test at `HomeLabAI/src/tests/test_standalone_accountability_watchdog.py`. | Re-anchored exact test file and line ranges. |
| 4 | **MEDIUM** | `116.20` | `refine_gem.py` is at `Portfolio_Dev/field_notes/refine_gem.py` (not `HomeLabAI/src/forge/`), test at `Portfolio_Dev/field_notes/tests/test_gem_refine_quality.py`, `is_saturated` at `964-968` (`refinement_level` at `950-952`). | Re-anchored exact paths and line ranges. |
| 5 | **BLOCKER** | `116.21` | `FeatureTracker.md` links to `mass_scan.py` in `>= 9` entries (`461`, `595`, `767`, `1506`, `1608`, `1698`, `1706`) and `research.html` lines `181`, `230`. Deleting `mass_scan.py` before updating all `**Code:**` pointers breaks `verify_feature_links.py` `0`-drift gate. Also audit `distill_journal_ledger()`/`synthesize_career_mesh()` callers (`test_forge_distillation_unit.py`, `test_nightly_forge_shakedown.py`). | Updated `Story 116.21` to audit/repoint ALL `FeatureTracker.md` & test references BEFORE deleting `mass_scan.py` and verify `verify_feature_links.py` `0` drift immediately. |
| 6 | **MEDIUM** | `116.22` | Generator is `Portfolio_Dev/field_notes/research_build.py` (`TEMPLATE_HTML=OUTPUT_HTML=field_notes/research.html` at lines `19-20`), not `generate_research_page.py`. `build_site.py` `PUBLIC_AIRLOCK_HTML` at `24-30`, `sync_map` at `211-214`. | Re-anchored exact `research_build.py` + `build_site.py` lines in `Story 116.22`. |
| 7 | **MEDIUM** | `116.23` / `116.24` / `116.25` | `media_master_sync.sh` is at `Portfolio_Dev/field_notes/media_master_sync.sh`; `engine_ctl.sh` is at `HomeLabAI/src/engine_ctl.sh`; `FEATURE_CODE_MAP.md` is at `Portfolio_Dev/field_notes/FEATURE_CODE_MAP.md`. `build_site.py` rewrites `?v=` hashes across `HTML_FILES` (including `status.html`). | Re-anchored all exact paths and noted `build_site.py` `?v=` rewrite preservation in `Story 116.23`. |

## Compliance Verdict
* `BKM-049` balanced delegation split (`5 LOCAL / 2 CLOUD / 3 PRIMARY`): **COMPLIANT**
* `BKM-024` live gate tags & `116.25` final cert: **COMPLIANT**
* `INS-051` daytime timer boundary (`02:00–05:59` quiet): **COMPLIANT**
* All 7 anchor & design findings remediated in `SPRINT_PLAN_SPR_116_0.md` prior to Wave 1 dispatch.
