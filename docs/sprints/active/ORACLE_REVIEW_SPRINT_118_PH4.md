# BKM-061 Adversarial Oracle Review: Sprint 118.0 Phase 4 (Stories 118.11–118.18)

**Date:** 2026-12-10 17:09 PST
**Session:** `ses_d9d5cb906ffeuIzEg30MF8tvtM` (`openrouter/openrouter/free`, `195.4s`)
**Verdict:** `PASS_WITH_MODIFICATIONS`

## Bottom Line
The Phase 4 roll-up correctly identifies the right consolidation targets (Grafana-backed SYSTEM panel, stacked-bar swarm trajectory, RAG EVAL relocation to DNA Forge, Live Round Table sub-tabs). Four concrete issues to address during execution:
1. **`validation_ledger.jsonl` schema collision:** 296 mixed-type rows (55 RAG evals + 166 LoRA + 45 feedback + 30 raw) falsely inflate error count to 249/296 (`5.7%` pass rate). Classify strictly by record type (`rag_eval` vs. `lora_training` vs. `feedback_intercept` vs. `raw`) in the Forge UI reader without breaking existing log consumers.
2. **`judge_backpressure.jsonl` (`4,827` rows) invisible:** Surface live Judge Backpressure health (throughput, pass/warn/fail distribution, recent critiques) alongside pure RAG Eval + Pending Rank `< 4` drafts at the **top of the Review Cards tab** in `dna_forge/templates/dna_forge.html` (contextual adjacency to Review Cards & pending drafts; easily pivotable to a 5th tab later if preferred).
3. **Grafana `panelId=12` unified `0–100%` PromQL:** Avoid `NaN`/unit mismatches by verifying exact Prometheus metric names (`DCGM_FI_DEV_FB_USED / (DCGM_FI_DEV_FB_USED + DCGM_FI_DEV_FB_FREE) * 100`, `hw_cpu_load_percent`, `DCGM_FI_DEV_GPU_UTIL`, `DCGM_FI_DEV_MEM_COPY_UTIL`, `RAM %`, `Swap %`, `PSI %`) against live `:9090` and restarting `field_grafana`.
4. **SCR-082 lockstep update:** Update `test_benchmarks_elapsed_time_ui.py` tab assertion from `LIVE ROUND TABLE ELAPSED TIME` → `Live Round Table Telemetry` + verify all 4 sub-tabs (`Elapsed Time`, `Joules`, `TTFT`, `Watts`).

## Watch-Outs Folded Into Dispatch Specs
- Only edit `dna_forge/templates/dna_forge.html` + `dna_forge/js/dna_forge.js` + `dna_forge/css/dna_forge.css`, then rebuild via `dna_forge_build.py` → `build_site.py`.
- Use dynamic year discovery / manifest index for Rank `< 4` drafts so zero 404 fetches occur on missing years.
- Annotate `--log-agy` completion-only `100%` logging artifact on the `All Swarm` reliability view.
- Filter outlier non-numeric sprint keys (`5`, `_116`, `_118`, `(none)`) while retaining all `40+` real numeric sprints.
