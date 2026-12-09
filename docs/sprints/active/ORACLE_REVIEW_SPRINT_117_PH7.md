# Pre-Flight Adversarial Oracle Review — Sprint 117 Phase 7 (`no = last` Escapes)

* **Story:** `117.30` (`[SWARM:ORACLE]` via `delegate.py --mode oracle`, `agent: oracle`, session `ses_da49e44b7ffeiQrXJG1XgUsH8f`, `2026-12-09 07:17–07:20 PST`)
* **Governing Laws:** `[BKM-061]`, `[BKM-086]`, `[BKM-092]`, `[FEAT-265]`, `[FEAT-607]`, `[FEAT-619]`
* **Verdict:** **`PASS_WITH_MODIFICATIONS`** — 7 Glaring Issues (`G1–G7`) confirmed in live code; 2 require scope additions (`nightly_forge.py`, `manager.py`), integrated into Phase 7 via Story `117.31B`.

---

## 1. GLARING ISSUES (Must Fix in Phase 7 Before Signoff)

- **G1 — Dual-writer digest, shared `.tmp` path:** `nightly_forge.evaluate_nightly_accountability` writes the *same* `daily_accountability_digest.json` (~02:42/04:30, `nightly_forge.py:1248-1264`) with a different 6-check schema (no `"Nightly Forge"` check, no `age_hours`); `standalone_accountability_watchdog.py` overwrites it at `06:00` (`L875-883`). If the 06:00 service fails, `status.html` consumes the forge schema → `forgeCheck` undefined → card frozen, and overall `PASS` is possible without watchdog-only checks (sanitization, swap, ReBAR, live GPU, Round Table probe). Both writers share the identical `.tmp` filename.
  - **Resolution (`Story 117.31B`):** `nightly_forge.py` writes its own `nightly_forge_digest.json` (using `nightly_forge_digest.json.tmp`); `standalone_accountability_watchdog.py` is the **sole authoritative writer** of `daily_accountability_digest.json`.
- **G2 — `nightly_dialogue.json` is NOT exclusively Stage-5 success:** Writers include forge success stamp (`nightly_forge.py:1535-1557`), forge **abort stamp on any non-PASS digest** (`1268-1281` — fresh mtime precisely when dreaming failed), `dream_node.py:465`, and `internal_debate.py:94`. An mtime+parse check passes on an abort-stamped failure.
  - **Resolution (`Story 117.31`):** Require `type == "WYWO_MORNING_BRIEFING"` AND `"ABORT"` absent from `content` (case-insensitive), plus `age < 24.5h`, plus non-empty `latest_synthesis_gems.json`.
- **G3 — Defer-to-winner silently skips the 02:00 scheduled run; epoch tightening cannot catch it:** A manual completion `< 12h` before `02:00` causes the scheduled run to exit 0 without stamping state (`nightly_forge.py:254-276`); watchdog sees age `~15h` → PASS under both `26h` and `24.5h` windows.
  - **Resolution (`Story 117.31`):** Calendar-anchor `check_nightly_forge_liveness()`: `last_completed_timestamp` must fall **after the most recent local `02:00`** (`ZoneInfo("America/Los_Angeles")` / local tz), keeping `< 24.5h` as secondary bound.
- **G4 — `queue_watcher` goes blind after nightly compaction (`manager.py:776-782`):** Byte-offset `last_pos` vs `compact_foyer_queue`'s shrinking `os.replace` (`nightly_forge.py:524`): after compaction `size < last_pos`, so `WAKE`/`SLEEP` intents are skipped until the file regrows past the old offset; outer `except: pass` (`manager.py:876-877`) hides read errors.
  - **Resolution (`Story 117.31B`):** Add `if size < last_pos: last_pos = 0` (`processed_ids` deduplicates) and log read errors instead of silent `except Exception: pass`.
