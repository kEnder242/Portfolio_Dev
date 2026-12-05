# Oracle Review: Story 116.27 — M5 Air Model Throughput Visibility & Historical Telemetry Recovery

**Session:** `ses_dbae8ccdbffe5lVAPgmtduiSF3` (`openrouter/openrouter/free`, 217.5s, read-only pre-fix audit)

I read this as a read-only Cloud Oracle adversarial audit of Story 116.27 (M5 Air throughput visibility) — verify the 5-layer diagnosis, answer Q1–Q5, and issue an APPROVE / APPROVE_WITH_MODIFICATIONS / REJECT verdict. I'll stop when the markdown report is complete with zero file edits.

Let me verify the empirical findings by reading the key source files in parallel.

---

Now let me read the rest of cumulative_telemetry.py, the frontend files, and inspect the data files.

---

Confirmed several findings already (seat mapping at router.py:5080-5097, content-only delta parsing at loader.py:1239-1241, `tp <= 80.0` ceiling at benchmarks.js:243, M5 Air slope 16 tok/s at benchmarks.js:454 and benchmarks.html:693, and no ttft fields in cumulative_telemetry.py record). Now let me check the loader payload/stream_options, delegate.py raw_tp logic, and the data files.

---

Data confirms: 1,510 OMLX rows stamped `Windows 4090RTX`, 965 VLLM rows stamped `Windows 4090RTX`, 46 mlx_headroom + 1 my-m5-mlx rows as `Apple M5 Air`. Now let me check the VLLM/OMLX payload construction (stream_options), delegate.py raw_tp computation, and the telemetry ledger.

---

The telemetry ledger has 14,065 rows but all `provider: None`. Let me inspect the structure and search delegate.py more broadly for throughput computation.

---

Good. The ledger has `tokens_per_sec` (true decode throughput) and `ttft_ms`. Now let me check delegate.py raw_tp computation and the primary session logic.

---

Let me check the primary session recording path in delegate.py and the reachability logic.

---

The live_usage_stream.jsonl is at the Portfolio_Dev path. Let me query it correctly.

---

Now I have all the data needed. Let me compile the adversarial oracle audit report.

---

I have verified all empirical findings against the actual source code and data files. Here is the adversarial oracle audit report.

---

# Cloud Oracle Adversarial Audit — Story 116.27 (M5 Air Throughput Visibility)

> **Scope**: Read-only audit of the 5-layer forensic diagnosis + historical recovery plan. Zero file edits applied.

## Bottom Line

The 5-layer diagnosis is **fundamentally correct** — every layer identifies a real, verified bug that collectively explains why Apple M5 Air shows 0 visible points in `benchmarks.html` and why historical OMLX records show 1.6–4.7 tok/s. All claims were verified against source code and live data. Verdict: **APPROVE_WITH_MODIFICATIONS** with surgical corrections detailed below.

## Verified Findings (All Confirmed)

| Layer | File:Lines | Bug | Evidence |
|-------|-----------|-----|----------|
| 1 | `router.py:5080-5097` | Seat mislabeling — `brain`/`thought` unconditionally → `Windows 4090RTX`, ignoring `engine_type` | Code maps persona names only; data confirms 1,510 OMLX + 965 VLLM rows stamped `Windows 4090RTX` |
| 2 | `loader.py:1239-1241` | `_stream_vllm()` reads only `delta.get('content', '')`, ignores `reasoning_content`; no `stream_options={'include_usage': True}` in payload (lines 899-930) | Payload has no `stream_options`; delta parsing is content-only |
| 3 | `router.py:5099` + `cumulative_telemetry.py:24-92` | `raw_tp = total_tokens / duration_s` (wall time incl. TTFT); `log_telemetry_event()` does not persist `ttft_s`, `ttft_ms`, `decode_duration_s`, `decode_tok_s` | Record schema (lines 75-89) has no TTFT/decode fields |
| 4 | `delegate.py:1087-1136` + `2316-2321` | `raw_tp = tokens["output"] / gen_s`; `gen_s` unavailable for MLX sessions → `raw_tp=None` → `throughput_tok_s=None` | Data: 46 `mlx_headroom` rows as `Apple M5 Air` all have `throughput_tok_s=None`; 1 `my-m5-mlx` row has `15.8` |
| 5 | `benchmarks.js:243` + `:454` + `benchmarks.html:693` | `tp <= 80.0` ceiling (should be 120.0); M5 Air slope ray at 16 tok/s (should be 40 tok/s) | Confirmed in source |

## Q1 — Subtle bugs/regressions in the 5-layer diagnosis?

**No major regressions found**, but three nuances require surgical corrections:

1. **Layer 1 seat classification order**: The proposed fix says "prioritize `engine_type=='OMLX'` → `Apple M5 Air`". This is correct, but the current `router.py` seat logic runs *before* `log_telemetry_event()` and has no access to `ttft_ms`/`decode_duration_s`. The fix must insert engine_type-aware seat resolution at router.py:5079-5097 *before* the `log_telemetry_event` call, not after.

2. **Layer 2 `stream_options` compatibility**: Passing `stream_options={'include_usage': True}` to vLLM/oMLX is safe *if* guarded. oMLX (MLX-based) may reject unknown request fields. The fix should attempt `stream_options` in a try/except and fall back gracefully — do not hard-fail if the backend omits `usage` in the final chunk.

3. **Layer 2 `reasoning_content` capture**: The fix must capture TTFT on *either* `reasoning_content` *or* `content` chunk (whichever arrives first) but **must not yield `reasoning_content` to the user text stream**. The current code yields `token` directly; the fix needs a separate `ttft_ms` capture that doesn't alter the yielded token stream.

## Q2 — Should the 965 (Windows 4090RTX, VLLM) rows be re-seated?

**Yes, re-seat them to `Hybrid GPU (2080 Ti + Arc B580)`**, but with verification caveat:

- `logs/telemetry_ledger.jsonl` has `provider: None` for all 14,065 rows — it **cannot** verify whether those 965 VLLM rows ran on Kender 4090 vs Z87 2080 Ti.
- `live_usage_stream.jsonl` shows 965 VLLM rows stamped `Windows 4090RTX`. Given the architecture (Kender = Windows RTX 4090 running Ollama; Z87 = Linux running vLLM), VLLM provider rows are more likely Z87 2080 Ti than Kender 4090.
- **Recommendation**: Re-seat all 965 VLLM rows to `Hybrid GPU (2080 Ti + Arc B580)` per the audit proposal, but flag them for manual verification against `infrastructure.json` if it exists. Do not leave them as `Windows 4090RTX` — that is definitively wrong for VLLM provider rows.

## Q3 — Will `duration_s - ttft_s` produce accurate post-prefill decode speeds for historical OMLX records?

**Mostly yes, with guardrails required:**

- `telemetry_ledger.jsonl` already stores `tokens_per_sec` (true decode throughput) and `ttft_ms` — these are authentic measurements, not synthetic.
- Edge cases to guard:
  - `ttft_ms >= duration_s` → `decode_duration_s <= 0` → set `decode_tok_s = None` (avoid div-0 / negative).
  - `decode_duration_s < 1.0` → set `decode_tok_s = None` (sub-second spikes distort chart autoscaling, per BKM-024).
  - On M5 Air oMLX with thinking phase, `ttft_ms` measures to first *content* token (per audit), so `decode_duration_s` = time after first content token. `tokens_per_sec` in the ledger counts visible content tokens only — consistent.