- **G5 — `status.json` written non-atomically every 30s, errors swallowed (`manager.py:686-687, 707-708`):** Direct `open("w")` causes torn JSON reads in `status.html`, and swallowed write errors leave stale `OPERATIONAL` forever.
  - **Resolution (`Story 117.31B`):** Atomic write via `STATUS_JSON + ".tmp"` + `flush` + `os.replace`, and log write errors.
- **G6 — `check_swap_pressure` can never fail (`standalone_accountability_watchdog.py:544-551`):** Always returns `passed=True` when metrics are readable even at 99% swap.
  - **Resolution (`Story 117.31`):** Fail when `swap_utilization_pct > 80.0` (or configured threshold).
- **G7 — Sanitization tripwire silently skips malformed lines (`standalone_accountability_watchdog.py:454-455`):**
  - **Live Grounding Note (AGY verified `2026-12-09 07:20 PST`):** `sanitization_escape_ledger.jsonl` is created lazily by `nibble_v2.py` ONLY when an actual escape occurs (it does not exist on disk when 0 escapes have occurred). Therefore: absent file remains a valid `0 escapes` PASS, while **any malformed JSON / unparseable line** inside an existing ledger MUST fail (`passed: False`) rather than silently `pass`ing.

## 2. REFINEMENTS TO STORIES `117.31` & `117.32`

* **Story `117.31` (`standalone_accountability_watchdog.py`):**
  * `check_subconscious_dreaming()`: G2 content validation (`type == "WYWO_MORNING_BRIEFING"` & `"ABORT"` not in content) + `< 24.5h` epoch math + non-empty `latest_synthesis_gems.json`.
  * `check_lora_training()`: Use `last_completed_timestamp` from `nightly_lora_state.json` (mtime fallback) requiring `< 25.0h` whenever `lora_training_enabled=True` and `status != "MOTHBALLED"`.
  * `check_nightly_forge_liveness()`: G3 calendar anchor (`>= most recent local 02:00`) + `< 24.5h`.
  * `trigger_pager` fallback stub (`L57-64`): call `logger.error(...)` when stub activates instead of silent no-op.
  * Unit tests: add MUST-fail cases for abort-stamped fresh `nightly_dialogue.json`, pre-02:00 completion (G3), malformed sanitization ledger line (G7), swap `> 80%` (G6), and stale enabled LoRA state.
* **Story `117.32` (`status.html`):**
  * `manager.py:1248` writes `status.json` every 30s, validating HTTP `Last-Modified` (`> 180s` = 6 missed ticks = dead manager). Do NOT use `state_changed_at` or `HH:MM:SS` `timestamp`.
  * Check `!r.ok` explicitly on `status.json` (`L976-977`) and **debounce `renderNoStatusError`** across **2 consecutive failed polls** (~20s) with immediate recovery on success.
  * Add `forge-health-badge` to the null-digest badge list (`L1057`); guard `ageHours >= 0` (`L1080`) against clock skew.
  * In Nightly Forge card (`L1112-1125`): safely guard `forgeCheck === undefined` and `forgeCheck.age_hours == null`, compute live age = `ageHours + (forgeCheck.age_hours || 0)`, and flip card LED/text to `NO STATUS / STALE` when digest is stale (`ageHours >= 26.0` or `ageHours < 0`) or fetch fails (`L1135`).

## 3. LATENT / BACKLOG ITEMS (Explicitly Scoped Out of Phase 7)

* Prometheus exporter (`benchmark_prometheus_exporter.py:138-139, 195-196, 262-263, 318-324`): missing source files return without `clear()`, `ROUND_TABLE_TURN` has no TTL, `/health` always `ONLINE` (analytics-only; backlog).
* `pager_relay.py:42-48` dedup suppresses repeat daily identical failures; `pollPager` renders empty on fetch failure.
* `check_stale_locks` live-PID `maintenance.lock` >30m without flock; GPU clamp default `250W` on missing config; naive-local digest timestamps (±1h DST covered by `ageHours >= 0`); MO-expectation first-match ordering.