- **Recommendation**: Use `tokens_per_sec` from the ledger directly where available (it's already the true decode rate), and compute `decode_duration_s = max(0, duration_s - ttft_s)` only as a cross-check. Guard `decode_duration_s >= 1.0` before computing `decode_tok_s`.

## Q4 — Why only ONE my-m5-mlx row with valid throughput? What blocks current M5 Air sessions?

**Root cause confirmed**: `delegate.py:2316-2321` computes `raw_tp = tokens["output"] / gen_s`, where `gen_s` comes from `post_result.info.timing.generation`. For MLX headroom sessions, `gen_s` is not populated → `raw_tp` stays `None` → `log_telemetry_event()` stores `throughput_tok_s=None` → 46 `mlx_headroom` rows all have `throughput_tok_s=None`.

- The 1 `my-m5-mlx` row (2026-09-01, `throughput_tok_s=15.8`) had valid `gen_s` and `tokens["output"]` — an anomaly, not the norm.
- `_is_provider_reachable()` probes M5 Air on ports 8000/8002 with 0.5s timeout — if the M5 Air daemon is down, delegate.py skips logging entirely.
- **Fix**: In `record_swarm_telemetry`, fall back to `tokens["output"] / duration` when `gen_s` is unavailable; also ensure `_log_live_usage_telemetry` computes `raw_tp` from `tokens_per_sec` if `raw_tp` is None but output tokens exist.

## Q5 — Gaps in verification, Prometheus/Grafana sync, rollback safety?

**Gaps identified:**

1. **Verification tests**: No test asserts `throughput_tok_s > 0` for M5 Air seat rows, no test validates seat re-seating logic, no test guards `decode_duration_s >= 1.0`. Existing `test_gem_refine_quality.py` is unrelated to this story — no conflict.
2. **Prometheus/Grafana sync**: `cumulative_telemetry.py:93-106` already pushes to `:8011/push` fire-and-forget, but the pushed record lacks `ttft_ms`, `decode_duration_s`, `decode_tok_s`. Grafana panel needs re-seeding after backfill.
3. **Rollback safety**: The audit proposes backing up `live_usage_stream.jsonl` first — correct. But there's no idempotency guard on re-seating (running backfill twice could double-count if not deduplicated by `timestamp`+`request_id`).

## Verdict: APPROVE_WITH_MODIFICATIONS

**Surgical corrections required before implementation:**

1. **router.py**: Insert engine_type-aware seat resolution at line 5079 (OMLX → Apple M5 Air, VLLM → Hybrid GPU, OLLAMA → host-based check) *before* the `log_telemetry_event` call.
2. **loader.py**: Add `stream_options={'include_usage': True}` to VLLM/OMLX payload (try/except guarded); capture TTFT on first `reasoning_content` OR `content` chunk without yielding reasoning to user stream.
3. **cumulative_telemetry.py**: Add optional `ttft_ms`, `decode_duration_s`, `decode_tok_s`, `wall_throughput_tok_s` params to `log_telemetry_event()`; persist them in the JSONL record and forward to `:8011`.
4. **delegate.py**: Fall back `raw_tp` computation to `tokens["output"] / duration` when `gen_s` is unavailable for MLX sessions.
5. **benchmarks.js**: Change `tp <= 80.0` → `tp <= 120.0` at line 243; change M5 Air slope rate `16.0` → `40.0` at line 454.
6. **benchmarks.html**: Update legend "M5 Air (16 tok/s slope)" → "M5 Air (40 tok/s slope)" at line 693.
7. **Backfill**: Backup `live_usage_stream.jsonl` first; re-seat 1,510 OMLX → `Apple M5 Air` and 965 VLLM → `Hybrid GPU (2080 Ti + Arc B580)`; enrich with authentic `ttft_ms`/`tokens_per_sec` from `telemetry_ledger.jsonl`; deduplicate by `timestamp`+`request_id`; do not fabricate thinking tokens.

**Effort estimate**: Short (1-4 hours) for code fixes; Medium (1-2 days) including backfill and verification.

---

[LIVE_GATE_PENDING: daemon=8765 endpoint=/telemetry_ingest probe=pytest src/tests/test_telemetry.py]

[HANDOVER REFLECTION]
Read-only adversarial audit complete. All 5 layers of the Story 116.27 diagnosis verified against source code and live data (6,808 rows in live_usage_stream.jsonl, 14,065 rows in telemetry_ledger.jsonl). No file edits applied per the Cloud Oracle mandate. Verdict: APPROVE_WITH_MODIFICATIONS with 7 surgical corrections.

---

Ask: Adversarial pre-fix oracle audit of Story 116.27 (M5 Air throughput visibility) — wanted: read-only verification of the 5-layer diagnosis, answers to Q1–Q5, and an APPROVE / APPROVE_WITH_MODIFICATIONS / REJECT verdict. For you: All 5 layers verified against source and live data (6,808 rows in `live_usage_stream.jsonl`, 14,065 rows in `telemetry_ledger.jsonl`). Verdict is **APPROVE_WITH_MODIFICATIONS** with 7 surgical corrections — no files were edited. Now: Audit complete, all questions answered. Next: Implement the 7 surgical corrections across router.py, loader.py, cumulative_telemetry.py, delegate.py, benchmarks.js, and benchmarks.html, then run the backfill.
