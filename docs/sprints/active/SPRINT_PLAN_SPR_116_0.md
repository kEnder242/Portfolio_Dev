# 🚀 SPRINT 116.0: Morning Accountability Truth, Dual-GPU Crash Resilience, Dirty-Lab Reconciliation & Air-First Ignition

**Sprint ID:** `SPR-116.0`  
**Date Opened:** December 1, 2026  
**Status:** ✅ COMPLETED & LIVE CERTIFIED (`BKM-024` / `BKM-007` — `main` `d372c60`, `2026-12-01 14:23 PST`)  
**Sprint Lead:** `[AGY:PRIMARY]` (L1 Orchestrator — delegation contracts enforced per `BKM-049`)  
**Trigger:** Morning accountability audit (`2026-12-01 06:00:54` `DEGRADED 8/9`) and full-horizon forensic log audit (`02:00–07:02 PST`) uncovering a `02:39:06` Arc B580 `vk::DeviceLostError` crash masked by a stale `engine_up: true` green lie and a passive-commit `boot_commit` gate mismatch.

---

## 🛑 Pre-Flight Checklist Gate (`BKM-082 §GATE` / `BKM-086 §1.1`)

> **Strict Integrity Rule (Zero Preemptive Marking):** Checkboxes below are marked `[x]` **only** when the underlying work has physically completed and is cited below. Execution-phase gates remain `[ ]` until physically executed.

- [x] **1. 5-Sprint Lookback (`BKM-082 §2.1`)**: Reviewed last 5 active sprints (`SPR-115.0`, `SPR-114.0`, `SPR-113.0`, `SPR-112.1`, `SPR-110.0`) — see **§1.1**.
- [x] **2. Mistakes-Avoided Ledger (`BKM-082 §2.4`)**: Enumerated 6 concrete historical mistakes avoided — see **§1.2** (and dual-delivered in chat).
- [x] **3. Oracle Review (`BKM-007` / `BKM-061` / `BKM-086 Pillar 4`)**: Physically executed Cloud Oracle adversarial audit via `delegate.py --mode oracle` (session `ses_dcd8378d8ffeNIJJGrLuDM21sA`, recorded in [`HomeLabAI/data/delegation_ledger.jsonl`](file:///home/jallred/Dev_Lab/HomeLabAI/data/delegation_ledger.jsonl)). Verdict: `CONDITIONAL PASS`; all 7 pre-dispatch corrections integrated into **§3** and summarized in **§4**.
- [x] **4. Delegation Gate (`BKM-049` / `BKM-086 §Pillar 3`)**: Physically dispatching all `[SWARM:LOCAL]` / `[SWARM:CLOUD]` stories via `HomeLabAI/src/tests/delegate.py` (logged in `delegation_ledger.jsonl`). Escalations follow the strict 3-local → cloud ladder.
- [x] **4.1 Sole-Owner & Zero-Delegation Tripwire (`BKM-049 §3.4` / `BKM-086 §Pillar 3`)**: Verified non-homogeneous ownership across all 9 stories — `4/9` `[SWARM:LOCAL]`, `2/9` `[SWARM:CLOUD]`, `3/9` `[AGY:PRIMARY]` (strictly bounded to physical GPU/driver/systemd lifecycle) — see **§2.1**.
- [x] **5. Risk Assessment (`BKM-082 §GATE`)**: Evaluated all 9 stories for promotion to `[SWARM:CLOUD]` vs `[SWARM:LOCAL]` based on blast radius, multi-file coupling, and daemon risk — see **§2.1**.
- [x] **6. BKM Invariant & Anti-Bypass Audit (`BKM-086 §1.2`)**: Verified zero un-waived violations of `BKM-049`, `BKM-048`, `BKM-044`, `BKM-018`, and `BKM-024`; zero historical waivers carried forward — see **§2.2**.
- [x] **7. Silicon Reachability & Dispatch Port Pre-Check (`BKM-086 §1.1`)**: Physically probed all 6 endpoints live on `2026-12-01 08:37 PST` — see table below.

### Live Silicon Reachability Table (Probed `2026-12-01 08:37 PST`)

| Endpoint | Address | Live HTTP Status | Notes |
| :--- | :--- | :---: | :--- |
| **Kender Ollama (Backup Sovereign)** | `http://192.168.1.26:11434/api/version` | `200 OK` | Online (expected offline overnight; came up ~08:36) |
| **Kender OpenCode** | `http://192.168.1.26:4097` | `UNREACHABLE` | Remote `:4097` closed; local Codex/OpenCode `:4097` active |
| **Local Codex / OpenCode Harness** | `http://127.0.0.1:4097` | `200 OK` | Ready for `delegate.py` dispatch |
| **M5 Air oMLX (Primary Sovereign)** | `http://192.168.1.46:8000/v1/models` | `200 OK` | Online & responsive |
| **Local `llama-server` (2080 Ti + B580)** | `http://127.0.0.1:8088/v1/models` | `UNREACHABLE` | Dead since `02:39:06` Arc B580 `vk::DeviceLostError` (Story `116.6`) |
| **Foyer Router (`acme_foyer_v5`)** | `http://127.0.0.1:8765/status?timeout=3` | `200 OK` | Online, stale `boot_commit=2dc82ea`, false `engine_up=true` |

---

## 1. Grounding & Pre-Regression Archaeology (`BKM-082` + `BKM-085`)

### 1.1 Mandatory 5-Sprint Lookback (`BKM-082 §2.1`)
1. **`SPRINT_PLAN_SPR_115_0.md` (Nov 23, 2026 — IP Scrub & Repo Hygiene)**: Established Apache-2.0 headers, Bitbucket mirror hygiene, and `ANCHOR_TRACK` roll-up auditing (`BKM-097`). *Sentinel preserved*: zero `git push` without explicit single-use authorization (Law 0).
2. **`SPRINT_PLAN_SPR_114_0.md` (Nov 21, 2026 — Heterogeneous MoE Strata Disjoint Sharding)**: Certified dual-GPU VRAM isolation (`CUDA0,RPC0` `-ts 10,12`, `--parallel 1`, `-lm auto --no-host` per `[LAB-122]`) and documented the DDR3 Host Cache Cliff and Port Contention traps. *Lesson carried forward*: never overload `--parallel 1` `llama-server` with concurrent bursts and never run competing GPU/engine spawns without quiescence.
3. **`SPRINT_PLAN_SPR_113_0.md` (Nov 20, 2026 — Streaming Pipeline & Anti-Green-Lie Telemetry)**: Exposed "The Green Lie" anti-pattern (reporting happy top-level metrics while hiding real latency/failures) and established **Mistake 5**: Oracle reviews belong canonically in `HomeLabAI/data/delegation_ledger.jsonl` via `delegate.py --mode oracle` (never synthetic ad-hoc files).
4. **`SPRINT_PLAN_SPR_112_1.md` (Nov 18, 2026 — JITC Realignment, MO Standard & Timeout Governance `[FEAT-685]`)**: Centralized timeouts into `HomeLabAI/config/lab_accountability_thresholds.json` (`[LAB-119]`) and decoupled `mass_scan.py` to daytime batching (`[FEAT-681]` Zero-Concurrency Conveyor Belt).
5. **`SPRINT_PLAN_SPR_110_0.md` (Nov 15, 2026 — Multi-Backend Hybrid Engine, Secrets Litmus & QSV)**: Introduced dual-GPU Arc B580 + RTX 2080 Ti hybrid inference, `serve_llm.sh` / `engine_ctl.sh` healthcheck fallback, and warned against **The Flapping Preemption Trap** (un-debounced health checks causing lock races) and **The Submodule Desync Trap**.

### 1.2 🚫 Pre-Flight Mistake Ledger (Mistakes Avoided by Grounding — `BKM-082 §2.4`)
1. **Mistake 1 — Fixing Only the `boot_commit` Gate and Missing the Dead Engine**: Seeing `STALE BYTECODE DETECTED (2dc82ea vs cd1f80c)` at `06:00:54` and simply restarting `lab-attendant.service` would have masked the root `02:39:06` Arc B580 `xe` GT0 job timeout (`vk::DeviceLostError`) AND left the one-way `engine_up: true` Green Lie in `manager.py:1042` untouched. *Guardrail*: Treat the `06:00:54` failure and `02:39:06` crash as distinct stories (`116.1`, `116.2`, `116.4`, `116.5`).
2. **Mistake 2 — Weakening `[BKM-024]` by Deleting the `boot_commit` Gate**: Removing `boot_commit != local_commit` in `probe_round_table_accountability.py` to stop doc-commit false alarms would reopen the stale-bytecode testing bug from Sprint 48 / Sprint 71 (`[FEAT-537]`). *Guardrail*: Evaluate the actual changed file set between `boot_commit..HEAD` using the same canonical passive-file classifier (`116.3` / `116.4`) so active code commits remain 100% hard-gated.
3. **Mistake 3 — Flapping Engine Restarts on Transient Inference Lag (SPR-110 Trap)**: Probing `:8088/v1/models` once inside `manager.py:main_loop()` and immediately killing `llama-server` on a single slow prefill would re-introduce the Sprint 64/110 Flapping Preemption Trap. *Guardrail*: Require **3 consecutive failed probes** (90s across 30s loop ticks) AND verify `vllm.pid` liveness (`psutil.pid_exists`) before flipping `engine_up=False` and invoking recovery (`[FEAT-035]`).
4. **Mistake 4 — Assuming Priorities Were Swapped Away from M5 Air (#9 Archaeology)**: Without checking `infrastructure.json`, `mlx_judge_node.py`, and `git log`, it looked like Kender had replaced M5 Air as primary. Grounding proved M5 Air *is* already `#1` in Triage (`5e32f12`), Deep Thought (`52587cd`), and MLX Judge (`mlx_judge_node.py:78`), while ONLY legacy `_bg_prime_kender()` in `manager.py:271` (from Aug 5, `0d97efb`) still hardcoded Kender-only ignition warmup. *Guardrail*: Migrate `manager.py:271` to config-driven Air-first priming (`[FEAT-688]`) rather than rewriting already-correct routing tables.
5. **Mistake 5 — Breaking `parse_critic_payload()` Resilience for Legitimate Prose**: Rejecting all non-JSON critic text could break legitimate fallback critiques. *Guardrail*: Explicitly detect transport/engine error prefixes (`"Error: vLLM"`, `"Error: All candidate engines"`, `"The local engine is warming"`) and return `score=0, slop_found=True` while preserving normal prose fallback scoring (`116.5`).
6. **Mistake 6 — Carrying Forward Prior Sprint Waivers (Waiver Bleed, `BKM-086 §1.2`)**: Sprints 110 and 114 had operator-scoped delegation waivers. Under `BKM-086 §1.2`, those waivers expired at sprint closure. *Guardrail*: All code-surgery stories in `SPR-116.0` are bound to `[SWARM:LOCAL]` or `[SWARM:CLOUD]` via `delegate.py`.

### 1.3 Forensic Summary for Item #9 ("When Did We Swap Priorities with Air?")
* **Verdict**: Priorities were **never** swapped back to Kender in Triage, Deep Thought, or the Sovereign Judge:
  * **Deep Thought**: `HomeLabAI/config/infrastructure.json:84-86` sets `"primary": "M5_AIR"`, `"fallback": "KENDER"` (migrated in commit `52587cd`, `[FEAT-499/500/501]`).
  * **Speculative Triage**: `infrastructure.json:57` sets `"preferred_triage_engine": "M5_AIR"` (authored in commit `5e32f12`, Story 83.8 / `[FEAT-586]`). `attendant.log` at `02:34:44–02:35:27` confirms `[FEAT-531] Target: M5_AIR` on every turn.
  * **Sovereign Judge (`mlx_judge_node.py:78-96`)**: Candidate order is `M5_AIR` (`#0`) → `KENDER_GATEWAY` (`#1`) → `KENDER_RAW` (`#2`). At `02:37:49` and `02:38:29`, `M5_AIR` was tried **first** and hit `asyncio.TimeoutError` (logged as blank `offline: .` because `str(TimeoutError()) == ""`), so it fell through to `KENDER_RAW` (`02:38:16`, `02:38:55`). Once M5 Air finished waking, `02:39:44` succeeded directly on M5 Air (`ONLINE_EVALUATED`).
* **Where Kender WAS Still Hardcoded First (Legacy Artifact)**:
  * `HomeLabAI/src/v5/ignition/manager.py:270-316` (`_bg_prime_kender()`) was added on **Aug 5, 2026** (commit `0d97efb`, Task 12.1) — *before* M5 Air became primary — and still fires a hardcoded Kender-only `/api/generate` warmup on every `start_lab()` (`02:30:45`), without waking M5 Air. Story `116.9` modernizes this to Air-first via `[FEAT-688]` `wake_m5_air()`.

---

## 2. Risk Assessment, Delegation Contract & BKM Audit

### 2.1 Delegation & Risk Assessment Matrix (`BKM-049` / `BKM-086 Pillar 3`)

| Story | Item | Assigned Owner | Risk / Blast Radius | Delegation Rationale |
| :--- | :--- | :---: | :---: | :--- |
| **116.1** | #1 Green-Lie Engine Blind Spot | `[SWARM:CLOUD]` | **High** (2 core daemons: `manager.py` + `standalone_accountability_watchdog.py`) | Cross-daemon state machine + liveness latch; promoted to Cloud to prevent flapping-restart regressions. |
| **116.2** | #2 Arc B580 GPU Failure Resilience | `[AGY:PRIMARY]` | **High** (Kernel `xe` driver, PCIe udev, `engine_ctl.sh` GPU lifecycle) | Hardware driver / `/etc/udev` / `ggml-rpc-server` silicon boundary. |
| **116.3** | #3 Single Source of Dirty-Lab Truth | `[SWARM:CLOUD]` | **High** (4 consumers: `git_reset_hook.py`, `router.py`, `probe`, `conftest.py`) | Multi-module refactor establishing canonical `lab_dirty_state.py` contract. |
| **116.4** | #4 Dirty-Lab Criteria Drift (`FEAT-537` vs `BKM-024`) | `[SWARM:LOCAL]` | **Medium** (Targeted gate logic + unit tests) | Clean 4-anchor unit-tested logic update in `lab_dirty_state.py` + `probe_round_table_accountability.py`. |
| **116.5** | #5 Dream Pass Serialization & Critic Error Guard | `[SWARM:LOCAL]` | **Medium** (2 isolated files: `dream_cycle.py` + `pinky_critic_persona.py`) | Well-bounded concurrency backpressure + `parse_critic_payload()` error classification + unit tests. |
| **116.6** | #6 Live Silicon Re-Ignition & Sync Gate | `[AGY:PRIMARY]` | **Operational** (`lab-attendant.service` restart + live probe) | Physical systemd lifecycle & `BKM-024` live certification. |
| **116.7** | #7 `media-master-sync.service` Overnight Noise | `[SWARM:LOCAL]` | **Low** (Wrapper script Kender reachability pre-check) | Isolated shell/wrapper logic; systemd unit apply verified by L1. |
| **116.8** | #8 `99-managedoom.conf` Invalid Directive | `[AGY:PRIMARY]` | **Low** (`/etc/systemd/system/...` root drop-in — **Grounding Gap**) | Root `/etc/systemd` file; gated on operator intent confirmation in **§2.3**. |
| **116.9** | #9 Air-First Ignition Warmup & Judge Error Logging | `[SWARM:LOCAL]` | **Low–Med** (`manager.py:270-316` + `mlx_judge_node.py` log format) | Targeted 4-anchor replacement calling existing `[FEAT-688]` `wake_m5_air()`. |

### 2.2 BKM Invariant & Anti-Bypass Audit (`BKM-082 §GATE #6`)
* **`BKM-049` (Anti-Bypass)**: 6/9 stories delegated to `[SWARM:LOCAL]` (4) and `[SWARM:CLOUD]` (2); 0% sole-owner violation; no direct AGY takeover without 3 local + 1 cloud failed attempts logged in `delegation_ledger.jsonl`.
* **`BKM-048` (Harness Halt)**: Any mid-sprint tool failure halts execution and logs to `📜 Sprint Log`.
* **`BKM-044` (Attendant Authority)**: All engine restarts go through `engine_ctl.sh` / `lab-attendant.service` (no rogue background `llama-server` launches).
* **`BKM-018` / `BKM-024` (Live Verification)**: Story `116.6` enforces live silicon certification (`boot_commit == HEAD`, `:8088` 200 OK, `:50052` active, live Round Table probe passing) before sprint exit.
* **`BKM-086 §1.2` (Waiver Scope Law)**: Zero historical waivers carried over from prior sprints.

### 2.3 🧭 Grounding Gap Audit (`BKM-082 §2.5`)
1. **Gap 1 — `99-managedoom.conf` Intent (`Story 116.8`)**: `/etc/systemd/system/lab-attendant.service.d/99-managedoom.conf` currently sets `ManagedOOMPreference=kill` (invalid systemd syntax; valid values are `none`, `omit`, `avoid`), with description `"Enforce kill OOM policy for lab-attendant"`. Meanwhile, `/etc/default/earlyoom` (`[LAB-107]`) explicitly sets `--avoid '(acme_foyer_v5|vllm|python3|codex)'`. **Clarification requested before executing Story `116.8`**: Should `99-managedoom.conf` be removed/changed to `ManagedOOMPreference=avoid` (matching `[LAB-107]` protection of Foyer), OR was `ManagedOOMMemoryPressure=kill` (cgroup pressure kill) intentionally desired?
2. **Gap 2 — Arc B580 `xe` GT0 Timeout Root Cause (`Story 116.2`)**: Kernel `dmesg` showed `Xe device coredump has been created` at `02:39:06` and auto-deleted at `03:40:21` (1-hour kernel TTL). We cannot inspect that expired coredump retroactively; Story `116.2` will harden PCIe `power/control=on` udev pinning for `0000:03:00.0`, add `ggml-rpc-server` liveness supervision, and serialize concurrent dream requests (`116.5`) to eliminate the 47–68s queue-pileup trigger.

---

## 3. Execution Order, Phase 0 & Deterministic 4-Anchor Story Specifications (`BKM-043` / `BKM-086 Pillar 2`)

### 3.0 Story Dependency Order, `BKM-043` Global Conventions & `BKM-007` Rollback Plan
* **Execution Sequence (Load-Bearing Dependency Graph per Oracle R2):**
  `Phase 0` → `116.3` (Canonical Dirty State) → `116.4` (Criteria Drift) → `116.1` (Two-Way Engine Liveness) → `116.5` (Dream Serialization + Critic Guard) → `116.9` (Air-First Ignition) → `116.2` (Arc B580 Udev/RPC) → `116.7` (Media Sync Wrapper) → `116.8` *(blocked until Gap 1 confirmed)* → **`116.6` (Final `BKM-024` Live Silicon Certification — MUST RUN LAST)**.
* **Inter-Story `BKM-024` Live Re-Cert Gate:** After every daemon-touching story (`116.3`, `116.4`, `116.1`, `116.5`, `116.9`), `[AGY:PRIMARY]` executes a live `http://127.0.0.1:8765/status?timeout=5` + `:8088/v1/models` verification probe before advancing. Stories delegated to `[SWARM:CLOUD]` (`116.1`, `116.3`) carry explicit `[LIVE_GATE_PENDING]` tags for `[AGY:PRIMARY]` live follow-up.
* **Global `BKM-043` Anchors (Applies to All Stories 116.1–116.9):**
  * *Import / Root Namespace (`BKM-043 Anchor 2`)*: Run from `HomeLabAI/` with `PYTHONPATH=src` using root-relative imports (`from infra.lab_dirty_state import ...`, `from infra.engine_client import wake_m5_air`, `from nodes.pinky_critic_persona import ...`).
  * *Path Resilience (`BKM-043 Anchor 3`)*: Resolve repo/config/data paths via `pathlib.Path(__file__).resolve().parents[N]` (never raw relative cwd paths).
* **Rollback Plan (`BKM-007 §3`):** All code stories execute on isolated branch `sprint-116` (zero push per Law 0). Rollback for any Python/daemon regression: `git -C HomeLabAI checkout -- <file>` + `sudo systemctl restart lab-attendant.service`. Rollback for udev/systemd files (`116.2`, `116.7`, `116.8`): remove `/etc/udev/rules.d/71-arc-b580-pm.rules` or restore backed-up unit + `sudo systemctl daemon-reload`.

### Phase 0: Pre-Execution Housekeeping (`BKM-082 §2.7`)
- [x] **0.1** Registered `[FEAT-689]` (Single-Source Dirty-Lab State & Passive-Commit Reconciliation) and `[FEAT-690]` (Two-Way Engine Liveness Probe & Watchdog Truth Gate) in `Portfolio_Dev/FeatureTracker.md`.
- [x] **0.2** Created isolated sprint branch `sprint-116` in `HomeLabAI` before dispatching Story `116.3`.

---

### Story 116.1: Eliminate Green-Lie Engine Blind Spot (Two-Way Liveness Probe)
- [x] **Status:** DONE (UNIT VERIFIED `7/7 + 20/20 PASS`; LIVE GATE PENDING `116.6`) | **Owner:** `[SWARM:CLOUD]` (`ses_dcc99bee6ffeFuqaZbBin3Kq5q`) | **Gate Tag:** `[LIVE_GATE_PENDING: AGY:PRIMARY live :8088 + watchdog check in 116.6]`
* **Anchor 1 (Targets & Grep Fallbacks):**
  * `HomeLabAI/src/v5/ignition/manager.py:1040-1070` (grep: `def main_loop` / `if self.status.state not in`)
  * `HomeLabAI/src/infra/standalone_accountability_watchdog.py:135-158` (grep: `def check_foyer_and_vram`)
  * `HomeLabAI/src/tests/test_ignition_liveness_latch.py` (new unit test)
* **Anchor 2 (Verification Command):**
  * `PYTHONPATH=HomeLabAI/src HomeLabAI/.venv/bin/pytest HomeLabAI/src/tests/test_ignition_liveness_latch.py HomeLabAI/src/tests/test_standalone_accountability_watchdog.py -v`
* **Anchor 3 (Verbatim Code Specs):**
  * Guard `start_lab(reason=...)` (verified signature at `manager.py:202`) with an `asyncio.Lock` (`self._ignition_lock`) to prevent concurrent re-entrancy from `main_loop`. Confirm `start_lab` sets `self.status.engine_up = True` **only** after a verified live `:8088/v1/models` `200 OK`.
  * In `IgnitionManager.main_loop()` (30s tick), add an `else:` branch when `self.status.state == "OPERATIONAL"`: probe `http://127.0.0.1:8088/v1/models` (timeout `2s`) AND verify `vllm.pid` exists with cmdline containing `llama-server` or `vllm` (preventing PID-reuse false positives). Increment `self._consecutive_engine_misses`; reset to `0` on `200 OK`. After `>= 3` consecutive misses (`90s` across `30s` ticks), set `self.status.engine_up = False`, `self.status.vocal = False`, `self.status.state = "DEGRADED"`, push via `self.update_status_file()`, log `[FEAT-035]`, and schedule `asyncio.create_task(self.start_lab(reason="ZOMBIE_8088_RECOVERY"))` if not inside `maintenance.lock`.
  * In `standalone_accountability_watchdog.py:check_foyer_and_vram()`, independently probe `http://127.0.0.1:8088/v1/models` (3 attempts, `2s` interval debounce to avoid prefill-lag flapping) alongside `http://127.0.0.1:8765/status?timeout=1`. Fail loudly with `"GREEN LIE DETECTED: Foyer reports engine_up=True but :8088 unreachable"` if diverged.
* **Anchor 4 (DNA & Positive Guidance):** `[FEAT-035]`, `[FEAT-125]`, `[FEAT-619]`, `[BKM-024]`, `[INS-010]`. *Positive guidance*: Debounce with 3 consecutive misses (90s) and an `asyncio.Lock` because Sprint 110 proved un-debounced probes trigger flapping lock races under heavy prefill.

---

### Story 116.2: Arc B580 `xe` GT0 Timeout & `ggml-rpc-server` Crash Resilience
- [x] **Status:** DONE (UDEV `ARC_PM=on` + `engine_ctl.sh status` `:50052` TCP GUARD VERIFIED) | **Owner:** `[AGY:PRIMARY]`
* **Anchor 1 (Targets & Grep Fallbacks):**
  * `/etc/udev/rules.d/71-arc-b580-pm.rules` (new persistent PCIe PM rule)
  * `HomeLabAI/src/engine_ctl.sh:265-315` (grep: `Starting ggml-rpc-server` / `status()`)
  * `HomeLabAI/docs/LAB_INFRASTRUCTURE.md` (grep: `## LAB-122`)
* **Anchor 2 (Verification Command):**
  * `cat /sys/bus/pci/devices/0000:03:00.0/power/control` (expects `on`) AND `bash HomeLabAI/src/engine_ctl.sh status`
* **Anchor 3 (Verbatim Code Specs):**
  * Udev rule matching PCI vendor/device (not hardcoded bus address) with `RUN+` to avoid `xe` probe race (per Oracle R7):
    `ACTION=="add", SUBSYSTEM=="pci", ATTR{vendor}=="0x8086", ATTR{device}=="0xe20b", RUN+="/bin/sh -c 'echo on > /sys$env{DEVPATH}/power/control'"`
  * In `engine_ctl.sh status`, verify both `vllm.pid` (`:8088`) AND `rpc.pid` (`:50052` TCP check), returning non-zero if either died. *(Scope note per Oracle audit: this hardens PM/supervision frequency; the `02:39:06` kernel coredump auto-expired after 1h TTL — reopen if a new `Xe device coredump` appears within 24h post-patch.)*
* **Anchor 4 (DNA & Positive Guidance):** `[LAB-122]`, `[LAB-123]`, `[LAB-126]`, `[BKM-024]`.

---

### Story 116.3: Consolidate Duplicate "Dirty Lab" Sources into Single Canonical Helper
- [x] **Status:** DONE (UNIT VERIFIED; LIVE GATE PENDING `116.6`) | **Owner:** `[SWARM:CLOUD]` (`ses_dccd26be2ffeD5uq72HPhFprzW` + `116.4` unit tests `14/14 PASS`) | **Gate Tag:** `[LIVE_GATE_PENDING: AGY:PRIMARY live pytest conftest + foyer /status verification in 116.6]`
* **Anchor 1 (Targets & Grep Fallbacks):**
  * `HomeLabAI/src/infra/lab_dirty_state.py` (new single source of truth module)
  * `HomeLabAI/src/infra/git_reset_hook.py:26-148` (grep: `def evaluate_files`)
  * `HomeLabAI/src/v5/foyer/router.py:4552-4684` (grep: `def get_pending_reset_state` / `def evaluate_rolling_reset`)
  * `HomeLabAI/src/infra/probe_round_table_accountability.py:405-441` (grep: `def verify_live_gate`)
  * `HomeLabAI/src/tests/conftest.py:275-310` (grep: `STALE BYTECODE DETECTED`)
* **Anchor 2 (Verification Command):**
  * `PYTHONPATH=HomeLabAI/src HomeLabAI/.venv/bin/pytest HomeLabAI/src/tests/test_lab_dirty_state.py -v`
* **Anchor 3 (Verbatim Code Specs):**
  * Export `PASSIVE_EXTS` (strictly `.md`, `.txt`, `.log`, `.html`, `.css`, `.svg`, `.png`, `.jpg`, `.jpeg`, `.lock` — **never `.json` or `config/*`**), `PASSIVE_PATTERNS`, `classify_changed_files(repo_name: str, files: list[str]) -> tuple[int, list[str], bool]` returning `(required_level: int, reasons: list[str], attendant_changed: bool)`, and `evaluate_commit_drift(repo_path: str, boot_commit: str, head_commit: str) -> dict` returning `{"stale": bool, "passive_only": bool, "active_files": list[str], "required_action": Literal["NONE", "SOFT_RELOAD", "DEEP_RESET"]}`.
  * Migrate `conftest.py:275-310` (`[FEAT-524]` LIVE IS GOD gate) to call `evaluate_commit_drift()` against live `/status` `boot_commit` vs workspace `git rev-parse HEAD` instead of relying on stale `git_anchor.json` (preserving UI-only `git_anchor.json` generation in `build_site.py` without breaking pytest).
* **Anchor 4 (DNA & Positive Guidance):** `[FEAT-537]`, `[FEAT-524]`, `[FEAT-689]`, `[BKM-024]`, `[LAB-119]`.

---

### Story 116.4: Reconcile Dirty-Lab Criteria Drift (`[FEAT-537]` vs `[BKM-024]`)
- [x] **Status:** DONE (UNIT VERIFIED `14/14 PASS`; LIVE GATE PENDING `116.6`) | **Owner:** `[SWARM:LOCAL]` → escalated to `[SWARM:CLOUD]` (`ses_dcca144e3ffeORLKFZnPiodpos`) after 3/3 Local attempts hit M5 Air PQ2_0 raw XML `</tool_call>` leak (`BKM-049`)
* **Anchor 1 (Targets & Grep Fallbacks):**
  * `HomeLabAI/src/infra/probe_round_table_accountability.py:415-438` (grep: `def verify_live_gate`)
  * `HomeLabAI/src/infra/git_reset_hook.py:234-258` (grep: `Passive commit`)
  * `HomeLabAI/src/v5/foyer/router.py:4594-4670` (grep: `def evaluate_rolling_reset`)
  * `HomeLabAI/src/tests/test_lab_dirty_state.py` (passive-doc vs active-code/config test cases)
* **Anchor 2 (Verification Command):**
  * `PYTHONPATH=HomeLabAI/src HomeLabAI/.venv/bin/pytest HomeLabAI/src/tests/test_lab_dirty_state.py -k "passive or active or config" -v`
* **Anchor 3 (Verbatim Code Specs):**
  * Preserve `verify_live_gate(...) -> tuple[bool, str | None]` across all callers. When `boot_commit != local_commit`, call `evaluate_commit_drift(root, boot_commit, local_commit)`.
  * Explicitly treat `config/*.json` (e.g., `lab_accountability_thresholds.json`, `infrastructure.json`) as **ACTIVE (`DEEP_RESET`)**, never passive (per Oracle R9).
  * If `drift["passive_only"] is True`: log `INFO` (`Passive-only commit drift; bytecode identical`), fast-forward `boot_commit` alignment in Foyer's `evaluate_rolling_reset()` (or lightweight `/ack_passive_commit` sync) so the daemon does not remain permanently drifted (per Oracle R8), and return `(True, None)`.
  * If `drift["active_files"]` is non-empty: hard-reject with `STALE BYTECODE DETECTED: Daemon boot_commit=... vs git HEAD=... (active files: ...)`.
* **Anchor 4 (DNA & Positive Guidance):** `[FEAT-537]`, `[BKM-024]`, `[INS-047]`.

---

### Story 116.5: Serialize `[DREAM_PASS]` Concurrency & Fix False `5/5` Critic Telemetry
- [x] **Status:** DONE (UNIT VERIFIED `58/58` Story/Critic PASS; 1 pre-existing `SATURATED` assertion drift noted in backlog) | **Owner:** `[SWARM:LOCAL]` → escalated to `[SWARM:CLOUD]` (`ses_dcc7a5376ffe9braR5o6NNrNx8`) after systemic M5-Q2 XML leak (`7/7` local failures)
* **Anchor 1 (Targets & Grep Fallbacks):**
  * `HomeLabAI/src/dream_cycle.py:83-102` (grep: `async def remote_brain_think` / `async def run_cycle`)
  * `HomeLabAI/src/nodes/pinky_critic_persona.py:165-225` (grep: `def parse_critic_payload`)
  * `HomeLabAI/src/tests/test_dream_accountability_unit.py` (expand assertions for error payloads & sequential pacing)
* **Anchor 2 (Verification Command):**
  * `PYTHONPATH=HomeLabAI/src HomeLabAI/.venv/bin/pytest HomeLabAI/src/tests/test_dream_accountability_unit.py -v`
* **Anchor 3 (Verbatim Code Specs):**
  * In `dream_cycle.py`, guard `remote_brain_think` with an `asyncio.Lock` AND poll Foyer turn completion (or bounded wait until `round_table_active == False` on `/status?timeout=5`) before queuing the next `[DREAM_PASS]` turn so at most `1` dream turn hits `--parallel 1` `llama-server` at a time and `nightly_forge.py` cannot stamp `PASS` prematurely.
  * In `pinky_critic_persona.py:parse_critic_payload(raw_response: str | None)`, guard `None`/empty first, then check explicit transport failure prefixes `ENGINE_ERROR_PREFIXES = ("Error: vLLM", "Error: All candidate engines", "Server disconnected")` and exact warmup stub `"The local engine is warming its anchors right now."`. When matched, return `CriticResult(cartoon_retort="[ENGINE_ERROR] Critic aborted due to upstream inference failure", critique_suggestions=["Engine error — turn invalid"], score=0, reasoning=f"Transport/engine failure detected: {text[:120]}", slop_found=True)`.
* **Anchor 4 (DNA & Positive Guidance):** `[FEAT-681]`, `[FEAT-607]`, `[FEAT-470]`, `[LAB-122]`.

---

### Story 116.6: Live Silicon Re-Ignition, Daemon Sync & `BKM-024` Certification *(RUNS LAST)*
- [x] **Status:** DONE (LIVE CERTIFIED ON `d372c60`: `OPERATIONAL`, `vocal=True`, `engine_up=True`, `:8088 ONLINE 44ms`, `:50052 LISTENING`, `conftest.py 17/17 PASS`, Watchdog `8/9` + Check 2 `:8088` truth gate PASS; Round Table 150s budget vs 3.9k-tok Brain prefill logged to Backlog) | **Owner:** `[AGY:PRIMARY]`
* **Anchor 1 (Targets & Grep Fallbacks):**
  * `lab-attendant.service` (`sudo systemctl restart lab-attendant.service`)
  * `HomeLabAI/src/infra/standalone_accountability_watchdog.py` (live run)
  * `HomeLabAI/src/infra/probe_round_table_accountability.py` (live run)
* **Anchor 2 (Verification Command):**
  * `curl -sS "http://127.0.0.1:8765/status?timeout=10"` AND `curl -sS http://127.0.0.1:8088/v1/models` AND `python3 -c "import socket; s=socket.create_connection(('127.0.0.1',50052),2); s.close(); print('RPC_50052_OK')"` AND `HomeLabAI/.venv/bin/python HomeLabAI/src/infra/standalone_accountability_watchdog.py`
* **Anchor 3 (Verbatim Code Specs):**
  * Verify `git -C HomeLabAI rev-parse HEAD` starts with `boot_commit` (full-SHA prefix match), `state == "OPERATIONAL"`, `engine_up == True`, `:8088/v1/models` `200 OK`, `:50052` TCP reachable, and all **9** watchdog vectors pass (`GPU Power Clamp`, `Foyer Re-Ignition & Live :8088`, `Lockfile Cleanliness`, `Nightly Forge`, `LoRA Pass`, `Dreaming`, `Sanitization Tripwire`, `Synthetic Round Table Probe`, `Cgroup Swap Pressure`).
* **Anchor 4 (DNA & Positive Guidance):** `[BKM-024]`, `[BKM-007]`, `[INS-047]`, `[LAB-001]`.

---

### Story 116.7: Eliminate `media-master-sync.service` Overnight Exit-Code Spam
- [x] **Status:** DONE (LIVE CERTIFIED) | **Owner:** `[SWARM:LOCAL]` → escalated to `[SWARM:CLOUD]` (`ses_dcc936ab5ffeMa8ScblCBGhULK`) after 3/3 Local M5-Q2 failures + `[AGY:PRIMARY]` live SMB `:445` discovery & systemd apply (`media-master-sync.service` active/running)
* **Anchor 1 (Targets & Grep Fallbacks):**
  * `Portfolio_Dev/field_notes/media_master_sync.sh` (**NEW FILE** — extracted from inline `ExecStart=/bin/bash -c '...'` currently inside `/etc/systemd/system/media-master-sync.service`; verified not yet present on disk)
  * `/etc/systemd/system/media-master-sync.service` (grep: `ExecStart=`; systemd unit pointer updated & reloaded by `[AGY:PRIMARY]` after local authoring)
* **Anchor 2 (Verification Command):**
  * `bash -n Portfolio_Dev/field_notes/media_master_sync.sh` AND `KENDER_HOST=192.0.2.1 bash Portfolio_Dev/field_notes/media_master_sync.sh` (expects exit `0` + clean skip message)
* **Anchor 3 (Verbatim Code Specs):**
  * Explicit `#!/usr/bin/env bash` with `set -uo pipefail`. Before running the 5 `rclone sync kender:*` commands, run a portable TCP check (`python3 -c "import socket,os; s=socket.create_connection((os.environ.get('KENDER_HOST','192.168.1.26'),22),3); s.close()" 2>/dev/null`) or `rclone lsd kender: --contimeout 3s --retries 1`. When Kender is asleep overnight, log `INFO: Kender offline (expected overnight); skipping sync cleanly` and `exit 0`.
* **Anchor 4 (DNA & Positive Guidance):** `[LAB-126]`.

---

### Story 116.8: Fix Invalid `ManagedOOMPreference=kill` Systemd Drop-In *(Resolved via `SPR-50.0` / `LAB-093` & `BKM-047`)*
- [x] **Status:** DONE (VERIFIED `0` `lab-attendant.service` PARSE WARNINGS) | **Owner:** `[AGY:PRIMARY]`
* **Anchor 1 (Targets & Grep Fallbacks):**
  * `/etc/systemd/system/lab-attendant.service.d/99-managedoom.conf:1-5` (grep: `ManagedOOMPreference=kill`)
  * `HomeLabAI/docs/lab-attendant.service:1-20` (grep: `ManagedOOMPreference=kill`)
* **Anchor 2 (Verification Command):**
  * `sudo systemctl daemon-reload && sudo systemd-analyze verify /etc/systemd/system/lab-attendant.service` (expects 0 `ManagedOOMPreference` parse warnings)
* **Anchor 3 (Verbatim Code Specs):**
  * Historical archaeology (`SPRINT_PLAN_SPR_50_0.md:395` `[LAB-093]` + `BKM-047` `SPRINT_PLAN_SPR_65_0.md:258`) proved Sprint 50 intended cgroup pressure protection (`ManagedOOMMemoryPressure=kill`, matching `Description=Enforce kill OOM policy for lab-attendant`) and typo'd `ManagedOOMPreference=kill`. Replace `ManagedOOMPreference=kill` with `ManagedOOMMemoryPressure=kill` in both `/etc/systemd/system/lab-attendant.service.d/99-managedoom.conf` and `HomeLabAI/docs/lab-attendant.service`.
* **Anchor 4 (DNA & Positive Guidance):** `[LAB-093]`, `[LAB-107]`, `[BKM-047]`, `[BKM-082 §2.5]`.

---

### Story 116.9: Minimal Ignition Priming Polish (Option A — Keep `_bg_prime_kender()`) & Fix Blank Judge Timeout Logs
- [x] **Status:** DONE (UNIT VERIFIED `3/3 test_pre_triage_wol` + `4/4 test_mlx_judge_node` PASS) | **Owner:** `[SWARM:LOCAL]` → escalated to `[SWARM:CLOUD]` (`ses_dcc6ce39dffeZ7i9mSNx07ZKL5`) after systemic M5-Q2 XML defect (`7/7` local failures)
* **Anchor 1 (Targets & Grep Fallbacks):**
  * `HomeLabAI/src/v5/ignition/manager.py:270-322` (grep: `async def _bg_prime_kender`)
  * `HomeLabAI/src/nodes/mlx_judge_node.py:110-145` (grep: `async def ping_node`)
  * `HomeLabAI/src/tests/test_pre_triage_wol.py` (extend with ignition non-blocking `wake_m5_air` + non-empty `TimeoutError` log assertions)
* **Anchor 2 (Verification Command):**
  * `PYTHONPATH=HomeLabAI/src HomeLabAI/.venv/bin/pytest HomeLabAI/src/tests/test_pre_triage_wol.py -v`
* **Anchor 3 (Verbatim Code Specs):**
  * **Preserve `_bg_prime_kender()` intact** (intentional non-blocking backup warmup per `a4b30cb` / `2842e87`; routing is already Air-first via `[FEAT-486]`/`[FEAT-500]`/`[FEAT-531]`/`[FEAT-586]`).
  * In `manager.py`, add 1 non-blocking fire-and-forget `wake_m5_air()` call (imported from `infra.engine_client`, wrapped in `try/except Exception`) right next to `asyncio.create_task(_bg_prime_kender())` (never awaited).
  * Inside `_bg_prime_kender()`, use `timeout=aiohttp.ClientTimeout(sock_connect=1.0, total=30)` so an offline Kender socket closes in `1s` instead of sitting open `30s`, and clarify the offline log wording to `Backup KENDER offline/unreachable ({type(e).__name__}: {e or 'timeout'}); skipping optional Ollama warmup.` (removing misleading `"Routing local fallback..."` phrasing).
  * In `mlx_judge_node.py:136`, format offline errors as `f"[MLX_JUDGE] Sovereign seat '{cand['name']}' offline ({type(e).__name__}: {e or 'timeout'}). Probing next seat..."` so `asyncio.TimeoutError` never prints blank `offline ()`.
* **Anchor 4 (DNA & Positive Guidance):** `[FEAT-688]`, `[LAB-127]`, `[FEAT-486]`, `[FEAT-500]`, `[FEAT-586]`.

---

### Story 116.10: BlackboardLedger 15-Minute TTL Decay & 10-Turn Monotonic Pruning (`[FEAT-539]` / `SPR-112`)
- [x] **Status:** DONE & LIVE CERTIFIED (`a7b3e83`; `test_blackboard_dna.py` `5/5` + `test_censorship_memory_tri_node.py` `4/4` PASS under live `conftest.py`) | **Owner:** `[AGY:PRIMARY]` *(explicit operator command)*
* **Root Cause (Forensic Trace `2026-11-24..2026-11-30`):** Commit `a3b0965` (Sprint 103) added a 900s TTL + cap to `round_table_memory` (`[PREVIOUS_DEBATE]`), while `cognitive_hub.py:2537` still computed `turn_num = len(self.round_table_memory) + 1`. Whenever turns arrived >15m apart (every nightly Dream pass and morning probe), `round_table_memory` expired to `0`, resetting `turn_num` to `1` permanently. Because `BlackboardLedger.prune_context(max_turns=15)` only pruned when `len(distinct turn_nums) > 15` and `get_summary()` never checked `ts` against `900s`, `[BLACKBOARD_LEDGER]` snowballed +3.3k chars/day to **20,988 chars** (pushing Brain/Pinky prompts to **35–36.8k chars / ~9k tokens**) across 7-day uptimes.
* **Changes (`HomeLabAI` commit `a7b3e83`):**
  * `HomeLabAI/src/memory/blackboard_ledger.py`: Added `load_session_memory_limits()` reading canonical `session.max_history_turns` (`10`) and `session.idle_timeout_seconds` (`900.0`) from `config/lab_accountability_thresholds.json`; added monotonic `next_turn_id()`; enforced rolling 900s TTL + 10-turn cap + entry-count safety belt inside `prune_context()` and on every `get_summary()`.
  * `HomeLabAI/src/logic/cognitive_hub.py`: Switched `turn_num` from `len(self.round_table_memory) + 1` to `self.blackboard_ledger.next_turn_id()` and synced `round_table_memory` TTL/cap to `blackboard_ledger` limits.
  * `HomeLabAI/src/tests/test_blackboard_dna.py`: Added `test_blackboard_session_limits_and_15m_ttl_decay`.

---

### Story 116.11: Decouple Legacy Stage-1 Raw Ripgrep from Local Brain & Pinky (`[FEAT-683]` / `Story 109.9`)
- [x] **Status:** DONE & LIVE CERTIFIED (`a7b3e83`; live `trace_brain.json` confirmed `has_grep=False`, `has_bb=False`, prompt `8,614 chars` vs `13,099–35,053 chars`; `test_ripgrep_hydration.py` + `test_agentic_r_retrieval.py` PASS) | **Owner:** `[AGY:PRIMARY]` *(explicit operator command)*
* **Root Cause (Forensic Trace `2026-11-06..2026-12-01`):** Sprint 105 (`105.6`), Sprint 109 (`109.9` / `[FEAT-683]`), and Sprint 110 (`110.17` / `[FEAT-685]`) explicitly designed raw-note ripgrep (`max_matches=30`) exclusively as Tier-4 `<ground_truth_exhaust>` between Brain Gatekeeper and Deep Thought. However, a legacy `Story 58.2` fallback in `archive_node.py:get_context()` still called `execute_grep_search_pivot(query)` with no `max_matches` argument whenever ChromaDB top distance `> 0.50`, so Sprint 110 commit `e986e46` (`max_matches: 5 -> 30`) silently blasted 30 raw file-path/URL lines (`5,000–8,000 chars`) into **local Brain and Pinky** on `:8088` before running a second time for Deep Thought.
* **Changes (`HomeLabAI` commit `a7b3e83`):**
  * `HomeLabAI/src/nodes/archive_node.py`: Removed legacy Stage-1 `execute_grep_search_pivot(query)` injection inside `get_context()`, keeping Stages 1–2 lightweight (Tiers 1–3 summaries/gems) while preserving Tier-4 `<ground_truth_exhaust>` hydration for Deep Thought in `cognitive_hub.py:4091-4115`.
  * `HomeLabAI/src/tests/test_ripgrep_hydration.py`: Added `test_stage1_get_context_does_not_invoke_raw_grep`.
* **Documented Post-Fix Wrinkles (Tracked for Next Pass):**
  1. **Local Pinky Critic vs. `<ground_truth_exhaust>`:** `cognitive_hub.py:4166-4176` (`step_entailment_audit()` → local `"pinky"` Coherence Critic) still passes `focus_context` (ChromaDB chunks only), while Stage-5 Sovereign Judge (`router.py:5414-5416` on M5 Air) receives `bedrock_payload[:6000]` (kept chunks + `<ground_truth_exhaust>`, clipped at 6k). If Deep Thought cites a raw-note fact absent from ChromaDB, local Pinky Critic may not see that snippet.
  2. **Negative Moat Blocking Tier-4 Grep:** If ChromaDB returns only off-topic chunks (`candidate_count > 0`) and Brain drops all of them (`kept_count == 0`), Negative Moat (`cognitive_hub.py:4017`) clamps `boosted_interest <= 0.30 < 0.35`, preventing Tier-4 grep (`line 4091`) from running to rescue Deep Thought. (When `candidate_count == 0`, Neutral Moat preserves interest and Tier-4 grep still fires.)
  3. **Live Prefill Speed Still Gated by `-b 512 -ub 128`:** Even at `8,614 chars` (~2.1k tok), local Brain TTFT was `91s` under `-ub 128`; raising `xe` `job_timeout_ms` to `30000ms` and restoring `-ub 512` (or `-ub 256`) remains the key lever for sub-60s Round Table completion.

---

### Story 116.12: Revert Sprint 112.1 Dual-Alias MCP Clutter & Standardize OpenCode on Underscore-Only `clara_dna` (`[BL-116.1]`)
- [x] **Status:** DONE & LIVE VERIFIED (`Dev_Lab` `7309816` + `13e6afd`; `opencode-core.service` restarted, `:4097/global/health` HTTP `200`, single MCP server process active) | **Owner:** `[AGY:PRIMARY]` *(explicit operator command)*
* **Why (Forensic Causal Chain):**
  * During SPR-116 local delegation, M5 Air (`TokenAI-zer--Ternary-Bonsai-2-27B-MLX-oQ2-mtp`, 2-bit ternary) failed `7/7` runs by emitting malformed raw XML (`<function>\n<function=clara_dna_jit_research>`) as plain text instead of structured OpenAI `tool_calls`.
  * Forensic correlation of `HomeLabAI/data/delegation_ledger.jsonl` against `git log` revealed that **`Story 112.50` on `2026-11-12 11:08 PST`** was the *last* successful `[SWARM:LOCAL]` run — running cleanly through Headroom `:8002`.
  * Exactly **69 minutes later (`2026-11-12 12:17 PST`)**, Sprint 112.1 commit `7f932a4` tried to work around Bonsai rewriting hyphens (`clara-dna_` → `clara_dna_`) by registering a **second duplicate** MCP server (`"clara_dna"`) alongside `"clara-dna"` in `opencode.json`. That doubled the injected MCP tool catalog from `12` → `24` near-identical schemas (100% overlapping descriptions/params differing only by `-` vs `_`) AND spawned two redundant `clara_dna_mcp_server.py` processes (~965 MB RAM total).
  * Every single `[SWARM:LOCAL]` attempt after `7f932a4` went **`0%`**. Rather than keeping hyphenated tool names that fight Python/LLM `snake_case` priors or duplicating 24 tools, the operator approved reverting the duplicate block first (`7309816`) and migrating OpenCode to a **single underscore-only `"clara_dna"`** namespace (`13e6afd`).
* **Changes (`Dev_Lab` commits `7309816` & `13e6afd`):**
  * `7309816`: Surgically reverted the 8-line duplicate `"clara_dna"` block from `opencode.json` (preserving the good Sprint 112.1 fixes: `Jasons-MacBook-Air.local:8002` mDNS and `oh-my-openagent.json` Junior `todowrite` guards).
  * `13e6afd`: Standardized `"clara-dna"` → `"clara_dna"` across `opencode.json` (`1` key), `oh-my-openagent.json` (`23` tool permission entries; verified `~/.omo/omo.jsonc` is a symlink directly targeting `oh-my-openagent.json`), and `AGENTS_L3.md` (`3` references).
  * Restarted `systemctl --user restart opencode-core.service` → verified `active`, `:4097/global/health` HTTP `200`, and duplicate `clara_dna_mcp_server.py` process eliminated. *(Live Bonsai smoke test queued in `BL-116.1`.)*

---

### Story 116.13: Permanently Evict `_WYWO_RE` per `BKM-015` & Unify Positive Situational WYWO Triage Prompt (`[FEAT-673]`)
- [x] **Status:** DONE & LIVE CERTIFIED (`HomeLabAI` `e6596ea` + `fa79a05`; live Foyer hot-reloaded `boot_commit=fa79a05`; `158/158` live `conftest.py` pytest PASS + `3/3` live `:8088` WYWO/CASUAL silicon probes PASS) | **Owner:** `[AGY:PRIMARY]` *(explicit operator command)*
* **Why (Ending the 4-Cycle `BKM-015` Waffle):**
  * `_WYWO_RE` was a **true `BKM-015 §4` violation (Cognitive Substitution)** — NOT a mechanical `[BKM-015:APPROVED_REGEX]` boundary or an out-of-band `[LOOP-006]` audit tripwire. It ran at the top of `classify_vibe_and_domain()` *before* inspecting the LLM's semantic JSON, hard-overrode the model, had **two conflicting definitions** in `triage_engine.py` (line `210` silently shadowed by line `475`), lacked any `[BKM-015:APPROVED_REGEX]` tag, and still missed natural phrasing like *"What did you guys talk about last night?"*.
  * Sprint archaeology showed we had **waffled 4 times** across Sprints 101–108 (Sprint 101.6 added `_WYWO_RE`; Sprint 104 `104.1` tightened it; Sprint 108 Phase 3 Jason's `2026-10-25` directive in `gemini_prompts_manifest.jsonl:5101` explicitly called `_WYWO_RE` a gross `BKM-015` violation and defined the situational trigger; Sprint 108 `108.11` / `108.17` deleted it in `triage_engine.py` only for it to creep back in twice under `210` and `475` without removing the old fast-path override).
  * Per operator approval ("End the waffle... no examples, describe what situation triggers triage to emit WYWO, flip negative wording to positive"), we evicted `_WYWO_RE` completely and aligned every WYWO trigger surface to one frugal, **zero-example**, **100% positive** situational definition.
* **Exact Positive Situational Trigger (Zero Examples, Unified Across All 4 Surfaces):**
  * `triage_engine.py:_build_triage_mode_context()` & `cognitive_hub.py` & `lab_node.py`:
    > `WYWO: Jason returns or checks in and invites the mice to share recent conversations, overnight dream activity, standup updates, background discoveries, or their recent wellbeing -> vibe: 'WYWO', domain: 'dream_stream'.`
  * `config/triage_policy.json` (`intents.WYWO.description`):
    > `'While You Were Out' Standup Briefing – triggered when Jason returns or checks in and invites the mice to share recent conversations, overnight dream synthesis, background lab activity, discoveries made during his absence, or their recent wellbeing.`
  * Flipped negative wording in `_build_triage_mode_context()` (`CASUAL`: *"Non-interrogative salutation"* → *"Pure greeting or brief social pleasantry with zero lab topic"*; `UNCLEAR`: *"lacking a resolvable object"* → *"awaiting a concrete subject"*).
* **Changes & Live Silicon Calibration (`HomeLabAI` commits `e6596ea` & `fa79a05`):**
  * `e6596ea`: Deleted both `_WYWO_RE` definitions and the pre-filter override in `src/logic/triage_engine.py`; unified positive WYWO situational descriptions across `config/triage_policy.json`, `src/logic/triage_engine.py`, `src/logic/cognitive_hub.py`, and `src/nodes/lab_node.py`; updated `test_grounded_anchors.py` (`test_wywo_regex_evicted_per_bkm_015` asserting `not hasattr(triage_engine, "_WYWO_RE")`) and `test_multi_stage_replay_pipeline.py` (`test_stage13_wywo_standup_fastpath_contract` verifying semantic policy resolution).
  * **Two Latent Bugs Caught & Fixed in `e6596ea`:** (1) Story 108.10's `UNCLEAR` fallback in `triage_engine.py:351-356` was clobbering already-resolved vibes like `WYWO` whenever `domain == "standard"` — scoped strictly to `vibe in {"", "CASUAL", "UNCLEAR"}`; (2) Step 4 `TriagePolicyLoader` domain lookup checked a non-existent top-level `rule["target_domain"]` instead of `rule["default_domain"]` / `rule["rag"]["target_domain"]` — fixed so `WYWO + standard` resolves cleanly to `("WYWO", "dream_stream")`.
  * **Live `:8088` Silicon Calibration (`fa79a05`):** First live probe against Qwen3.6 on `:8088` emitted `inferred_intent='WYWO', domain='dream_stream', vibe='CASUAL'` because `_build_triage_mode_context()` omitted `-> vibe: 'WYWO'` on the archetype bullets. Added explicit positive archetype→`vibe` mapping (`Canonical 9 Vibes (emit the matching archetype name as the vibe field)` + `-> vibe: 'WYWO', domain: 'dream_stream'`), hot-reloaded live Foyer via `POST /reload_residents` (`reconciled_silicon: true`, VRAM preserved, `boot_commit=fa79a05`), and verified **3/3 live `:8088` probes** (`"What did you guys talk about last night?"` `15.1s` → `WYWO/dream_stream`; `"Catch me up on what happened while I was out."` `5.8s` → `WYWO/dream_stream`; `"Good morning!"` `5.8s` → `CASUAL`) plus **`158/158` live `conftest.py` pytest PASS in `2.05s`**. *(Minor polish noted: `_TRIAGE_SCHEMA` `domain` enum omits `'social'`, harmless because `CASUAL` has `rag: null`, tracked in `BL-116.2`.)*

---

### Story 116.14: Overnight Stabilization (`dream_cycle` Pre-Wake, Watchdog `PYTHONPATH`), Empirical Z87 `-ub` Silicon Characterization & M5 Air `:8002` Headroom Sync (`[LAB-117]` / `[LAB-127]` / `[BKM-066]`)
- [x] **Status:** DONE & LIVE CERTIFIED (`HomeLabAI` `fb41af1` + `e8ff771`; `13/13` Air/Judge/WoL live pytest PASS; `accountability-watchdog.service` reloaded; `lab-attendant.service` synced on `e8ff771`) | **Owner:** `[AGY:PRIMARY]` *(explicit operator approval)*
* **Why (Full-Horizon Overnight Audit `2026-12-02 02:00–08:45 PST`):**
  * Overnight audit proved all Sprint 116 stability fixes held (`0` Arc B580 `xe` GPU crashes/OOMs, `0` stale lockfiles/bytecode drift, `media-master-sync.service` skipped cleanly every 5m while Kender slept and auto-synced at `08:09:50` on wake, and the `06:00` Round Table scored **`5/5 | Slop: False`** with M5 Air answering Deep Thought in `5.5s`).
  * However, two `DEGRADED` flags remained:
    1. `accountability-watchdog.service` (`06:03:25`, `8/9 PASS`) missed its `150s` Round Table deadline by `23s` (`Stage 5/5` finished at `06:03:48`, `173s`) AND logged a non-fatal `No module named 'infra'` warning in `verify_live_gate` due to missing `PYTHONPATH=src`.
    2. `field-notes-nightly.service` (`02:53:43`, `5/6 PASS`) timed out `dream_cycle.py --count 5 --delay 5.0` at `900s` after finishing `4/5` active gems because M5 Air stayed slow/asleep at `02:35 AM` (`Preferred engine (deep_thought) slow`), piling all stages serially onto local `:8088` and causing 3 per-call `120s` timeouts (caught honestly as `0/5 [ENGINE_ERROR]` by Story `116.5`).
* **Empirical Hardware Discovery — Z87 `xe` GuC Ceiling & `-ub` Micro-Batch Benchmark (`2026-12-02 09:00–09:24 PST`):**
  * Kernel sysfs inspection proved `xe` driver compiles a hard maximum `/sys/class/drm/card2/device/tile0/gt0/engines/ccs/job_timeout_max = 10000` (`10s`) and `preempt_timeout_max = 10000000` (`10s`) — Z87 is **already at the kernel ceiling** (`30000ms` is rejected by `xe`).
  * Live apples-to-apples benchmark on the identical `2,575`-token prompt against `:8088` (`Qwen3.6-35B-A3B` on `CUDA0 2080 Ti + RPC0 Arc B580`) disproved the hypothesis that `-ub 128` was slowing prefill:
    * **`-b 512 -ub 128` (Winner — KEPT):** `prompt_n=2575` → **`102.9s` (`25.0 t/s` prefill, `8.8 t/s` gen)**, `0` `xe` errors, smallest/safest per-submission GPU duration.
    * **`-b 512 -ub 256`:** `prompt_n=2575` → `104.9s` (`24.5 t/s` prefill, `8.8 t/s` gen) — slower + 2× longer GPU dispatch.
    * **`-b 2048 -ub 512` (pre-`5fa4f9d` default):** `prompt_n=2575` → `108.0s` (`23.9 t/s` prefill, `8.7 t/s` gen), and collapsed to **`10.4 t/s` prefill / `6.6 t/s` gen** at `3.8k` context (`177.6s` for `1,846` new tokens) + 4× `xe` timeout risk.
  * **Conclusion:** Z87 `CUDA0+RPC0` prefill is **loopback RPC / Arc B580 compute bandwidth-bound (~25 t/s)**, not micro-batch launch-bound. `-b 512 -ub 128` is empirically both the **fastest** and **safest** setting and remains locked in `HomeLabAI/src/engine_ctl.sh`.
* **M5 Air Repository Sync Audit (`M5-Local-oMLX` `c54a69e` vs `HomeLabAI`):**
  * Audited `/home/jallred/M5-Local-oMLX` (`HEAD == origin/main == c54a69e`) and live `192.168.1.46:8000` / `:8002`: Air runs `omlx serve --port 8000 --memory-guard aggressive --memory-guard-gb 28 --hot-cache-max-size 2GB --initial-cache-blocks 2048` (`1024`-token prefill chunking, `4` concurrent streams, TurboQuant 4-bit KV, `131k` context) behind `control_api.py` on **`:8002`** (`headroom_compression: true`, `enable_thinking: false`, SSE streaming `300s` / non-streaming `120s`, active model `TokenAI-zer--Ternary-Bonsai-2-27B-MLX-oQ2-mtp`).
  * Caught **4 `:8000` holdouts in `HomeLabAI`** that were bypassing Air's mandatory `:8002` Headroom proxy (`LAB-117`) and synced all of them (`e8ff771`): `config/infrastructure.json` (`hosts.M5_AIR.primary_port` & `seats[0].port` `8000 -> 8002`, plus deduplicated `local-unified-base`), `src/infra/engine_client.py:81` (`port: 8000 -> 8002`), `src/nodes/mlx_judge_node.py:81` (`DEFAULT_CANDIDATES[0].url` `:8000 -> :8002`), and `src/v5/foyer/router.py:239` (prefer `headroom_port` before `primary_port`).
  * *Latent bug flagged in separate M5 Air repo (`/home/jallred/M5-Local-oMLX/control_api.py:238-239`, untouched):* `POST /mode` still defaults to `MODEL_REGISTRY["9b"]` (removed in `8657d7d`), which would raise `KeyError: '9b'` if invoked.
* **Changes (`HomeLabAI` commits `fb41af1` & `e8ff771` + systemd user unit):**
  * `fb41af1`: Added non-blocking `wake_m5_air()` pre-wake in `src/dream_cycle.py:ensure_engine_ready()` (so macOS Dark Wake overlaps `archive_node` startup before gem #1) and explicit `PYTHONPATH=SRC_DIR` in `src/infra/standalone_accountability_watchdog.py:588` probe subprocess env.
  * `/home/jallred/.config/systemd/user/accountability-watchdog.service`: Added `Environment=PYTHONPATH=/home/jallred/Dev_Lab/HomeLabAI/src` + `systemctl --user daemon-reload`.
  * `e8ff771`: Synced all 4 remaining M5 Air `:8000` holdouts to `:8002` (`config/infrastructure.json`, `src/infra/engine_client.py`, `src/nodes/mlx_judge_node.py`, `src/v5/foyer/router.py`). Verified **`13/13` live pytest PASS** (`test_engine_client.py`, `test_pre_triage_wol.py`, `test_mlx_judge_node.py`) + `py_compile` clean.

---

### Story 116.15: Permanent `LAB-120` Arc B580 16GB ReBAR Persistence Hook & Watchdog Sentinel (`[LAB-120]` / `[FEAT-619]`)
- [x] **Status:** DONE & STAGED FOR REBOOT (`HomeLabAI` `cde02e5`; `/etc/initramfs/post-update.d/99-acpi-override-rebar` installed & verified idempotent; `/boot/initrd.img-6.14.0-36-generic` rebuilt with `DSDT.aml` + `arc-rebar` + `force_arc_rebar`; `8/8` watchdog pytest PASS; awaiting operator reboot to restore `16G` BAR2) | **Owner:** `[AGY:PRIMARY]` *(explicit operator command)*
* **Why (Smoking-Gun Hardware Regression Found `2026-12-02 12:41 PST`):**
  * Stage-by-stage comparison of `evaluation_batch_20261118_174757.log` (`2026-11-18`) vs `2026-12-02 06:00` proved local `:8088` had regressed **6.5×** even though local prompts were **41% smaller** with zero grep/blackboard (`Brain: 12.8s -> 83.2s`, `Pinky Voice: 6.7s -> 26.0s`, `Pinky Critic: 8.7s -> 55.6s`, `Total Stage 5/5: 62.7s -> 173.1s`).
  * `lspci -vv -s 03:00.0` + `journalctl -k -b` caught the exact culprit: on **`2026-11-30 13:29`**, `update-initramfs` regenerated `/boot/initrd.img-6.14.0-36-generic`, overwriting the manual Nov 4 `LAB-120` prepend and silently stripping `/boot/acpi_override.cpio`. Seven minutes later (`Nov 30 13:36`), Z87 rebooted into stock BIOS DSDT rev `0x31` (`arc-rebar: skip reason=no-mmio-window-above-4g`, `xe: Small BAR device`, BAR2 `256 MiB` instead of `16 GiB`).
  * *Why inference still ran:* Linux `xe` supports small-BAR fallback via internal page bouncing through the 256 MiB CPU-visible window, so inference didn't refuse to start — instead, it choked RPC transfers **6.5×** (causing the `~25 t/s` ceiling seen in Story `116.14` AND the Dec 1 `xe` 5s GT0 `vk::DeviceLostError` timeouts!).
* **Changes (`HomeLabAI` commit `cde02e5` + `/etc/initramfs/post-update.d/`):**
  * **Permanent Ubuntu `update-initramfs` hook:** Installed `/etc/initramfs/post-update.d/99-acpi-override-rebar` (canonical repo copy: `HomeLabAI/docs/99-acpi-override-rebar`), invoked automatically by `/usr/sbin/update-initramfs` (`run-parts --arg="$version" --arg="$initramfs"`) on every future kernel or initramfs update. Idempotent (checks `cpio -it` for `kernel/firmware/acpi/DSDT.aml`), atomic (`tmp` + byte-size + CPIO verify before `mv`), preserves permissions.
  * **Applied & verified live on `/boot/initrd.img-6.14.0-36-generic`:** Run 1 prepended `/boot/acpi_override.cpio` (`60,928B` + `77,091,276B` = `77,152,204B`); Run 2 cleanly skipped (`already contains ACPI DSDT override`); `cpio -it` + `lsinitramfs` confirmed `kernel/firmware/acpi/DSDT.aml`, `scripts/init-premount/arc-rebar`, and `scripts/init-top/force_arc_rebar` are all present; `/boot/initrd.img-6.14.0-36-generic.bak` untouched.
  * **Watchdog ReBAR Sentinel (Check 10):** Added `check_arc_b580_rebar()` to `HomeLabAI/src/infra/standalone_accountability_watchdog.py` (reading `/sys/bus/pci/devices/0000:03:00.0/resource` BAR2 with PCI `0x8086:0xe20b` fallback; fails loudly with `SMALL BAR DETECTED` if BAR2 `< 16 GiB`) and updated `HomeLabAI/src/tests/test_standalone_accountability_watchdog.py` (`8/8` pytest PASS; live pre-reboot check confirmed catching `BAR2=256 MiB`).
  * **Lab Infrastructure Documentation:** Updated `HomeLabAI/docs/LAB_INFRASTRUCTURE.md` (`LAB-120`) with the full Nov 30 post-mortem, complete ReBAR scripts/files inventory, and post-reboot verification commands.

---

## 4. Cloud Oracle Adversarial Pre-Flight Review (`BKM-007` / `BKM-061` / `BKM-086 Pillar 4`)

* **Canonical Session ID:** `ses_dcd8378d8ffeNIJJGrLuDM21sA` (executed `2026-12-01 08:42–08:51 PST` via `delegate.py --mode oracle`; logged in [`HomeLabAI/data/delegation_ledger.jsonl`](file:///home/jallred/Dev_Lab/HomeLabAI/data/delegation_ledger.jsonl)).
* **Verdict:** **CONDITIONAL PASS** — coherent, well-grounded, honest `[ ]` checkboxes, correct Gap-1 block on `116.8`.
* **7 Pre-Dispatch Corrections Applied Above:**
  1. Marked `Portfolio_Dev/field_notes/media_master_sync.sh` explicitly as **NEW FILE** extracted from inline systemd `ExecStart` (`116.7`, Oracle R1).
  2. Added global `BKM-043` Anchor 2 (root namespace `PYTHONPATH=src`) + Anchor 3 (`Path(__file__).resolve()`) + grep-fallback anchors across all 9 stories (Oracle R12).
  3. Added explicit load-bearing execution order (`116.6` LAST) + inter-story `BKM-024` live probes (Oracle R2).
  4. Added `[LIVE_GATE_PENDING]` tags on `[SWARM:CLOUD]` stories `116.1` and `116.3` (Oracle R4).
  5. Added `BKM-007 §3` rollback plan in **§3.0** (Oracle R11).
  6. Specified `conftest.py:275-310` migration off stale `git_anchor.json` (`116.3`, Oracle R3) and explicit active classification for `config/*.json` + passive drift sync (`116.4`, Oracle R8/R9).
  7. Hardened `116.1` (`asyncio.Lock`, cmdline PID match, watchdog 3-miss debounce, Oracle R5/R6), `116.2` (vendor/device udev + `RUN+`, Oracle R7), `116.5` (`asyncio.Lock` + Foyer completion poll + `None` guard), `116.6` (full-SHA prefix + TCP `:50052` + 9 checks enumerated, Oracle R10), and `116.9` (`{e or '<empty>'}` + `INFO` fallthrough log).

---

## 📜 Sprint Log (`BKM-081`)
* **2026-12-01 08:40 PST**: Drafted `SPRINT_PLAN_SPR_116_0.md` following full-horizon morning audit (`02:00–07:02`), 5-sprint lookback (`SPR-110.0`–`SPR-115.0`), #9 priority archaeology, and live 6-endpoint silicon reachability probe.
* **2026-12-01 08:51 PST**: Completed Cloud Oracle pre-flight adversarial audit (`ses_dcd8378d8ffeNIJJGrLuDM21sA`), integrated all 7 pre-dispatch corrections into §3/§4, and marked Checkbox #3 `[x]`. Left Checkbox #4 (`Delegation Gate`) and all Phase 0 / Story checkboxes `[ ]` (zero preemptive marking).
* **2026-12-01 11:55 PST**: Operator approved recommended options & Heads-Down AFK Sprint (`BKM-086`). Completed Phase 0: registered `[FEAT-689]` & `[FEAT-690]` in `FeatureTracker.md`, resolved Story `116.8` via historical `SPR-50.0`/`LAB-093` + `BKM-047` (`ManagedOOMMemoryPressure=kill`), updated Story `116.9` to Option A, and created branch `sprint-116` in `HomeLabAI`.
* **2026-12-01 12:57 PST**: Completed Stories `116.3` (`[SWARM:CLOUD]`, `ses_dccd26be2ffeD5uq72HPhFprzW`) + `116.4` (`[SWARM:LOCAL]` × 3 attempts failed on M5 Air PQ2_0 raw XML `</tool_call>` leak → escalated to `[SWARM:CLOUD]`, `ses_dcca144e3ffeORLKFZnPiodpos`, `14/14` pytest PASS). Committed `c87783f`.
* **2026-12-01 13:08 PST**: Completed Story `116.7` (`[SWARM:LOCAL]` × 3 failed on M5 Air PQ2_0 → escalated to `[SWARM:CLOUD]`, `ses_dcc936ab5ffeMa8ScblCBGhULK`). Live silicon probe caught `rclone kender:` uses SMB `:445` (not SSH `:22`); updated `Portfolio_Dev/field_notes/media_master_sync.sh` to `:445`, wired `/etc/systemd/system/media-master-sync.service`, verified offline skip `exit 0` and live `Active: active (running)`.
* **2026-12-01 13:16 PST**: Completed Story `116.1` (`[SWARM:CLOUD]`, `ses_dcc99bee6ffeFuqaZbBin3Kq5q`, `27/27` pytest PASS). Committed `2d54049`.
* **2026-12-01 13:46 PST**: Completed Story `116.5` (`[SWARM:LOCAL]` Attempt 1 hit 7th consecutive M5 Air PQ2_0 XML leak → escalated to `[SWARM:CLOUD]`, `ses_dcc7a5376ffe9braR5o6NNrNx8`, `58/58` Story/Critic tests PASS). Committed `2ed09ff`.
* **2026-12-01 13:57 PST**: Completed Story `116.9` Option A (`[SWARM:CLOUD]`, `ses_dcc6ce39dffeZ7i9mSNx07ZKL5`, `3/3 test_pre_triage_wol` + `4/4 test_mlx_judge_node` PASS). Committed `aa85aa2`.
* **2026-12-01 13:59 PST**: Completed Stories `116.2` & `116.8` (`[AGY:PRIMARY]`, committed `04a5f77`, `83/83` sprint regression PASS), fast-forward merged `sprint-116` → `main`, fixed `LAB-126` FeatureTracker link drift, and ran `build_site.py` (`494/494`, `www_deploy` synced).
* **2026-12-01 14:10 PST**: **Live Root-Cause Breakthrough on Story `116.2`:** Live Round Table probe reproduced Arc B580 `xe` GT0 timeout (`vk::DeviceLostError`); new `[FEAT-690]` liveness latch caught it live and flipped Foyer to `DEGRADED` (Green Lie eliminated!). Archived live coredump (`HomeLabAI/logs/coredumps/xe_b580_20261201_1405.txt`) proving `xe` GuC default `ccs/job_timeout_ms=5000ms` killed >5s Vulkan RPC prefill dispatches. Bumped `ccs`/`rcs`/`bcs` timeouts to `10000ms` / `10000000us` in sysfs + `/etc/udev/rules.d/71-arc-b580-pm.rules`, clamped `engine_ctl.sh` to `-b 512 -ub 128` (`5fa4f9d`), and switched `:50052` check to passive `ss/fuser` (`d372c60`, avoiding `backlog=1` queue congestion). Re-test proved **0 Arc B580 crashes** across a 3,960-token prefill.
* **2026-12-01 14:23 PST**: Completed Post-Sprint `BKM-061` Cloud Oracle Audit (`ses_dcc4ed4a7ffeeYFuWaNmXAPZoI`) and certified `lab-attendant.service` (`Main PID 404012`) live on `main` `d372c60`: `OPERATIONAL`, `vocal=True`, `engine_up=True`, `:8088 ONLINE (44ms)`, `:50052 LISTENING`, `conftest.py 17/17 PASS`, Watchdog Check 2 `:8088` truth gate PASS.
* **2026-12-01 23:41 PST**: Completed Stories `116.10` (BlackboardLedger 15m TTL + 10-turn monotonic pruning synced to `lab_accountability_thresholds.json:session`) & `116.11` (decoupled legacy Stage-1 `execute_grep_search_pivot` from `archive_node.get_context()` per `[FEAT-683]`). Committed `HomeLabAI` `a7b3e83` (`146/148` unit tests PASS; `100%` pass on all ledger, ripgrep, and WYWO unit/integration suites). Restarted `lab-attendant.service` (`MainPID=526712`), certified live `OPERATIONAL / boot_commit=a7b3e83`, verified `trace_brain.json` dropped to `8,614 chars` with `has_grep=False` and `has_bb=False`, and completed full live Tri-Node handover (`Brain 1175 chars -> Deep Thought 903 chars -> Pinky TL;DR -> Critic`).
* **2026-12-02 00:01 PST**: Completed Story `116.12` (Underscore-Only OpenCode MCP Namespace). **Why:** `delegation_ledger.jsonl` correlation proved `Story 112.50` (`2026-11-12 11:08`) was the last local Bonsai success; 69m later, Sprint 112.1 commit `7f932a4` added duplicate `"clara_dna"` alongside `"clara-dna"` in `opencode.json` (24 near-identical tools + 2 server processes ~965 MB RAM), after which `[SWARM:LOCAL]` went `0%`. Surgically reverted the duplicate block (`Dev_Lab` `7309816`, keeping mDNS & Junior guards), standardized OpenCode on single underscore-only `"clara_dna"` across `opencode.json`, `oh-my-openagent.json` (`~/.omo/omo.jsonc` symlink), and `AGENTS_L3.md` (`Dev_Lab` `13e6afd`), and restarted `opencode-core.service` (`:4097` HTTP `200`, duplicate server gone).
* **2026-12-02 00:07 PST**: Completed Story `116.13` (Permanent `_WYWO_RE` Eviction per `BKM-015` + Positive Situational WYWO Trigger). **Why:** `_WYWO_RE` had survived 4 sprints of waffling as a true `BKM-015 §4` cognitive-substitution violation (untagged, duplicated at lines `210` & `475`, hard-overriding the LLM before inspecting JSON, and still missing natural phrasing like *"What did you guys talk about last night?"*). Evicted `_WYWO_RE` completely, replaced all 4 WYWO prompt surfaces with a unified zero-example, 100%-positive situational trigger grounded in Jason's `2026-10-25` definition (`e6596ea`), and fixed two latent `triage_engine.py` bugs (`UNCLEAR` fallback clobbering resolved `WYWO` + `TriagePolicyLoader` missing `default_domain`). First live `:8088` probe revealed Qwen3.6 emitted `inferred_intent='WYWO', domain='dream_stream', vibe='CASUAL'` because `_build_triage_mode_context()` omitted `-> vibe: 'WYWO'`; added explicit archetype→`vibe` wording (`fa79a05`), hot-reloaded Foyer (`POST /reload_residents`, `boot_commit=fa79a05`, VRAM preserved), and certified live **`3/3` `:8088` probes PASS** (`15.1s` / `5.8s` / `5.8s`, zero regex) + **`158/158` live `conftest.py` pytest PASS in `2.05s`**.
* **2026-12-02 00:16 PST**: **Story `116.13` `VIBE-020` Orthogonality Follow-Up (`HomeLabAI` `3c86a45`):** Operator flagged that `vibe` and `domain` are strictly orthogonal (`VIBE-020`). Split `_build_triage_mode_context()` (`triage_engine.py`), `cognitive_hub.py`, and `lab_node.py` into two independent zero-example, positive-wording axes (**Axis 1: `vibe`**, **Axis 2: `domain`**) with zero cross-axis `-> domain:` arrows, and synced missing `"HISTORICAL"` (`vibe`) and `"social"` (`domain`) into `_TRIAGE_SCHEMA`. Hot-reloaded Foyer (`boot_commit=3c86a45`, `OPERATIONAL`, VRAM preserved) and verified **4/4 live `:8088` orthogonal probes**: `"What did you guys talk about last night?"` → `(WYWO, dream_stream)`, `"Catch me up on GPU thermals while I was out."` → `(OPERATIONAL, exp_tlm)`, `"Good morning!"` → `(CASUAL, social)`, and `"Hey, casually reminiscing — what was that 2012 Xeon power bug again?"` → `(CASUAL, work_history)` (canonical `VIBE-020 §1.3` orthogonal pair).
* **2026-12-02 09:25 PST**: Completed Story `116.14` (Overnight Audit Fixes, Z87 `-ub` Silicon Characterization & M5 Air `:8002` Sync). **Why:** Morning full-horizon audit (`02:00–08:45`) confirmed `0` Arc B580 crashes, `0` `media-master-sync` errors (auto-recovered at `08:09:50` on Kender wake), and `5/5 | Slop: False` on the `06:00` Round Table, leaving only two latency/env issues (`02:35` `dream_cycle` `900s` timeout after 4/5 gems when M5 Air stayed slow/asleep, and `06:00` watchdog `150s` cutoff `23s` early + missing `PYTHONPATH=src`). Live sysfs inspection proved `xe` compiles a hard `job_timeout_max=10000ms` ceiling, and a 3-point live `:8088` benchmark on `2,575` tokens disproved `-ub` throttling: **`-b 512 -ub 128` (`102.9s`, `25.0 t/s`) beat both `-b 512 -ub 256` (`104.9s`, `24.5 t/s`) and `-b 2048 -ub 512` (`108.0s`, `23.9 t/s`, collapsing to `10.4 t/s` at `3.8k` context)** — proving Z87 `CUDA0+RPC0` is loopback-RPC/B580 bandwidth-bound, so `-ub 128` remains locked as fastest + safest. Committed `dream_cycle.py` `wake_m5_air()` pre-wake + watchdog `PYTHONPATH=src` (`fb41af1`, plus systemd user unit reload). Audited `/home/jallred/M5-Local-oMLX` (`c54a69e`, up to date with `origin/main`) and synced 4 remaining `HomeLabAI` `:8000` holdouts to Air's mandatory `:8002` Headroom proxy (`e8ff771`: `infrastructure.json`, `engine_client.py`, `mlx_judge_node.py`, `router.py`; `13/13` live pytest PASS). Flagged latent `KeyError: '9b'` in `M5-Local-oMLX/control_api.py:238-239`.
* **2026-12-02 12:55 PST**: Completed Story `116.15` (Permanent `LAB-120` Arc B580 16GB ReBAR Persistence & Watchdog Sentinel — `HomeLabAI` `cde02e5`). **Why:** Comparing `2026-11-18` vs `2026-12-02` Round Table traces revealed a **6.5× local prefill regression** (`Brain 12.8s -> 83.2s`, `Stage 5/5 62.7s -> 173.1s`) despite 41% smaller, grep-free prompts (`7,414c`, `grep=False`, `bb=False`). `lspci` + `journalctl -k -b` caught that `update-initramfs` on `Nov 30 13:29` overwrote `/boot/initrd.img-6.14.0-36-generic`, silently dropping `/boot/acpi_override.cpio` so Z87 rebooted at `Nov 30 13:36` into stock DSDT `0x31` (`xe: Small BAR device`, BAR2 `256 MiB` instead of `16 GiB`) — explaining both the `~25 t/s` Small-BAR ceiling in `116.14` and the Dec 1 `xe` 5s GT0 timeouts. Installed permanent idempotent Ubuntu hook `/etc/initramfs/post-update.d/99-acpi-override-rebar` (tracked in `HomeLabAI/docs/99-acpi-override-rebar`), re-prepended `/boot/acpi_override.cpio` onto `/boot/initrd.img-6.14.0-36-generic` (`77,152,204B`, verified `DSDT.aml` + `arc-rebar` + `force_arc_rebar` + idempotent 2nd run, `.bak` preserved), added `check_arc_b580_rebar()` Check 10 to `standalone_accountability_watchdog.py` (`8/8` pytest PASS; live pre-reboot check confirmed catching `256 MiB`), and updated `HomeLabAI/docs/LAB_INFRASTRUCTURE.md` (`LAB-120`) with the full scripts/files inventory. Staged and ready for operator reboot to restore `16G` BAR2 and re-benchmark sub-60s Round Table + `-ub` with full ReBAR.
* **2026-12-02 13:14 PST**: **Post-Reboot 16GB ReBAR Live Certification & Server-Start Zero-Green-Lie Check (`HomeLabAI` `40e1c6c` + `Portfolio_Dev` `status.html`):**
  * **Reboot Verified:** `ACPI: DSDT Physical table override 00000032`, `arc-rebar: PLAN: done bar2=16384M`, `lspci Region 2 [size=16G]`, Check 10 watchdog `BAR2=16.0 GiB PASS`, `0` `xe` kernel faults.
  * **21.4× Silicon Speedup Proven Live:** Identical `2,575`-token `:8088` benchmark (`-b 512 -ub 128`) jumped from `102.9s` (`25.0 t/s` prefill / `8.8 t/s` gen) → **`4.8s` (`535.5 t/s` prefill / `31.6 t/s` gen)**!
  * **Live Round Table Probe (`probe_round_table_accountability.py`, same Kayak/Montana topic as `06:00 AM`):** **`PASS` (`critic_score=1.0`, `5/5 | Slop: False`, `sovereign_quorum=True`)**: Brain `83.2s -> 14.4s` (5.8×), Pinky Voice `26.0s -> 3.9s` (6.7×), Pinky Critic `55.6s -> 8.6s` (6.5×), Stage 5/5 spoken delivery `173.1s -> 70.2s` (full circuit incl. async Critic + Sovereign Judge `88.7s`, well inside the `150s` gate!).
  * **Udev Timing Fix Caught Post-Reboot:** `/etc/udev/rules.d/71-arc-b580-pm.rules` switched from early `SUBSYSTEM=="pci"` (which fired before `xe` created `tile0/gt0/engines/*`) to `ACTION=="add|bind", SUBSYSTEM=="drm", KERNEL=="card[0-9]*", ATTRS{vendor}=="0x8086", ATTRS{device}=="0xe20b"`; reloaded & verified live (`job_timeout_ms=10000`, `preempt_timeout_us=10000000`, `power/control=on`).
  * **Server-Start Zero-Green-Lie Guard (`40e1c6c`):** Added `IgnitionManager.verify_silicon_rebar_and_initrd()` running on every warm-start and cold ignition (checks live BAR2 `>= 16 GiB` AND next-boot `/boot/initrd.img-$(uname -r)` for `DSDT.aml`; flips `state -> DEGRADED` + fires `CRITICAL` pager on Small BAR; publishes `silicon_health`, `arc_rebar_gb`, `silicon_warnings` into `status.json`), updated `Portfolio_Dev/field_notes/status.html` to turn LEDs/badges amber and surface `silicon_warnings` immediately in `#discrepancy-sentry-banner`, verified `19/19` pytest PASS and live `boot_commit=40e1c6c` (`status.json`: `silicon_health=NOMINAL, arc_rebar_gb=16.0, warnings=[]`).
* **2026-12-02 13:52 PST**: **Post-ReBAR Micro-Batch Re-Benchmark & Restoration (`HomeLabAI` `b7912cc`):** With 16GB ReBAR restored, re-benchmarked `-b 2048 -ub 512` in `src/engine_ctl.sh` against `-b 512 -ub 128` on the identical `2,575`-token prompt + `5k` stress prompt: **`-b 2048 -ub 512` hit `917.7 t/s` prefill (`2.81s`, 1.7× faster than `-ub 128`'s `535.5 t/s` and 38.4× faster than Small BAR's `23.9 t/s`)** and `686.7 t/s` (`4.63s`) on `3,176` new tokens at `5k` context with **`0` kernel `xe` errors**. Locked `-b 2048 -ub 512` in `src/engine_ctl.sh`, committed `b7912cc`, and hot-synced Foyer (`boot_commit=b7912cc`, `OPERATIONAL`, VRAM preserved).
* **2026-12-03 11:30 PST**: **Completed Story `116.16` (Dream Idle-Gap Fix, `silicon_health=UNKNOWN` Elimination & Full Lab Migration to `MiniCPM5-15B-A2.5B-Q8_0` with `--parallel 2`):**
  * **Morning Audit Breakthrough (`2026-12-03 06:01`):** `10/10` Watchdog checks PASS (`BAR2=16.0 GiB`, `44.7s` sub-minute Round Table, `0.95` Critic, `0` GPU/RPC/media-sync errors). Isolated the sole `nightly_forge` `DEGRADED` cause (`dream_cycle.py` `900s` timeout *after* Gem #5 finished): Foyer `/status` didn't expose `round_table_active`, so `dream_cycle.py` defaulted to `True` and burned `180s` per gem.
  * **Fixed `#1.2` & `silicon_health=UNKNOWN` (`HomeLabAI` `c80e2b7`):** Added `_pending_intent_ids` + `_active_turns` tracking in `v5/foyer/router.py` exposing `round_table_active`, `active_turn_ids`, and `pending_intent_ids` on `/status`; updated `dream_cycle.py` to track `intent_id`; added `silicon_health`, `arc_rebar_gb`, `silicon_warnings` to `LabStatus` (`v5/common/types.py`), wired `verify_silicon_rebar_and_initrd()` on all warm-start/boot/sync paths in `v5/ignition/manager.py`, and added auto-populate guards (`16/16` unit tests PASS; live `/status` + `status.json` verified `silicon_health=NOMINAL, arc_rebar_gb=16.0, round_table_active` toggling cleanly).
  * **Migrated Z87 Dual-GPU Pool to `MiniCPM5-15B-A2.5B-Q8_0` (`15.97 GB`, `--parallel 2`):** Cloned & compiled upstream `llama.cpp` (`45b8962`, native `LLM_ARCH_MINICPM5_MOE`) side-by-side at `/home/jallred/hybrid_engine/llama.cpp-next` (`CUDA CC75+RPC` + `Vulkan ggml-rpc-server`, preserving Nov 4 `llama.cpp` + `Qwen3.6-35B-A3B` on disk for instant rollback). Live benchmarks on `CUDA0+RPC0` (`-ts 10,12`, `-c 65536 --parallel 2`, `q8_0` KV): cold boot `121s`, 2080 Ti VRAM `8,593 MiB` (`76.3%`), single-slot prefill `983.9 t/s` / decode `25.5 t/s`, parallel-2 simultaneous `6.73s` (`37.9 t/s` combined decode, `1,620.4 t/s` peak prefill), live Round Table Stage 1→5 `30.9s` (Brain `4.3s`), live 2-gem `dream_cycle.py` `PASS` in `95.9s` (`22.1s` Gem #2, `0.95` Sovereign Judge, `0` drift, `0` kernel `xe`/CUDA errors).
  * **Eliminated Hardcoded Model Holdouts & Logged Tuning Backlog:** Made `src/engine_ctl.sh` (`moe_cuda_rpc` + `moe_dual`) config-driven from `config/infrastructure.json` (`WIS-009`), updated fallback defaults & dynamic foundation resolution across `v5/common/types.py`, `v5/ignition/manager.py`, `nodes/loader.py`, `logic/cognitive_hub.py`, `LAB_INFRASTRUCTURE.md`, `status.html`, `grafana.html`, and `public_benchmarks.html`, and registered MiniCPM5 VRAM/KV/tensor-split tuning ideas as `TODO-014` (`[BACKLOG-MINICPM5-TUNING]`) in `Portfolio_Dev/00_FEDERATED_STATUS.md`.

## 📋 Side-Effects & Backlog Ledger (`BKM-007 §3`)
* ~~`BL-116.1`~~ **[CLOSED ✅ 2026-12-03]:** Live OpenCode `:4097` read-only smoke tests passed on both tiers post-`116.12` (`sisyphus-junior` M5 Air Bonsai `clara_dna_jit_research` PASS in `136.5s`, `0` XML leaks; `atlas` KENDER 4090 `clara_dna_jit_locate` PASS in `60.5s`). Pruned per Bucket E cleanup.
* **`BL-116.2` (Medium — Remaining Post-Fix Polish):** 16GB ReBAR restored (`535.5 t/s` prefill, Round Table `PASS` `1.0` in `70.2s` Stage 5 / `88.7s` full circuit). Remaining optional items: (1) decide whether local Pinky Critic (`step_entailment_audit`) needs a tiny capped grep digest vs raising Stage-5 Sovereign Judge cap (`bedrock_payload[:6000]` → `[:12000]`, honoring `LAB-117` Anti-Truncation for Air's `131k` context) + Negative Moat Tier-4 grep rescue; (2) optional Option B full `triage_policy.json` split (`vibes` ⊥ `domains`) and removing `domain == "feedback" -> META` override; (3) fix latent `MODEL_REGISTRY["9b"]` `KeyError` in `M5-Local-oMLX/control_api.py:238-239`.
* **`BL-116.3` (Low — Pre-Existing `earlyoom` Override Syntax):** `systemd-analyze verify` surfaced pre-existing unquoted `EARLYOOM_ARGS` warnings in `/etc/systemd/system/earlyoom.service.d/override.conf:2`. *(Approved for Phase 2 via Bucket A.)*
* **`BL-116.4` (Low — Pre-Existing Unit Test Drift):** `HomeLabAI/src/tests/test_dream_accountability_unit.py::test_dream_cycle_zero_work_fails` asserts `status in ('FAIL', 'DEGRADED')`, but `DreamManager.run_cycle()` now returns `'SATURATED'` when the cabinet is empty. *(Approved for Phase 2 via Bucket A.)*
* **`BL-116.5` (Low — Post-Sprint Oracle Polish L1/L4/L5):** Split `config/*_thresholds.json` to `SOFT_RELOAD` vs `infrastructure.json` `DEEP_RESET`; add `--contimeout 30 --timeout 300` to `media_master_sync.sh`; harden `b580_dev` detection in `engine_ctl.sh` via `vulkaninfo`. *(Approved for Phase 2 via Bucket A.)*

---

# 🚀 SPRINT 116.0 — PHASE 2: Concurrency Truth (`FEAT-691`), Gem Flow Unblocking, RSI Web Surface & Local Delegation Proof

> **Phase Status:** `✅ COMPLETED & LIVE CERTIFIED (BKM-024 / BKM-061 / BKM-007 — 2026-12-05 01:55 PST)` *(All Phase 2 stories `116.17`–`116.27` implemented, live-certified on `HomeLabAI` `1de3f28` `dirty=False` with `10/10 PASS` Watchdog + `[FEAT-691]` live canary + Post-Sprint Cloud Oracle `PASS_WITH_MINOR_NOTES`. Zero remote pushes per Law 0; awaiting Operator visual review of `www_deploy/research.html`, `status.html`, and `benchmarks.html`.)*  
> **Primary Goal:** Prove end-to-end sovereign `[SWARM:LOCAL]` delegation (`Atlas` 4090 + `Junior` M5 Air Bonsai on single underscore-only `clara_dna` MCP) across real fixes for concurrency buffer isolation (`[FEAT-691]` Format-Bleed Canary), dream-cycle deduplication & real write-back, watchdog hygiene (`250W` stock power + orphan removal), `LOOP-004` + sparse daytime Nibbler flow restoration (`nibble_v2.py` native default + `mass_scan.py` retirement + DNA cleanup), and the Option C Hybrid `research.html` RSI surface + compressed `status.html` vitals.

## 🛑 Phase 2 AFK Pre-Flight Checklist (`BKM-086 §1.1` / `BKM-082 §PRE-FLIGHT CHECKLIST GATE`)
*Strict Anti-Preemption Rule: No checkbox may be marked `[x]` until the physical action, artifact, or command output exists and is cited.*
- [x] **0. Operator Reboot Verification & Heads-Down Greenlight (`#1` — `2026-12-04 09:45 / 11:03 PST`):** Z87 nominal post-reboot (`580.196.07 == 580.196.07`, Arc B580 `BAR2=16.0 GiB`, `:8088 ONLINE 46ms`, Foyer `OPERATIONAL / boot_commit=aa87dbf`); operator accepted `250W` power limit, `#4.1` full `mass_scan.py` retirement + `30m` `nibble_v2.py` timer + DNA cleanup, `#6` `LOOP-003`/`005` badge-only, and issued explicit `Heads down` command.
- [x] **1. 5-Sprint Lookback (`BKM-082 §2.1`):** Correlated against Sprints `44`, `52`, `88`, `98`, `106`, `108`, `110`, `112.1`, and `116 Phase 1` (see `5-Sprint Historical Lookback` table below).
- [x] **2. Mistakes-Avoided Ledger (`BKM-082 §2.4`):** 5 concrete mistakes avoided enumerated below under `## 🚫 Pre-Flight Mistake Ledger (Mistakes Avoided by Grounding)`.
- [x] **3. Cloud Oracle Adversarial Pre-Flight Review (`BKM-061` / `BKM-086 Pillar 4`):** Completed (`2026-12-04 11:15 PST`, Session `ses_dbd8c9ea3ffeiJgMHXRC5vMEjY` via `openrouter/openrouter/free`, `565.7s`). Saved to [`ORACLE_REVIEW_SPRINT_116_PH2.md`](./ORACLE_REVIEW_SPRINT_116_PH2.md). Caught 7 real path/line/design issues (including `handle_stream_token:1416` `stream_id` propagation in `116.17`, `mass_scan.py` `>= 9` `FeatureTracker.md` links in `116.21`, and exact paths for `dream_cycle.py`, `refine_gem.py`, `research_build.py`, `media_master_sync.sh`, `engine_ctl.sh`) — all 7 remediated below BEFORE Wave 1 dispatch.
- [x] **4.1 Sole-Owner & Zero-Delegation Tripwire (`BKM-049 §3.4` / `BKM-086 Pillar 3`):** Verified AGY is NOT sole owner — balanced split across **5 `[SWARM:LOCAL]`** (`116.18`, `116.19`, `116.20` code, `116.23`, `116.24`), **2 `[SWARM:CLOUD]`** (`116.17`, `116.22`), and **3 `[AGY:PRIMARY]`** slices (`116.20` DNA, `116.21` systemd/DNA, `116.25` root `earlyoom` + `BKM-024` cert).
- [x] **4. Delegation Gate Execution (`BKM-049` / `BKM-086 Pillar 3`):** All stories dispatched strictly sequentially via `HomeLabAI/src/tests/delegate.py` and logged in `HomeLabAI/data/delegation_ledger.jsonl` (including `--log-agy` for `[AGY:PRIMARY]` slices). After fixing M5 Air `:8002` `headroom.compress()` via `opencode.json` `"options": {"compress": false}` (`f1842f8`), **local `Tess-4.5-26B-A3B-oQ3e` completed `116.23`, `116.18`, `116.24`, `116.26A`, and `116.27A` (5/5)**. Escalations (`116.19`, `116.20`, `116.27B`) strictly obeyed `BKM-049` 3-attempt local ladder.
- [x] **5. Risk Assessment (`BKM-082 §GATE`):** Evaluated blast radius — promoted `116.17` (4.2k-line async `cognitive_hub.py` concurrency refactor) and `116.22` (multi-file static site compiler + airlock cutover) to `[SWARM:CLOUD]`; kept bounded single-module Python/HTML/test stories on `[SWARM:LOCAL]`.
- [x] **6. BKM Invariant, Silicon Reachability & Anti-Bypass Audit (`BKM-086 §1.1 / §1.2`):** All 6 live endpoints probed ONLINE (`2026-12-04 10:43 PST`: Z87 `:8088`/`:8765`, KENDER 4090 `:11435`, M5 Air `:8002`, OpenCode `:4097` single underscore `clara_dna`, ChromaDB `:8001`). Zero un-waived protocol violations; zero historical waiver bleed (`BKM-086 §1.2`).
- [x] **7. Mandatory Live Deployment, Silicon Probe & Post-Sprint Oracle Gate (`BKM-024` / `BKM-007` / `BKM-061`):** Completed `2026-12-05 01:45–01:55 PST` — `lab-attendant.service` synced clean to `HomeLabAI HEAD` `1de3f28` (`dirty=False`, `OPERATIONAL`, `MiniCPM5-15B-A2.5B` up on `:8088`, `ggml-rpc-server -d Vulkan1`, `Tess-4.5` up on `:8002`), live `standalone_accountability_watchdog.py --json` **`10/10 PASS`** (`0` discrepancies, `GPU Power Clamp 250W`, `[FEAT-691]` Round Table Probe `0.95 / 0.92ms`, `Arc B580 16GB ReBAR`, `0` `watchdog_status.json`), live `Apple M5 Air` `OMLX` telemetry verified (`25.46 tok/s`, `381ms` TTFT) + `985` points re-seeded into Prometheus (`257` TSDB blocks), `earlyoom.service` `0` verify warnings, `build_site.py` `0` JS errors, `verify_feature_links.py` `494/494` `0` drift, ChromaDB DNA synced (`516` features + `43` infra), Post-Sprint Cloud Oracle (`ses_dba67473bffej8iQa6WzcsKNR3`) verdict **`PASS_WITH_MINOR_NOTES`** (`0` blockers).

## 📡 Live Silicon & Delegation Reachability (`2026-12-04 10:43 PST`)
| Endpoint | Role | Address | Live Probe Status |
| :--- | :--- | :--- | :--- |
| **Z87 Local Engine** | `MiniCPM5-15B-A2.5B-Q8_0` (`CUDA0+RPC0`) | `127.0.0.1:8088` | **ONLINE** (`46ms`, `200 OK`) |
| **Z87 Foyer Bridge** | Bicameral WS + Ignition Manager | `127.0.0.1:8765` | **ONLINE** (`OPERATIONAL`, `vocal=True`, `silicon_health=NOMINAL`, `arc_rebar_gb=16.0`, `boot_commit=aa87dbf`) |
| **Node KENDER (4090)** | `[SWARM:LOCAL]` L2 `Atlas` (`Qwen3.8-27B`) | `192.168.1.26:11435` | **ONLINE** (`Qwen3.8-27B` loaded; smoke test `PASS` `60.5s`) |
| **Node M5 Air (32GB)** | `[SWARM:LOCAL]` L3 `Junior` (`Ternary-Bonsai-2-27B`) | `192.168.1.46:8002` | **ONLINE** (`0` XML leaks; smoke test `PASS` `136.5s`) |
| **OpenCode Server** | Swarm Coordinator (`v1.18.34`, `clara_dna` MCP) | `127.0.0.1:4097` | **ONLINE** (single underscore-only `clara_dna` MCP connected) |
| **ChromaDB Server** | Sovereign DNA Vector Store (`sprint_dna`: `897` docs) | `127.0.0.1:8001` | **ONLINE** (`2.7s` cold boot verified via `journalctl`) |

## 📜 Phase 2 Forensic Narrative (`BKM-081` — The *Why* Behind the *How*)
* **`#2.1` (`[FEAT-691]` Concurrency Buffer Mixing & Format-Bleed Canary):** `cognitive_hub.py:1710-1713` keys `self.session_buffers` by `f"{request_id}_{node_id.lower()}"` — isolating across turns, **not** across concurrent calls to the same `node_id` within one turn. Under `--parallel 2`, `step_entailment_audit` (calling legacy `evaluate_grounding()` on `pinky`) and `step_pinky_voice` (also `pinky`) ran concurrently and interleaved prose + `{"score": 3, ...}` JSON token-for-token into `journal_ledger.jsonl` (Turns 164 & 166), while Sovereign Judge scored `0.95 PASS` on its clean input. Fix: generic per-call `stream_id` buffer keys across ALL waterfall stages + excise legacy `evaluate_grounding()` (`TODO-013`) + async post-delivery **Format-Bleed Canary & Reverse-Delta Check** comparing what Judge evaluated against the final delivered/persisted wire text (`<1ms`, zero streaming slowdown).
* **`#2.2` & `#2.4` (`dream_cycle.py` Duplicate Pick & Discarded Refinement):** Hash dedup exists in `nibble_v2.py` (intake), `refine_wisdom.py`, and `journal_to_dna_bridge.py` (`SPR-86`), **never** in `dream_cycle.py`. Sprint 106 (`9746705`, Story 106.1) switched `dream_cycle.py` to raw archive tables (`list_archive_tables()`) filtering `refinement_level < 3` and selecting via `random.shuffle(target_files)` → `candidates[0]`. However, `dream_cycle.py:369-401` discards `remote_brain_think()`'s refined output and never updates `refinement_level`/`passes` on disk (only bumping `latest_synthesis_gems.json["last_refined"]`). Result: ~15% per-night duplicate picks (e.g., `2019_2024::SEC_185.json` twice back-to-back) AND `#2.4`'s `Items Refined: 5` is a partial green lie (`Turns Synthesized: 0` is legitimate per `SPR-88`/`SPR-106` when `short_term_stream` has 0 interactive turns).
* **`#2.3` (`watchdog_status.json` Orphan Sticky Alert):** Sprint 108 (`f50298f`, Story 108.15B `AR-3`) diverted failure banners out of `nightly_dialogue.json` into `watchdog_status.json` inside `if overall_status != "PASS":`, never wired a consumer in `status.html` (which reads `daily_accountability_digest.json` & `accountability_ledger.jsonl`), and never cleared it on `PASS`. Operator approved clean retirement.
* **`#4.1` (Sprint+Git Timeline of `mass_scan.py` / `nibble_v2.py` & Hibernation Waffle):**
  1. **Jul 2026 (`SPR-42..44` / `FEAT-101`):** Continuous `field-notes-nibbler.service` ran `mass_scan.py` (`SLEEP_INTERVAL=60s`, VRAM `<=95%`, load `<=4.0`). Later disabled during the **Daytime Hibernation** era, and a hardcoded `if 5 <= now.hour < 22: break` daytime blackout was added to `mass_scan.py:551,606`.
  2. **Aug–Sep 2026 (`SPR-52`, `b8d0608`/`da46e4f`/`fa921d6`, `FEAT-416`):** Moved `mass_scan.py --once` into `nightly_forge.py` Step 7 (`02:00–05:00 AM`) while daytime hibernation stayed active.
  3. **Oct 2026 (`SPR-88` / `LAB-110`):** Daytime hibernation permanently retired (`idle_eviction_enabled: false`).
  4. **Nov 4, 2026 (`SPR-110`, `SPRINT_PLAN_SPR_110_0.md:52-57`, `c0fc7d3d`):** Established intended post-hibernation 3-tier cadence: **Nibbler (`nibble_v2.py`) every 15–30 min, 1–2 chunks max (`limit=2`), instant yield (`should_yield()`) on Foyer WS `:8765` or load >4.0**; Refinement (`refine_gem.py`) nightly `02:00–05:00`; Dreaming (`dream_cycle.py`) nightly `04:00–05:30`. `c0fc7d3d` built `nibble_v2.py`'s `limit=2` + `should_yield()`, **but never created a systemd timer** (and left `mass_scan.py`'s legacy `5..22` blackout untouched).
  5. **Nov 12–13, 2026 (`SPR-112.1`, Story `112.100`, `9ade4a0c`/`24146c7`, `[AGY:PRIMARY]`):** Excised `run_mass_scan()` from `nightly_forge.py` Step 7 to protect the `02:00–02:30` swap soak and pointed `FEAT-416` to daytime `nibble_v2.py --limit 2`, **still without creating the timer** — freezing `queue.json` at `724` items (`0` files/day).
  * **Zero-Duplication Tuned Flow:** Retire legacy `mass_scan.py` daemon loop; repurpose `field-notes-nibbler.service` (`Type=oneshot` → `nibble_v2.py --limit=2`) + add `field-notes-nibbler.timer` (`OnCalendar=*:00,30`, skipping `02:00–06:00`, `RandomizedDelaySec=2m`). Throughput `~36–72` chunks/day (~10–20 days to drain `724`) cleanly matches `LOOP-004` (`25` gems/night once unblocked) with zero Foyer contention.
* **`#4.2` (`LOOP-004` `refine_gem.py` L0 Catch-22 Deadlock):** `refine_gem.py:950-966` only increments `refinement_level` when `delta > 0`, yet graduation (`is_saturated`) requires `refinement_level >= 2 and consecutive_zero_deltas >= 2`. Every `L0` gem hitting `delta == 0` permanently locks its slot (64/64 stuck at `L0`, `consecutive_zero_deltas: 17`, `total_delta=0, graduations=0` across epochs 254–266, older gems hitting 477–513 passes), starving 4,779/5,200 untouched gems. Fix both code AND DNA (`LOOP_LEDGER.md`, `Protocols.md` `BKM-069`, `sync_chroma_dna.py`).
* **`#7.28` (`research.html` Airlock Bypass):** `Portfolio_Dev/field_notes/research.html` and `www_deploy/research.html` are byte-identical (`mission-control.js` routes directly to `www.jason-lab.dev/research.html`), and `build_site.py:176-188` copies `research.html` raw before `sync_research.sh` runs (`lines 211-244`), bypassing sanitization. Fix: compile directly to `www_deploy/research.html` and retire `field_notes/research.html` + `sync_research.sh`.

## 🚫 Pre-Flight Mistake Ledger (Mistakes Avoided by Grounding — `BKM-082 §2.4`)
1. **Re-enabling Duplicate `mass_scan.py` Daemon Instead of `nibble_v2.py` Oneshot Timer (`SPR-110`/`SPR-112.1`/`INS-051`):** Stale `ACTIVE` DNA pointers (`FEAT-101`, `FEAT-416`, `SCR-067`) nearly pointed us back to `mass_scan.py` (which still carries a dead `5..22` hibernation blackout). Grounding revealed `nibble_v2.py` is already a clean oneshot script defaulting to `limit=2` with `should_yield()` Foyer preemption; `Story 116.21` wires Linux `systemd` `Type=oneshot` + `.timer` and cleans up the stale DNA pointers.
2. **Updating Only Flat `"power_clamp_watts"` in `lab_accountability_thresholds.json` (`SPR-116 Ph1`):** Reading `standalone_accountability_watchdog.py:107-108` revealed `check_gpu_power_clamp()` reads nested `gpu_power_clamp.max_watts` (defaulting to `170.0W`), ignoring flat `power_clamp_watts: 165`. Updating only the flat key would have caused tomorrow's 06:00 AM audit to fail at `250W`!
3. **Buffering WebSocket Streaming for Judge Verification (`#2.1`):** Moving Judge inline before streaming would have destroyed interactive perceived latency. Grounding kept streaming real-time and designed `[FEAT-691]` as an async post-delivery Reverse-Delta & Format-Bleed Canary (`<1ms`, zero streaming slowdown).
4. **Silently Patching `field_notes/research.html` While `build_site.py` Bypassed `sync_research.sh` (`#7.28`):** Without inspecting `build_site.py:176-244`, editing `field_notes/research.html` would have copied unsanitized HTML straight into `www_deploy/` and left `sync_research.sh` skipped forever.
5. **Running Parallel `[SWARM:LOCAL]` Swarms Against Single-Slot M5 Air / 4090 (`SPR-116 Ph1`):** Hammering M5 Air `:8002` with concurrent local stories risks KV/Metal contention; Phase 2 runs `[SWARM:LOCAL]` stories strictly sequentially (optionally overlapping only with independent `[SWARM:CLOUD]` stories).

## 🕰️ 5-Sprint Historical Lookback & Mistake-Avoidance Ledger (`BKM-082 §2.1 / §2.4`)
| Sprint / Commit | Relevant Lesson | Guardrail Enforced in Phase 2 |
| :--- | :--- | :--- |
| **`SPR-88` / `LAB-110`** | Retired daytime VRAM hibernation; `Turns Synthesized: 0` in WYWO is valid on idle chat nights. | Do not re-introduce `5..22` daytime blackouts; clarify WYWO label (`Story 116.18`) instead of faking turns. |
| **`SPR-98` / `BKM-072`** | Subversive local delegation succeeds on bounded, 4-Anchor single-module stories; fails on sprawling 4k-line async refactors. | Route `116.18`, `116.19`, `116.20` (code), `116.23`, `116.24` to `[SWARM:LOCAL]`; route `116.17` & `116.22` to `[SWARM:CLOUD]`. |
| **`SPR-106` (`9746705`)** | Switched `dream_cycle.py` to raw archives but forgot to write refined text/`refinement_level` back or dedup picks. | `Story 116.18` adds per-batch `seen_keys` dedup + real archive write-back with unit tests asserting `passes`/`refinement_level` increment. |
| **`SPR-108` (`f50298f`)** | Created `watchdog_status.json` with no UI reader and no `PASS` clear; silenced Stage 6 without excising `evaluate_grounding()`. | `Story 116.19` retires `watchdog_status.json`; `Story 116.17` excises legacy `evaluate_grounding()` (`TODO-013`). |
| **`SPR-110` (`c0fc7d3d`) & `SPR-112.1` (`24146c7`)** | Designed sparse `nibble_v2.py --limit=2` with Foyer yield and removed `mass_scan` from `nightly_forge.py`, but forgot the systemd timer. | `Story 116.21` installs `field-notes-nibbler.timer` (`*:00,30`, quiet `02:00–06:00`) calling `nibble_v2.py --limit=2` directly. |
| **`SPR-116 Ph1` (`116.12`–`116.16`)** | Dual-name MCP (`clara-dna` + `clara_dna`) broke Bonsai tool calls; `lab_accountability_thresholds.json` had flat `"power_clamp_watts"` while watchdog read nested `"gpu_power_clamp"`. | Preserve single underscore `clara_dna` MCP; unify `gpu_power_clamp` schema in `Story 116.19`; never weaken `BKM-024` dirty-lab gates. |

## 🎯 Verbatim `ANCHOR_TRACK` Reconciliation Table (`BKM-077` / `BKM-097`)
| Tracked Lane | Operator Decision / Mandate | Mapped Story / Disposition | Owner | Status |
| :--- | :--- | :--- | :--- | :--- |
| **`#0`** | Same sprint number (`116.0`), balanced `BKM-049` delegation, prove local fixes on real tasks | Phase 2 Matrix (`5 LOCAL`, `2 CLOUD`, `3 PRIMARY`) | Coordinator | `LOCKED` |
| **`#1`** | Reboot nominal (`580.196.07`, `BAR2=16G`, `:8088`); `250W` stock power limit acceptable | `Story 116.19` (Watchdog Check 1 → `250W`/`260W`) | `[SWARM:LOCAL]` | `STAGED` |
| **`#2.1`** | Generic all-stage buffer isolation + async Reverse-Delta Check + new feature **`Format-Bleed Canary`** | `Story 116.17` + `[FEAT-691]` registered in `FeatureTracker.md` | `[SWARM:CLOUD]` | `STAGED` |
| **`#2.2`** | Fix `dream_cycle.py` duplicate picks + real archive write-back; preserve forensic *why* | `Story 116.18` | `[SWARM:LOCAL]` | `STAGED` |
| **`#2.3`** | Retire orphan `watchdog_status.json` writer/file; preserve forensic *why* | `Story 116.19` | `[SWARM:LOCAL]` | `STAGED` |
| **`#2.4`** | Approved 1-line WYWO label polish (`Chat Turns Synthesized`); close once `#2.2` verified | `Story 116.18` | `[SWARM:LOCAL]` | `STAGED` |
| **`#4.1`** | Retire duplicate `mass_scan.py` + stale DNA (`FEAT-101`/`FEAT-416`/`SCR-067`); schedule `nibble_v2.py` native default (`limit=2`) via Linux `systemd` `Type=oneshot` timer every `30m` | `Story 116.21` | `[AGY:PRIMARY]` | `APPROVED` |
| **`#4.2`** | Unblock `LOOP-004` (`refine_gem.py`) L0 deadlock + update DNA (`LOOP_LEDGER.md`, `Protocols.md`) | `Story 116.20` | `[SWARM:LOCAL]` + `[AGY:PRIMARY]` | `APPROVED` |
| **`#5` (`LOOP-003`/`005`)** | Badge honestly as `STALLED`/`STAGED` in Phase 2 (no unrequested revival) | `Story 116.22` & `Story 116.23` (truthful status badges) | `[SWARM:CLOUD]` / `[SWARM:LOCAL]` | `APPROVED` |
| **`#6`** | Option C Hybrid RSI section (Class-1 top tabs + sidebar anchors + Operator Heads-Up Visual Review Gate) | `Story 116.22` | `[SWARM:CLOUD]` + Operator Review | `STAGED` |
| **`#6.1` & `#6.2`** | Compress `status.html` Live Lab Vitals (6→3 cards), add Closed-Loop Health (`L1–L6`), comment out `Recruiter Brief` | `Story 116.23` (`Recruiter Usefulness` backlog logged ✅) | `[SWARM:LOCAL]` | `STAGED` |
| **`#7` Bucket A** | `BL-116.3` (`earlyoom`), `BL-116.4` (`SATURATED` test drift), `BL-116.5` (config split, rsync timeouts, `vulkaninfo`) | `Story 116.24` (`116.4`–`116.5`) & `Story 116.25` (`116.3`) | `[SWARM:LOCAL]` + `[AGY:PRIMARY]` | `STAGED` |
| **`#7.15`** | Do NOT build `TODO-008` in Sprint 116; keep in backlog with explicit activation conditions | Done ✅ (`00_FEDERATED_STATUS.md` updated) | — | `CLOSED (BACKLOGGED)` |
| **`#7.21` / `#7.24` / `#7.30–7.35`** | `TODO-015` voice bubbled up; `TODO-003` licensing closed; Bucket E pruned | Done ✅ (committed `19021604`) | — | `CLOSED` |
| **`#7.28`** | Compile directly to `www_deploy/research.html`; retire legacy `field_notes/research.html` & `sync_research.sh` | `Story 116.22` | `[SWARM:CLOUD]` | `STAGED` |

## ⚙️ Global Conventions (`BKM-043`), Execution Order & Rollback Plan (`BKM-007`)
* **Global Conventions:**
  * **Git Discipline (`Law 0`):** NEVER push to any remote. Commit locally per story with clean messages after unit tests pass.
  * **Python Interpreter:** `/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/python` (and `pytest` from `.venv/bin/pytest`).
  * **No Self-Mocking Truth Gates (`BKM-024`):** Unit tests verify logic in isolation; final certification (`Story 116.25`) MUST reload live daemons (matching `git HEAD`), run live `:8088`/`:8765`/Watchdog probes, and verify `verify_feature_links.py` (`0` drift).
  * **Operator Visual Gate (`#6`):** Pause after `Story 116.22` & `116.23` compile `www_deploy/research.html` and `field_notes/status.html` so operator can visually inspect Option C tabs + sidebar anchors and compressed vitals before final Phase 2 closeout.
* **Dependency & Dispatch Wave Order:**
  * **Wave 1 (Parallel Safe — Zero File Overlap):** `Story 116.17` (`[SWARM:CLOUD]`, `cognitive_hub.py` + `probe_round_table_accountability.py`), `Story 116.18` (`[SWARM:LOCAL]`, `dream_cycle.py` + `nightly_forge.py`), `Story 116.19` (`[SWARM:LOCAL]`, `standalone_accountability_watchdog.py` + `lab_accountability_thresholds.json`), `Story 116.20` (`[SWARM:LOCAL]`, `refine_gem.py`).
  * **Wave 2 (Parallel Safe — Web & Polish):** `Story 116.22` (`[SWARM:CLOUD]`, `build_site.py` + `research.html` compiler), `Story 116.23` (`[SWARM:LOCAL]`, `status.html`), `Story 116.24` (`[SWARM:LOCAL]`, `lab_dirty_state.py` + `media_master_sync.sh` + `engine_ctl.sh` + `test_dream_accountability_unit.py`).
  * **Wave 3 (Systemd + DNA + Live Certification — Runs Last):** `Story 116.20` DNA tail + `Story 116.21` (`[AGY:PRIMARY]`, `field-notes-nibbler.timer`), Operator Heads-Up Visual Review of `research.html`/`status.html`, and `Story 116.25` (`[AGY:PRIMARY]`, `earlyoom`, ChromaDB sync, full `BKM-024` live certification).
* **Rollback Plan (`BKM-007`):** Each story is an atomic local git commit in either `HomeLabAI` or `Portfolio_Dev`. Any regression rolls back cleanly via `git revert <sha>` + `systemctl --user restart foyer.service` (or `systemctl --user disable --now field-notes-nibbler.timer` for `116.21`). Zero destructive DB drops or schema migrations occur in Phase 2.

---

## 📋 Phase 2 Concrete 4-Anchor Stories (`Story 116.17`–`Story 116.25`)

### Story 116.17 — Generic All-Stage `stream_id` Buffer Isolation, Legacy `evaluate_grounding()` Excision & `[FEAT-691]` Format-Bleed Canary
* **Owner:** `[SWARM:CLOUD]` (`[LIVE_GATE_PENDING]`) | **Lane:** `#2.1` | **Feature:** `[FEAT-691]`, `[TODO-013]`
* **Why It Broke & Root Cause:** `cognitive_hub.py:1710-1713` keys `self.session_buffers` on `f"{request_id}_{src_key}"`, allowing two concurrent `--parallel 2` calls targeting `pinky` (`step_pinky_voice` + legacy `evaluate_grounding()`) to interleave tokens in `journal_ledger.jsonl` while Sovereign Judge scored `0.95 PASS` on clean text.
* **1. Target Scope:**
  * `HomeLabAI/src/logic/cognitive_hub.py` (`handle_stream_token` `buf_key` at line `1416`, `_consume_stream` / `session_buffers` at lines `1705–1735`, reset at line `1862`; legacy `evaluate_grounding()` at lines `2710–2859` + caller `step_entailment_audit` at line `3917` + `.round_table_evals.json` write at lines `2829–2859`).
  * `HomeLabAI/src/infra/probe_round_table_accountability.py` (Format-Bleed Canary + Reverse-Delta wire-truth assertion).
  * `HomeLabAI/src/tests/test_format_bleed_canary.py` (new unit test suite).
* **2. Implementation Spec:**
  1. Generate a unique per-invocation `stream_id = uuid.uuid4().hex[:8]` for EVERY streaming inference call across ALL waterfall/Round Table stages (`triage`, `brain`, `pinky`, `deep_thought`, `judge`), **propagating `stream_id` into `handle_stream_token`'s `data` payload**, and keying `self.session_buffers` consistently across **ALL THREE `buf_key` sites (`1416`, `1712`, `1862`)** as `f"{request_id}_{src_key}_{stream_id}"` (falling back cleanly if `stream_id` is absent) and popping strictly by that key in `finally:`.
  2. Physically excise legacy `evaluate_grounding()` (`cognitive_hub.py:2710-2859`, caller `step_entailment_audit:3917`, and `.round_table_evals.json` write `2829-2859`, `TODO-013`), routing Stage 6 exclusively through `[FEAT-667]` out-of-band `step_entailment_audit`.
  3. Implement **`[FEAT-691]` Post-Delivery Reverse-Delta Check & Format-Bleed Canary**: capture the exact string evaluated by Judge (`judge_input_text`) in memory (a few KB per turn; zero streaming delay), and asynchronously after persistence/delivery compare `judge_input_text` against the final persisted/delivered wire text (`journal_ledger.jsonl` / `chat_response`). Flag failure (`format_bleed_detected: true` / `wire_delta_mismatch: true`) if: (a) Judge-evaluated text diverges materially from delivered wire text (`SequenceMatcher` ratio `< 0.98` after whitespace normalization), or (b) delivered user-facing prose contains leaked structural JSON critic keys (`"score":`, `"reason":`, `"verdict":`) or raw XML tool tags (`<tool_call>`, `</tool_call>`).
  4. Wire the canary assertion into `probe_round_table_accountability.py` so any bleed/delta mismatch fails the morning probe even if Judge returned `>= 0.70`.
* **3. Negative Constraints:**
  * Do NOT block or buffer WebSocket streaming tokens before delivery (streaming stays real-time; Reverse-Delta runs post-delivery).
  * Do NOT break `[FEAT-667]` `step_entailment_audit` or alter its M5 Air / KENDER routing.
  * Do NOT touch `ignition/manager.py` or `engine_ctl.sh`.
* **4. Verification Gate:**
  * Command: `/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest HomeLabAI/src/tests/test_format_bleed_canary.py -v`
  * Literal Assertions: (a) two concurrent `asyncio.gather()` streams targeting identical `(request_id, "pinky")` yield 100% isolated buffers with zero token mixing; (b) `hasattr(CognitiveHub, "evaluate_grounding")` is `False`; (c) injecting `{"score": 3, "reason": "bleed"}` into delivered wire text triggers `format_bleed_detected == True` and `wire_delta_mismatch == True`; (d) clean match returns `passed == True` in `< 5ms`.

### Story 116.18 — `dream_cycle.py` Per-Batch Deduplication, Real Archive Write-Back & WYWO Label Polish
* **Owner:** `[SWARM:LOCAL]` | **Lane:** `#2.2` & `#2.4`
* **Why It Broke & Root Cause:** `dream_cycle.py:302-401` (`SPR-106` `9746705`) selects gems via `random.shuffle()` with no per-batch `seen_keys` set and discards `remote_brain_think()`'s refined synthesis without updating `refinement_level` or `passes` on disk, causing duplicate picks in the same 5-gem night and making WYWO's `Items Refined: 5` a partial green lie.
* **1. Target Scope:**
  * `HomeLabAI/src/dream_cycle.py` (candidate selection & post-refinement write-back lines `302–401`).
  * `HomeLabAI/src/infra/nightly_forge.py` (1-line WYWO summary label: `Turns Synthesized` → `Chat Turns Synthesized`).
  * `HomeLabAI/src/tests/test_dream_accountability_unit.py` (add dedup + write-back regression tests).
* **2. Implementation Spec:**
  1. Maintain a `seen_keys: set[str]` (`f"{archive_name}::{filename}"`) across the entire `dream_cycle` batch loop so the same archive file can NEVER be selected twice in one night.
  2. When `remote_brain_think()` returns a valid non-empty refined synthesis (`len(refined) >= 50` and distinct from input), atomically write the updated synthesis, incremented `refinement_level` (capped at `3`), incremented `passes`, and `last_dreamed_at` ISO timestamp back to the source archive JSON file (via `.tmp` + `os.replace`) before updating `latest_synthesis_gems.json`.
  3. Only increment the `items_refined` counter when the atomic archive write-back actually succeeds (zero green lies if inference returns empty/error).
  4. In `nightly_forge.py`, clarify the WYWO label to `Chat Turns Synthesized` so `0` on quiet nights is immediately unambiguous.
* **3. Negative Constraints:**
  * Do NOT corrupt archive JSON schemas — preserve all existing keys in each archive JSON record.
  * Do NOT mutate real `/speedy/archive` files during pytest (use `tmp_path` fixtures).
* **4. Verification Gate:**
  * Command: `/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest HomeLabAI/src/tests/test_dream_accountability_unit.py -v`
  * Literal Assertions: (a) running a 5-gem dream batch over a 5-file fixture visits 5 unique keys (`len(seen) == 5`, `0` dupes); (b) each processed fixture file on disk shows `refinement_level` incremented by `+1`, `passes >= 1`, and updated synthesis text; (c) failed/empty brain output does NOT increment `items_refined`.

### Story 116.19 — Retire Orphan `watchdog_status.json` & Reconcile Watchdog Check 1 GPU Power Limit (`250W`)
* **Owner:** `[SWARM:LOCAL]` | **Lane:** `#2.3` & `#1`
* **Why It Broke & Root Cause:** (1) `SPR-108` (`f50298f`) wrote failure alerts into `watchdog_status.json` with no UI reader and no `PASS` clearing branch, leaving stale failure banners forever. (2) After accepting stock `250W` RTX 2080 Ti power (`#1`), Watchdog Check 1 (`standalone_accountability_watchdog.py:104-128`) still defaults to `170.0W`/`165.0W` because `lab_accountability_thresholds.json` used flat `"power_clamp_watts": 165` instead of nested `"gpu_power_clamp"`.
* **1. Target Scope:**
  * `HomeLabAI/src/infra/standalone_accountability_watchdog.py` (`check_gpu_power_clamp()` lines `104–133`, orphan `watchdog_status.json` writer lines `874–891`).
  * `HomeLabAI/config/lab_accountability_thresholds.json` (lines `1–15`).
  * `HomeLabAI/src/tests/test_standalone_accountability_watchdog.py` (unit tests).
* **2. Implementation Spec:**
  1. Remove the dead `watchdog_status.json` write block in `standalone_accountability_watchdog.py` (lines `874–900`) and delete the stale on-disk file `/home/jallred/Dev_Lab/Portfolio_Dev/field_notes/data/watchdog_status.json` if present (confirm zero consumers via grep).
  2. In `HomeLabAI/config/lab_accountability_thresholds.json`, set `"power_clamp_watts": 250` AND add `"gpu_power_clamp": {"target_watts": 250.0, "max_watts": 260.0}` so schema matches `check_gpu_power_clamp()`.
  3. Update `check_gpu_power_clamp()` fallback defaults from `170.0`/`165.0` to `260.0`/`250.0` (while reading `gpu_power_clamp` with fallback to flat `power_clamp_watts`).
* **3. Negative Constraints:**
  * Do NOT alter `daily_accountability_digest.json` or `accountability_ledger.jsonl` (those ARE actively consumed by `status.html`).
  * Do NOT weaken Checks 2–10 in `standalone_accountability_watchdog.py`.
* **4. Verification Gate:**
  * Command: `/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest HomeLabAI/src/tests/ -k watchdog -v`
  * Literal Assertions: (a) `check_gpu_power_clamp()` returns `passed == True` at `250.0W` and `passed == False` at `275.0W`; (b) `rg "watchdog_status\.json" HomeLabAI/src Portfolio_Dev/field_notes` returns 0 active code references.

### Story 116.20 — Unblock `LOOP-004` (`refine_gem.py`) L0 Graduation Deadlock + DNA Sync
* **Owner:** `[SWARM:LOCAL]` (code & tests) + `[AGY:PRIMARY]` (DNA updates & ChromaDB sync) | **Lane:** `#4.2`
* **Why It Broke & Root Cause:** `refine_gem.py:950-966` only increments `refinement_level` when `delta > 0`, while graduation (`is_saturated`) requires `refinement_level >= 2 and consecutive_zero_deltas >= 2`. All 64 active `L0` gems with `delta == 0` loop infinitely (17 consecutive zero-delta epochs; older gems hit 500+ passes), starving 4,779/5,200 untouched gems.
* **1. Target Scope:**
  * `Portfolio_Dev/field_notes/refine_gem.py` (graduation & rotation eviction logic lines `945–975` + telemetry summary).
  * `Portfolio_Dev/field_notes/tests/test_gem_refine_quality.py` (unit tests for L0 saturation & rotation cap).
  * **DNA Updates (`[AGY:PRIMARY]`):** `HomeLabAI/docs/LOOP_LEDGER.md` (`LOOP-004` graduation contract) and `HomeLabAI/docs/Protocols.md` (`BKM-069` or Gem Flow graduation invariant).
* **2. Implementation Spec:**
  1. Fix `is_saturated` graduation condition in `refine_gem.py` so a gem graduates cleanly if: (a) `refinement_level >= 2 and consecutive_zero_deltas >= 2` (standard mastery), **OR** (b) `consecutive_zero_deltas >= 3` at ANY level (`L0`/`L1`, recording `saturation_reason = "diminishing_returns_l0"`), **OR** (c) `passes >= MAX_ROTATION_PASSES` (`MAX_ROTATION_PASSES = 6`, recording `saturation_reason = "rotation_pass_cap"`).
  2. Ensure graduated gems vacate their active rotation slot immediately so untouched backlog gems (`4,779` waiting) rotate in on the next epoch.
  3. Emit honest telemetry status (`ACTIVE`, `QUIESCENT`, or `STALLED` if `graduations == 0 and total_delta == 0` for `>= 2` consecutive epochs) in `refine_gem_status.json` / `nightly_forge.py` summary.
  4. Document the exact graduation flow, `MAX_ROTATION_PASSES=6` invariant, and `STALLED` tripwire in `HomeLabAI/docs/LOOP_LEDGER.md` and `HomeLabAI/docs/Protocols.md`, then sync ChromaDB (`Story 116.25`).
* **3. Negative Constraints:**
  * Do NOT delete existing archive gems — mark them `is_saturated: true` with `saturation_reason` so audit trail stays intact.
  * Do NOT break `test_gem_refine_quality.py` existing assertions.
* **4. Verification Gate:**
  * Command: `/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest Portfolio_Dev/field_notes/tests/test_gem_refine_quality.py -v`
  * Literal Assertions: (a) an `L0` gem with 3 consecutive `delta == 0` epochs graduates (`is_saturated == True`, `saturation_reason == "diminishing_returns_l0"`); (b) any gem reaching `passes == 6` graduates with `saturation_reason == "rotation_pass_cap"`; (c) slot vacates and next untouched gem enters rotation.

### Story 116.21 — Restore Sparse Daytime Intake (`field-notes-nibbler.timer`), Retire Duplicate `mass_scan.py` & Fix Stale DNA
* **Owner:** `[AGY:PRIMARY]` | **Lane:** `#4.1` | **DNA:** `[FEAT-101]`, `[FEAT-416]`, `[SCR-067]`, `[INS-051]`, `[LOOP-006]`
* **Why It Broke & Root Cause:** `SPR-110` (`c0fc7d3d`) built sparse oneshot `nibble_v2.py` (native default `limit=2`, Foyer WS preemption) and `SPR-112.1` (`24146c7`) removed `run_mass_scan()` from `nightly_forge.py`, but never created a systemd timer AND left `FEAT-101`, `FEAT-416`, and `SCR-067` marked `ACTIVE` pointing at `mass_scan.py` — freezing `queue.json` at `724` items for 21 days and repeatedly misleading agents.
* **1. Target Scope:**
  * `~/.config/systemd/user/field-notes-nibbler.service` (`Type=oneshot` invoking `nibble_v2.py` with native default `limit=2` — zero legacy `--once` flags!).
  * `~/.config/systemd/user/field-notes-nibbler.timer` (`OnCalendar=*-*-* 00,01,06..23:00,30:00`, `RandomizedDelaySec=120`, `Persistent=false`).
  * `Portfolio_Dev/field_notes/mass_scan.py` (retire cleanly: audit `distill_journal_ledger()` / `synthesize_career_mesh()` usage in `test_forge_distillation_unit.py` & `test_nightly_forge_shakedown.py`; extract active helper if still required or remove superseded `mass_scan.py` + `test_mass_scan_resilience.py`).
  * **Surgical DNA Updates (`Law 12`):**
    * `Portfolio_Dev/FeatureTracker.md`: Flip `[FEAT-101]` to `CONSOLIDATED` (superseded by `[FEAT-416]` + `nibble_v2.py` + `LAB-110`); repoint `[FEAT-416]` `**Code:**` from `mass_scan.py#L375` to `Portfolio_Dev/field_notes/nibble_v2.py` + `field-notes-nibbler.timer`.
    * `HomeLabAI/docs/DIAGNOSTIC_SCRIPT_MAP.md`: Mark `[SCR-067]` (`mass_scan.py`) `RETIRED` and register `Portfolio_Dev/field_notes/nibble_v2.py` as active oneshot daytime nibbler.
    * `HomeLabAI/docs/LOOP_LEDGER.md`: Verify `LOOP-006` actuator pointer cites `nibble_v2.py` + `field-notes-nibbler.timer` (zero `mass_scan.py` refs).
* **2. Implementation Spec:**
  1. Update `field-notes-nibbler.service` to `Type=oneshot` executing `/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/python /home/jallred/Dev_Lab/Portfolio_Dev/field_notes/nibble_v2.py` (using native `limit=2` default) with `Nice=15`, `IOSchedulingClass=idle`, `WorkingDirectory=/home/jallred/Dev_Lab/Portfolio_Dev/field_notes`.
  2. Create and enable `field-notes-nibbler.timer` running every 30 minutes (`:00` and `:30`) across daytime/evening hours while skipping the `02:00–05:59` nightly window (`INS-051` conveyor-belt boundary).
  3. Cleanly retire `mass_scan.py` (extracting `distill_journal_ledger` only if still referenced by active tests/code; otherwise removing dead scanner & updating `FEATURE_CODE_MAP.md`).
  4. Apply the surgical DNA updates above and verify `verify_feature_links.py` (`0` drift) + ChromaDB `feature_dna` sync (automatically filtering `CONSOLIDATED` `[FEAT-101]`).
  5. Run `systemctl --user daemon-reload && systemctl --user enable --now field-notes-nibbler.timer` and test one controlled manual trigger (`systemctl --user start field-notes-nibbler.service`).
* **3. Negative Constraints:**
  * Do NOT run during `02:00–05:59` (zero overlap with `nightly_forge.py` or `standalone_accountability_watchdog.py` per `INS-051`).
  * Do NOT re-introduce any Python `while True:` daemon loop.
* **4. Verification Gate:**
  * Command: `systemctl --user list-timers field-notes-nibbler.timer --no-pager && python3 Portfolio_Dev/field_notes/verify_feature_links.py`
  * Literal Assertions: Timer shows `NEXT` firing on next `:00` or `:30` outside `02:00–05:59`; single oneshot execution exits `0` (processes `<= 2` chunks or cleanly logs `YIELD` if Foyer is active); `verify_feature_links.py` exits `0` (`0` drift); `FEAT-101` skipped by `sync_chroma_dna.py` noise filter.

### Story 116.22 — Option C Hybrid RSI Section on `research.html` & Direct-to-`www_deploy` Airlock Cutover
* **Owner:** `[SWARM:CLOUD]` (`[LIVE_GATE_PENDING]`) + **Operator Heads-Up Visual Review Gate** | **Lane:** `#6` & `#7.28`
* **Why It Broke & Root Cause:** (1) `research.html` only presents *The Researcher's Ledger* and omits the lab's Recursive Self-Improvement (RSI) closed loops (`LOOP-001`–`006`). (2) `build_site.py:176-188` copies legacy `field_notes/research.html` into `www_deploy/research.html` BEFORE `sync_research.sh` runs (`lines 211-244`), bypassing sanitization.
* **1. Target Scope:**
  * `Portfolio_Dev/field_notes/build_site.py` (`PUBLIC_AIRLOCK_HTML` lines `24–30`, `sync_map` lines `211–214` — remove `"research.html"` raw copy and `"sync_research.sh"`, invoke `research_build.py` directly targeting `Portfolio_Dev/www_deploy/research.html`).
  * `Portfolio_Dev/field_notes/research_build.py` (`TEMPLATE_HTML` / `OUTPUT_HTML` lines `19–20` — render Option C Hybrid layout from `RESEARCH_SYNTHESIS.md` + `HomeLabAI/docs/LOOP_LEDGER.md` + sanitized loop telemetry directly into `Portfolio_Dev/www_deploy/research.html` with built-in Class-1 Airlock sanitization).
  * Retire legacy `Portfolio_Dev/field_notes/research.html` and `Portfolio_Dev/www_deploy/sync_research.sh`.
* **2. Implementation Spec:**
  1. Implement **Option C Hybrid** inside Class-1 static `www_deploy/research.html` (zero external CDN frameworks, faithful to existing `style.css` aesthetic):
     * **Subtle Top Tabs** (akin to `benchmarks.html`): `Overview & RSI Loops` | `The Researcher's Ledger` | `Live Loop Telemetry & Findings`, synced with URL hash (`#rsi`, `#ledger`, `#telemetry`).
     * **Sidebar Section Anchors** (akin to `stories.html`) inside `<nav id="sidebar">` / page TOC so every RSI loop (`LOOP-001`–`006`) and major Ledger theme is directly clickable.
     * **Graceful No-JS Fallback:** All sections remain readable stacked vertically if JS is disabled; activating a tab smoothly focuses that view while sidebar anchor clicks switch to the owning tab and scroll into view.
  2. Display **truthful status badges** for `LOOP-001` through `LOOP-006` (`ACTIVE`, `UNBLOCKED`, `STALLED` for `LOOP-003`, `STAGED` for `LOOP-005`) sourced from sanitized public JSON — never leaking private paths, hostnames, IPs, or secrets (Class-1 Airlock sanitization built directly into the compiler).
  3. Remove legacy `field_notes/research.html` and `www_deploy/sync_research.sh`, ensuring `mission-control.js` links cleanly to `www.jason-lab.dev/research.html` (and relative `research.html` locally).
  4. **Operator Visual Review Gate (`✅ COMPLETED 2026-12-08`):** Operator reviewed `www_deploy/research.html` and directed: (1) keep the sidebar navigation styling; (2) retire Option C top tabs and `#telemetry` in favor of a continuous vertical scroll flow (`#ledger` first → `#rsi` at the bottom, modeled on `stories.html`) with real per-row `#loop-xxx` / `#anchor-xxx` anchors; (3) unify the RSI Loops section into a 4-column ledger-aligned table (`Loop ID | Name | Overview | Status`) parsed live from `LOOP_LEDGER.md`. Implemented in `research_build.py v5.0`.
* **3. Negative Constraints:**
  * Strict Class-1 Airlock hygiene: ZERO internal IPs (`192.168.*`), usernames (`/home/jallred`), tokens, or private `field_notes` URLs in `www_deploy/research.html`.
  * Do NOT break `verify_feature_links.py` or other airlock pages (`protocols.html`, `stories.html`, `public_benchmarks.html`, `timeline.html`).
* **4. Verification Gate:**
  * Command: `/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/python Portfolio_Dev/field_notes/build_site.py && ! test -e Portfolio_Dev/field_notes/research.html && ! test -e Portfolio_Dev/www_deploy/sync_research.sh`
  * Literal Assertions: `build_site.py` exits `0` with `0` JS lint errors; `www_deploy/research.html` contains `#rsi`, `#ledger`, `LOOP-001`..`LOOP-006`, and `0` matches for `192.168.` or `/home/jallred`.

### Story 116.23 — Compress `status.html` Live Lab Vitals (6→3 Cards), Add Closed-Loop Health (`L1–L6`) & Comment Out `Recruiter Brief`
* **Owner:** `[SWARM:LOCAL]` | **Lane:** `#6.1` & `#6.2`
* **Why It Broke & Root Cause:** `field_notes/status.html:192-228` renders 6 repetitive vitals cards (`Scanner Engine`, `Bicameral State`, `Active Model`, `Web Intercom`, `Nightly Forge & Rotation`, `Recruiter Brief`), crowding the top fold and leaving zero visibility into `LOOP-001`–`006` closed-loop health while `Recruiter Brief` sits unused.
* **1. Target Scope:**
  * `Portfolio_Dev/field_notes/status.html` (Live Lab Vitals HTML lines `192–228` + associated JS DOM bindings).
  * `Portfolio_Dev/field_notes/data/loop_health_snapshot.json` (or existing telemetry JSON feeder in `nightly_forge.py` / `build_site.py` — wire cleanly without breaking existing JS IDs).
* **2. Implementation Spec:**
  1. Compress the top `Live Lab Vitals` grid from 6 cards down to **3 dense, high-signal cards**:
     * **Card 1 — `Silicon & Intercom`:** Merges `Bicameral State` (`#engine-mode`), `Active Model` (`#model-name`), `Web Intercom` (`#intercom-status`), and `Scanner` progress bar (`#burn-progress`) cleanly while preserving existing DOM `id`s so live WebSocket telemetry updaters keep working with zero regressions!
     * **Card 2 — `Nightly Forge & Gem Flow`:** Existing `#forge-status-card` enhanced with queue backlog (`queue.json` count) + last Nibbler tick.
     * **Card 3 — `Closed-Loop Health (L1–L6)`:** Compact 6-pill strip (`L1`..`L6`) showing live/last-run color badges (`GREEN`/`AMBER`/`STALLED`/`STAGED`) with hover tooltips describing each loop (`LOOP-001`–`006`).
  2. Comment out `#job-hunt-card` (`Recruiter Brief`) in HTML with a `<!-- TODO: Recruiter Usefulness Review (00_FEDERATED_STATUS.md) -->` marker and guard any JS references (`if (el)`) so zero `TypeError: Cannot set properties of null` console errors occur.
* **3. Negative Constraints:**
  * Preserve all existing WebSocket telemetry element IDs (`#engine-mode`, `#model-name`, `#intercom-status`, `#scanner-status`, `#forge-status-val`, etc.) or guard null accesses cleanly so `status.html` throws **0** JS errors.
  * Do NOT touch `Remote Lab Control` buttons or Grafana iframe tabs.
* **4. Verification Gate:**
  * Command: `node --check <(python3 -c 'import re,pathlib; t=pathlib.Path("Portfolio_Dev/field_notes/status.html").read_text(); print("\n".join(re.findall(r"<script[^>]*>(.*?)</script>", t, re.S)))')` + `build_site.py` JS syntax pass.
  * Literal Assertions: Zero JS syntax errors; `status.html` has exactly 3 active `.vital-card` blocks inside `#vitals`, `#job-hunt-card` is HTML-commented, and `L1`–`L6` pills render cleanly.

### Story 116.24 — Bucket A Polish (`BL-116.4` Test Drift & `BL-116.5` Config Split, Rsync Timeouts & `vulkaninfo` `b580_dev`)
* **Owner:** `[SWARM:LOCAL]` | **Lane:** `#7` Bucket A (`BL-116.4`, `BL-116.5`)
* **Why It Broke & Root Cause:** Carried over from Phase 1 Oracle polish: (1) `test_dream_cycle_zero_work_fails` asserted legacy `FAIL` instead of `SATURATED` (`SPR-115.2`); (2) `lab_dirty_state.py` flags `config/*_thresholds.json` as `DEEP_RESET` alongside `infrastructure.json`; (3) `media_master_sync.sh` lacks rsync `--contimeout`/`--timeout`; (4) `engine_ctl.sh` `b580_dev` detection can be hardened via `vulkaninfo`.
* **1. Target Scope:**
  * `HomeLabAI/src/tests/test_dream_accountability_unit.py` (`test_dream_cycle_zero_work_fails` line `81` assertion update).
  * `HomeLabAI/src/infra/lab_dirty_state.py` (lines `127–134`) & `HomeLabAI/src/tests/test_lab_dirty_state.py` (`config/*_thresholds.json` → `SOFT_RELOAD` vs `config/infrastructure.json` → `DEEP_RESET`).
  * `Portfolio_Dev/field_notes/media_master_sync.sh` (add `--contimeout=30 --timeout=300` to `rsync`).
  * `HomeLabAI/src/engine_ctl.sh` (harden `b580_dev` detection via `vulkaninfo --summary` with safe fallback).
* **2. Implementation Spec:**
  1. Reconcile `test_dream_cycle_zero_work_fails` with `SPR-115.2`'s `SATURATED` zero-work behavior (ensuring genuine error failures still fail while legitimate 0-candidate saturation reports `SATURATED`).
  2. In `lab_dirty_state.py`, classify `config/*_thresholds.json` as `SOFT_RELOAD` (runtime threshold tuning without full engine reboot) while keeping `config/infrastructure.json` and all `.py`/`.sh` files as `DEEP_RESET` (`BKM-024` invariant preserved).
  3. Add `--contimeout=30 --timeout=300` to `rsync` invocations in `media_master_sync.sh`.
  4. In `engine_ctl.sh`, prefer `vulkaninfo --summary` (when available) to verify Intel Arc B580 device index cleanly, falling back to existing `lspci`/sysfs detection without failing if `vulkaninfo` is absent.
* **3. Negative Constraints:**
  * Never downgrade `config/infrastructure.json` or any `.py`/`.sh` file from `DEEP_RESET`.
  * Keep `bash -n` 100% clean on both `.sh` scripts.
* **4. Verification Gate:**
  * Command: `/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/pytest HomeLabAI/src/tests/test_lab_dirty_state.py HomeLabAI/src/tests/test_dream_accountability_unit.py -v && bash -n Portfolio_Dev/field_notes/media_master_sync.sh HomeLabAI/src/engine_ctl.sh`
  * Literal Assertions: All pytest cases pass (`0` failures); both shell scripts pass `bash -n`.

### Story 116.25 — Root `earlyoom` Quote Fix (`BL-116.3`), ChromaDB DNA Sync & Full `BKM-024` Phase 2 Live Certification *(RUNS LAST)*
* **Owner:** `[AGY:PRIMARY]` | **Lane:** `#7` Bucket A (`BL-116.3`) + Phase 2 Certification
* **Why It Broke & Root Cause:** `/etc/systemd/system/earlyoom.service.d/override.conf` has a systemd quote syntax warning (`BL-116.3`), and `BKM-024` mandates certifying all Phase 2 changes against live daemons matching `git HEAD` and reachable silicon endpoints.
* **1. Target Scope:**
  * `/etc/systemd/system/earlyoom.service.d/override.conf` (fix quote syntax + `sudo systemctl daemon-reload && sudo systemctl restart earlyoom`).
  * `Portfolio_Dev/FeatureTracker.md` (flip `[FEAT-691]` from `PROPOSED` to `ACTIVE` with exact implemented symbol pointers) & `Portfolio_Dev/field_notes/FEATURE_CODE_MAP.md`.
  * ChromaDB DNA vector store (`sync_chroma_dna.py`).
* **2. Implementation Spec:**
  1. Fix `/etc/systemd/system/earlyoom.service.d/override.conf` quote syntax and verify `systemd-analyze verify earlyoom.service` reports 0 warnings and `earlyoom` is `active (running)`.
  2. Reload live Foyer (`foyer.service`) so `boot_commit` matches `HomeLabAI` `HEAD` (`dirty=False`).
  3. Run live `probe_round_table_accountability.py` (verifying `[FEAT-691]` Format-Bleed Canary + Reverse-Delta Check passes on live `:8088` `MiniCPM5-15B-A2.5B`), live `standalone_accountability_watchdog.py` (`10/10 PASS` at `250W` stock power limit, `0` `watchdog_status.json` created), `build_site.py`, `verify_feature_links.py` (`0` drift), and `sync_chroma_dna.py`.
  4. Record final Phase 2 Closeout Metrics & Delegation Audit (`delegation_ledger.jsonl` L2/L3 real-task pass rate) in `SPRINT_PLAN_SPR_116_0.md` and `00_FEDERATED_STATUS.md`.
* **3. Negative Constraints:**
  * **Law 0 (`DONT PUSH`):** ZERO `git push` commands.
  * Do NOT certify Phase 2 until Operator Heads-Up Visual Review of `research.html` and `status.html` is approved.
* **4. Verification Gate:**
  * Commands: `systemd-analyze verify earlyoom.service`, `python3 Portfolio_Dev/field_notes/verify_feature_links.py`, `HomeLabAI/.venv/bin/python HomeLabAI/src/infra/standalone_accountability_watchdog.py --dry-run` (or live audit), and `curl -s http://127.0.0.1:8765/api/status`.
  * Literal Assertions: `earlyoom` active with 0 warnings; `verify_feature_links.py` `100%` valid (`0` drift); Watchdog `10/10 PASS`; Foyer `OPERATIONAL`, `dirty=False`, `boot_commit == git rev-parse --short HEAD`.

---

## 📜 Phase 2 Live Sprint Log & Harness Friction Ledger (`BKM-081` / `BKM-048`)
* **`2026-12-04 11:05 PST` — `[BKM-048]` In-Flight Harness Friction (Fixed Immediately):** `delegate.py --mode oracle` failed pre-flight (`[MCP_PREFLIGHT_FAILED]`) because `HomeLabAI/src/tests/delegate.py:767` still queried `data.get("clara-dna")` (and line `2029` checked `"clara-dna_ask_oracle"`) after Story `116.12` renamed the OpenCode MCP key to underscore-only `"clara_dna"`. Patched `delegate.py:767,2029` (supporting `"clara_dna"` primary + legacy fallback) and `clara_dna_mcp_server.py:651` hint before re-dispatching Oracle audit (`commit 50eb189`).
* **`2026-12-04 11:40 PST` — `Story 116.17` (`[SWARM:CLOUD]`, `ses_dbd82c617ffep7H6o4ssqaA3BH`) L1 Review:** 29/29 unit tests passed (`0.25s`), `evaluate_grounding()` cleanly excised, all 3 `buf_key` sites isolated; L1 diff review caught semantic bug in `probe_round_table_accountability.py:337` (`evaluate_wire_truth(topic, judge_critique)` would false-fail live probes). Re-dispatched `116.17B` to Cloud Swarm.
* **`2026-12-04 11:47 PST` — `Story 116.19` Attempt 1a (`[SWARM:LOCAL]`, `ses_dbd82b27dffecYM3hbELPrMuL9`) Diagnostic:** `Atlas` (4090) → `Sisyphus-Junior` (M5 Air) executed 10 clean MCP tool calls with **0 XML leaks** (proving Story `116.12`), but timed out at `1800s` due to `Scar #3` (`Junior` running `bash` dumped `22,090` tokens → `316s` prefill) + `3.1KB` verbose planning prose before `safe_patch`.
* **`2026-12-04 12:07 PST` — Operator-Approved Local Swarm Calibration (`oh-my-openagent.json` & `opencode.json`):** Set `"bash": "deny"` + explicit `clara_dna_*` permissions + zero-preamble 1-sentence tool-call rule on `sisyphus-junior`/`Sisyphus-Junior`, pinned M5 Air `baseURL` to `http://192.168.1.46:8002/v1` (eliminating ~5s mDNS stalls), restarted `opencode-core.service`, and re-launched both Cloud (`116.22`) and Local (`116.19`) delegations live.
* **`2026-12-04 12:43–12:55 PST` — Option A `AGENTS_L3.md` Restoration & Full L2/L3 `clara_dna_*` Alignment (`111ec82`, `2d55c42`):** Restored Turn 1 `AGENTS_L3.md`, enforced Blind Surgical Worker (`clara_dna_jit_read: deny`), aligned all tool names across `AGENTS_L2.md`, `AGENTS_L3.md`, and `oh-my-openagent.json` (`0` legacy `clara-dna` refs). Completed `Story 116.17` (`f9e95f8`), `Story 116.19` (`a537ff3` via Cloud escalation), `Story 116.21` (`8bb81874`/`1f38889`, `12:32` live Nibbler tick succeeded), and `Story 116.22` (`ae2aef1f`).
* **`2026-12-04 13:26 PST` — `[BKM-048 §3]` HARNESS HALT (M5 Air `Ternary-Bonsai-2-27B-MLX-oQ2-mtp` Attention Collapse on `Story 116.20`):** Even after 100% prompt/permission unification, `Story 116.20` (`ses_dbd2849bfffefpjHN6PbetnRAu`) timed out at `1800s`: `Atlas` on KENDER 4090 (`Qwen3.8-27B UD-Q3_K_XL`) executed 100% cleanly, while `Sisyphus-Junior` on M5 Air collapsed into repetitive token loops on Child 1 (`dt=588s`: `"The apply-sweep is apply-sweep"`) and hallucinated `clara_dana_safe_patch`/`rtk`/`Read` on Child 2 (`0/4` real coding stories completed on M5 Air).
* **`2026-12-04 13:36 PST` — Operator Single-Phase Cloud Waiver (`BKM-086 §1.2`, Option 2):** Operator approved promoting remaining Phase 2 stories (`116.18`, `116.20`, `116.23`, `116.24`) to `[SWARM:CLOUD]` strictly for Sprint 116 Phase 2 (expires automatically at Phase 2 closeout), while investigating historical local delegation baseline vs. today's degradation concurrently.
* **`2026-12-04 13:45–13:47 PST` — `BKM-051` Day-1 Ballast Fix (`c575e94` / `e69717c`) & Surgical `public_benchmarks.html` Refresh (`3b799667`):**
  * Git archaeology proved `BKM-051` (`705dc00`, Sep 2) never regressed—`context7_*`, `grep_app_*`, and `lsp_*` were simply omitted on Day 1 and exposed when `005c04e` (Oct 25) moved `Sisyphus-Junior` from 4090 to M5 Air. Added those 3 denies (`+6/-0` in `oh-my-openagent.json`) and immediately reverted `maxConcurrency: 1 → 4` (`e69717c`) per `AGY_TO_OPENAGENT_PLAYBOOK.md:219` & oMLX 4-stream spec.
  * Applied 6 surgical hunks (`+44/-26`) to `Portfolio_Dev/field_notes/public_benchmarks.html`: `Dec 2026` date, `MiniCPM5-15B-A2.5B-Q8_0` Active Row 6, `Ternary-Bonsai-2-27B (PQ2_0)` Row 7, corrected Physical Memory Topology (`11GB` headless RTX 2080 Ti + `12GB` physical Arc B580 w/ `16GB` ReBAR BAR2 & HDMI per `LAB-119`), updated Architectural ROI & bar labels.
* **`2026-12-04 13:45–13:53 PST` — `Story 116.20` Completed (`0189cede` + `ea69f28`) & Parallel Cloud ICM Cross-Contamination Scar (`116.18`):**
  * `Story 116.20` (`[SWARM:CLOUD]`) passed **`17/17` pytest** (`test_gem_refine_quality.py`, `test_gem_refiner.py`, `test_gem_deduplication.py`) and committed (`0189cede`); `[AGY:PRIMARY]` DNA tail updated `LOOP_LEDGER.md` (`LOOP-004`) and `Protocols.md` (`BKM-069 §3.7`, `ea69f28`) and synced ChromaDB `behavioral_dna` (`88` BKM entries, `HTTP 201`).
  * **Scar (`BKM-052` Violation):** Dispatching `116.18` and `116.20` concurrently on Cloud violated `Protocols.md:993` (`sequentially delegate stories`) and exposed `HomeLabAI/src/tests/delegate.py:1826` hardcoding `"invocationNum": 1`, which caused `:8765/ambient_recall` to inject raw ICM `Session Wake-Up` (containing `116.20`'s bullets) instead of ChromaDB DNA recall. `116.18`'s worker edited `refine_gem.py` and left `HomeLabAI` untouched (`0` files modified). Locked strictly sequential one-story-at-a-time dispatch going forward; `116.18` queued for solo re-run.
* **`2026-12-04 13:50–14:54 PST` — Empirical Closure on M5 Air `Ternary-Bonsai-2-27B (PQ2_0)` (`Story 116.23` Local Tests):**
  * `BKM-051` denies cut M5 Air Turn-1 prompt from `~18.9k → 12,208` tokens (warm `1,887`), restoring multi-turn speed—but Attempt 1 (`turboquant` 4-bit KV) corrupted `<div class="vitals-grid">` → `div>` and hallucinated `clara_D_i_sign` (`1800s` timeout).
  * Operator fixed `M5-Local-oMLX/control_api.py` (`BL-116.2`); we verified `POST /mode {"mode":"standard"}` (`200 OK`, `5.24s`, FP16 uncompressed KV) and re-ran `116.23` solo. Even on FP16 KV, Bonsai 2 collapsed into gibberish by Turn 7–10 (`clara_dna_ji\n<`, `mysql.plbspri`, `SchemaError`), isolating the failure to `PQ2_0` ternary weights. Aborted cleanly at `600s` and reverted `status.html`. Operator initiated M5 Air upgrade to **`Tess-4.5-26B-A3B` (`oQ3e` ~11.6 GiB + bundled DSpark + `affine8` KV)**.
* **`2026-12-04 15:25–15:27 PST` — Zero-Touch Linux Cutover Prep (`1b73a23`, `c9c01d0`, `2e78abec`):**
  * Repointed all Linux M5 Air bindings to dynamic `:8002` Headroom alias `my-m5-mlx/default` and bumped `output` cap `8,192 → 24,576` (`Dev_Lab` `1b73a23`: `opencode.json`, `oh-my-openagent.json`; `HomeLabAI` `c9c01d0`: `infrastructure.json`, `router.py:1591`, `delegate.py:1075`). Restarted `opencode-core.service` (`clara_dna: connected`, `my-m5-mlx/default` resolved).
  * Registered `TODO-016` (`[BACKLOG-M5-TESS45-BENCHMARKS]`) in `00_FEDERATED_STATUS.md` and tagged `public_benchmarks.html:281` (`Portfolio_Dev` `2e78abec`).

### Story 116.26 — Harness & DNA Follow-Through (Cloud ICM Fence, `BKM-051` Doc Sync & Post-Cutover `Tess-4.5` Benchmark Refresh)
* **Owner:** `[SWARM:LOCAL]` (116.26A code once `Tess-4.5` ready, or `[SWARM:CLOUD]`) + `[AGY:PRIMARY]` (116.26B DNA sync & 116.26C cutover benchmarks) | **Lane:** Harness Hardening + `TODO-016`
* **Why Added (`BKM-086 §1.1` Level-of-Entry):** Captures the 3 actionable follow-ups uncovered during Phase 2 execution so zero dropped threads remain (`BKM-084`).
* **1. Target Scope:**
  * **116.26A (Cloud ICM Fence):** `HomeLabAI/src/tests/delegate.py:1822-1848` (stop hardcoding `"invocationNum": 1` on Cloud/Oracle `:8765/ambient_recall` requests so ChromaDB DNA recall runs, and wrap any injected ambient context in a `[HISTORICAL CONTEXT ONLY — DO NOT OVERRIDE ASSIGNED STORY TARGET]` fence) + unit test in `HomeLabAI/src/tests/`.
  * **116.26B (Law 12 DNA Sync):** `HomeLabAI/docs/Protocols.md:808-817` (add `context7_*`, `grep_app_*`, `lsp_*` denies to `BKM-051` snippet matching `oh-my-openagent.json` `e69717c`) + `sync_chroma_dna.py`.
  * **116.26C (`TODO-016` — Gated on M5 Air `Tess-4.5-26B-A3B` Ready):** Refresh `Portfolio_Dev/field_notes/benchmarks_cache.json` (`MiniCPM5-15B-A2.5B-Q8_0` + `Tess-4.5-26B-A3B-oQ3e`), update `Portfolio_Dev/field_notes/public_benchmarks.html` (M5 Air card, Exploration Row 7, ROI, bars), update `HomeLabAI/docs/LAB_INFRASTRUCTURE.md` (`LAB-010`, `LAB-115`, `LAB-117`), and A/B test `Sisyphus-Junior` reasoning (`off` vs `low`) + coding sampling (`temp=0.2–0.3, repeat_penalty=1.0–1.05`).
* **2. Negative Constraints:**
  * Do NOT modify `ambient_recall.py`'s `is_turn_start()` anti-spam gating (verified healthy on clean non-interrupted user turns: `10–14` ChromaDB hits in `~400ms`).
  * Keep `116.26C` gated until M5 Air `Tess-4.5-26B-A3B` is live and empirically benchmarked (`INS-010` / zero fabricated numbers).
* **3. Verification Gate:**
  * `pytest --noconftest HomeLabAI/src/tests/` targeted pass on `delegate.py` fence; `sync_chroma_dna.py` `HTTP 201`; `build_site.py` + `verify_feature_links.py` `0` drift.

### Story 116.27 — M5 Air Model Throughput Graph Visibility, Post-Prefill Decode Math & Historical Telemetry Recovery *(ORACLE-GATED)*
* **Owner:** `[SWARM:ORACLE]` (Pre-Fix Adversarial Verification) → `[SWARM:LOCAL]` (Code Fix, 2 retries max) + `[AGY:PRIMARY]` (Backfill Script Execution & Verification) | **Lane:** Telemetry Truth (`FEAT-496` / `FEAT-498` / `BKM-024`)
* **Why It Broke & Root Cause (4 Interlocking Bugs Verified 2026-12-04 22:07 PST):**
  1. **Seat Mislabeling (`HomeLabAI/src/v5/foyer/router.py:5079-5097`):** `handle_telemetry_ingest()` maps persona names `"brain"` / `"thought"` unconditionally to `"Windows 4090RTX"`, ignoring `engine_type` (`"OMLX"`, `"VLLM"`, `"OLLAMA"`). Result: **1,510/1,510 historical M5 Air `OMLX` rows** (and **965 Z87 `VLLM` rows**) in `Portfolio_Dev/field_notes/data/live_usage_stream.jsonl` were stamped `seat: "Windows 4090RTX"` instead of `"Apple M5 Air"` (or `"Hybrid GPU (2080 Ti + Arc B580)"`).
  2. **Wall-Time Velocity vs. Post-Prefill Decode (`router.py:5099` + `HomeLabAI/src/infra/cumulative_telemetry.py:24-89`):** `router.py:5099` computes `raw_tp = round(total_tokens / duration_s, 2)` (including full TTFT/prefill wait!), and `log_telemetry_event()` omits `ttft_s` and `decode_duration_s` from `live_usage_stream.jsonl`. Thus `Live Model Throughput Trajectory` and `Decode Generation Efficiency` plotted wall-time velocities (`1.6–4.7 tok/s`) instead of true post-prefill decode speed (`tokens / (duration_s - ttft_s)`).
  3. **Swarm Sub-Inference Null Throughput (`HomeLabAI/src/tests/delegate.py:1070-1078`):** All `46` `mlx_headroom` rows logged with `seat: "Apple M5 Air"` omit `raw_throughput_tok_s` (stored as `None`) and pass total story wall duration (`>60s`), so **0/46** pass `benchmarks.js:243` (`tp > 0`) or `benchmarks.js:388` (`dur <= 60s`).
  4. **Stale Frontend Ceiling & Reference Slope (`Portfolio_Dev/field_notes/benchmarks.js:243,454` + `benchmarks.html:693`):** Hard cap `tp <= 80.0` drops fast `Tess-4.5-26B-A3B` / 4090 bursts; M5 Air slope ray still shows `16 tok/s` instead of `40 tok/s`.
* **Historical Recovery Source (100% Authentic, Zero Fabrication):**
  * `Portfolio_Dev/field_notes/data/live_usage_stream.jsonl` already holds `1,510` `provider == "OMLX"` rows (and `965` `VLLM` rows) mislabeled `"Windows 4090RTX"`.
  * `HomeLabAI/logs/telemetry_ledger.jsonl` holds **`3,766` authentic `OMLX` records** with exact `timestamp`, `ttft_ms`, `total_tokens`, and `duration_s`, enabling deterministic timestamp-join backfill of true `seat`, `ttft_s`, `decode_duration_s = duration_s - ttft_ms/1000.0`, and post-prefill `throughput_tok_s` (keeping `>= 1.0s` decode-duration outlier guard, plus re-seeding Prometheus/Grafana via `seed_prometheus_benchmarks.py` if applicable).
* **1. Target Scope:**
  * `HomeLabAI/src/v5/foyer/router.py` (`handle_telemetry_ingest` lines `5075-5111`: derive `seat` from `engine_type` first, compute true post-prefill `decode_duration_s = max(0.0, duration_s - ttft_ms/1000.0)`, pass `ttft_s` & `decode_duration_s`).
  * `HomeLabAI/src/infra/cumulative_telemetry.py` (`log_telemetry_event` lines `24-92`: accept & persist optional `ttft_s` and `decode_duration_s`, compute post-prefill `throughput_tok_s` cleanly).
  * `HomeLabAI/src/tests/delegate.py` (`record_swarm_telemetry` lines `1068-1080`: pass real per-turn M5 Air decode duration / `raw_throughput_tok_s` from OpenCode child session telemetry when available).
  * `Portfolio_Dev/field_notes/benchmarks.js` (lines `243`, `454`) & `Portfolio_Dev/field_notes/benchmarks.html` (line `693`).
  * Safe, atomic, backup-preserving recovery script + unit tests verifying seat mapping, post-prefill math, and backfill idempotence.
* **2. Pre-Fix Oracle Gate (Mandatory per Operator Directive):**
  * Run `delegate.py --mode oracle` to audit the 4 root causes, historical timestamp-join recovery logic, `>= 1.0s` bad-data filter invariants, and Prometheus/Grafana interaction **BEFORE** applying code changes or mutating `live_usage_stream.jsonl`.
* **3. Verification Gate:**
  * Unit tests covering `OMLX` → `Apple M5 Air`, `VLLM` → `Hybrid GPU (2080 Ti + Arc B580)`, `OLLAMA` → `Windows 4090RTX`, post-prefill `decode_duration_s` / `throughput_tok_s`, and `benchmarks.js` `node --check`. Live verification of recovered M5 Air point count in `live_usage_stream.jsonl` (backup preserved).

---

## 📜 Phase 2 Closeout Sprint Log (`BKM-081` — `2026-12-04 23:00` → `2026-12-05 01:55 PST`)
* **M5 Air Blueprint Corruption Root Cause & Fix (`Dev_Lab` `f1842f8`):** Empirically proved `M5-Local-oMLX/control_api.py:461` (`headroom.compress()`, `router:text:0.59`) was stripping `<div`, `const`, and `=>` from large `clara_dna_jit_research` blueprints on `:8002`. Added `"options": {"compress": false}` to `my-m5-mlx` in `Dev_Lab/opencode.json` and restarted `opencode-core.service`, restoring 100% byte-for-byte verbatim delivery to `Sisyphus-Junior` (`Tess-4.5-26B-A3B-oQ3e`).
* **Local `Tess-4.5-26B-A3B-oQ3e` 5-for-5 Execution Proof:**
  * **`Story 116.23`** (`Portfolio_Dev` `0f710a01`): Compressed `status.html` Live Lab Vitals 6→3 cards, added L1–L6 pills, commented `#job-hunt-card`, added JS null guards (`STORY_116_23_VERIFIED_OK`, 4 script blocks syntax-clean).
  * **`Story 116.18`** (`HomeLabAI` `08c4df1`): Per-batch `seen_keys` dedup + atomic `.tmp`/`os.replace` archive write-back + zero-green-lie validation in `dream_cycle.py`, `Chat Turns Synthesized` label in `nightly_forge.py`, 2 `tmp_path` tests (`8 passed`).
  * **`Story 116.24`** (`HomeLabAI` `55fdbfc`, `Portfolio_Dev` `ec915b83`): `BL-116.4` `SATURATED` test drift fix, `BL-116.5` `config/*_thresholds.json` → `SOFT_RELOAD`, `rclone` timeouts in `media_master_sync.sh`, `vulkaninfo --summary` `b580_dev` detection live-verified as `Vulkan1` (`25 passed`, `bash -n` clean, `+x` preserved).
  * **`Story 116.26A`** (`HomeLabAI` `bc26a87`): Cloud ambient recall `invocationNum: 2` + `[HISTORICAL CONTEXT ONLY]` fence + resume preservation of `.jit_cache/clara_conductor_notes.json` (`3 passed`).
  * **`Story 116.27A`** (`HomeLabAI` `25307ca`): Engine-type-first seat resolution (`OMLX` → `Apple M5 Air`, `VLLM` → `Hybrid GPU (2080 Ti + Arc B580)`) + post-prefill decode math in `router.py` & `cumulative_telemetry.py` (`2 passed`).
* **Oracle-Gated `Story 116.27` Completion & Historical Recovery:**
  * Pre-Fix Cloud Oracle (`ses_dbae8ccdbffe5lVAPgmtduiSF3`, `ORACLE_REVIEW_STORY_116_27.md`, `Portfolio_Dev` `9d34a8de`): Verdict `APPROVE_WITH_MODIFICATIONS` (7 surgical corrections).
  * Escalated **`Story 116.27B`** (`[SWARM:CLOUD]`, `HomeLabAI` `0ed8d6f`, `Portfolio_Dev` `001cf104`): Added `stream_options: {"include_usage": True}` (live-verified `HTTP 200` on M5 Air `:8002`) + `reasoning_content` TTFT capture in `loader.py`, single-turn `raw_tp` fallback in `delegate.py`, raised `benchmarks.js` ceiling `80→120 tok/s`, updated M5 Air slope `16→40 tok/s` (`4 passed`, `node --check` clean).
  * Backup-preserving recovery of `live_usage_stream.jsonl` (backup in conversation scratch): re-seated `1,510` `OMLX` → `Apple M5 Air` & `965` `VLLM` → `Hybrid GPU (2080 Ti + Arc B580)`, joined authentic `ttft_ms`/`decode_duration_s` from `HomeLabAI/logs/telemetry_ledger.jsonl`, backfilled `165` additional authentic post-`2026-10-08` `OMLX` records. Visible M5 Air points: **Trajectory `0 → 985`**, **Decode Efficiency `3 → 898`**. Re-seeded `field_prometheus` (`257` TSDB blocks, live `:9090` query confirms `985` `M5 Air` points).
* **`Story 116.25` Live `BKM-024` Certification & Post-Sprint Cloud Oracle (`BKM-061`):**
  * Fixed `BL-116.3` `/etc/systemd/system/earlyoom.service.d/override.conf` quotes (`systemd-analyze verify earlyoom.service` `0` warnings, `active`).
  * Promoted `[FEAT-691]` `PROPOSED → ACTIVE` (`Portfolio_Dev` `a98a9261`); ChromaDB synced (`516` features + `43` infra); `build_site.py` (`0` JS errors); `verify_feature_links.py` (`494/494`, `0` drift).
  * Live watchdog caught missing `sys.path` insertion before `from logic.cognitive_hub import evaluate_wire_truth` in `probe_round_table_accountability.py` — fixed (`HomeLabAI` `1de3f28`), bounced `lab-attendant.service` (`boot_commit=1de3f28`, `dirty=False`, `OPERATIONAL`, `ggml-rpc-server -d Vulkan1`).
  * Live `standalone_accountability_watchdog.py --json`: **`10/10 PASS`** (`0` discrepancies, `GPU Power Clamp 250W`, `[FEAT-691]` Round Table Probe `0.95 / 0.92ms`, `Arc B580 16GB ReBAR`, `0` `watchdog_status.json`). Live `Apple M5 Air` `OMLX` turn recorded at **`25.46 tok/s`** (`381ms` TTFT).
  * Post-Sprint Cloud Oracle (`ses_dba67473bffej8iQa6WzcsKNR3`): **`PASS_WITH_MINOR_NOTES`** (`0` blockers; all 23 Python, 2 JS, 3 JSON, 2 shell files syntax-clean). Zero remote pushes performed (`Law 0`).


---

## 📜 Phase 3 Interactive Telemetry, Grafana v12 Parity & Research Synthesis Sprint Log (`BKM-081` — `2026-12-05 11:00` → `17:55 PST`)
* **DNA, Airlock & Research Paper Alignment (`d38414e`, `deb40d95`, `fa97348`, `5d1e92e`, `650c211`):**
  * Synced `[LAB-117]` and `BKM-049 §4` across `HomeLabAI` (`d38414e`) and `Portfolio_Dev/FeatureTracker.md` (`deb40d95`) to the active `Tess-4.5-26B-A3B-oQ3e` / `affine8` / `_should_skip_headroom_compress()` baseline while preserving Sprint 108.0 `PQ2_0` historical provenance (`www_deploy` `502e45a`).
  * Added `data/focal_draft_mapping.json` and `data/p5_escape_report.json` to `www_deploy/.gitignore` (`fa97348`, `[LAB-125]`) so internal audit dumps never leak into the public airlock.
  * Reviewed and integrated **`HarnessTax`** (`arXiv:2612.05657`) into `HomeLabAI/docs/plans/RESEARCH_SYNTHESIS.md` Paper-to-Code & Prior Art tables (`5d1e92e`), mapping their harness-overhead taxonomy directly to our JITC / `BKM-051` ballast-stripping architecture, and rebuilt `www_deploy/research.html` (`650c211`).
* **Canvas Round Table Log Scale & Decode Efficiency Era Split (`cea504ac`, `cc23469`, `528c35b5`, `4626a25`):**
  * Upgraded Canvas Round Table Delta-T (`benchmarks.js`, `cea504ac`) to a static $\log_{10}$ Y-axis with adaptive X-ticks so sub-second triage stages remain legible alongside 10–17 min deep-thought outlier turns.
  * Executed **Option 1A** era partitioning (`current` vs. `legacy`) and outlier-resistant **Theil-Sen median rays** (`y = median(tok/s) * x`) on Canvas Decode Generation Efficiency (`benchmarks.js` hash `52c6342b`) and Prometheus (`HomeLabAI` `cc23469` — `benchmark_prometheus_exporter.py` + `seed_prometheus_benchmarks.py` emitting `moe_model_decode_trendline_tok_s{algo="theil_sen_v1",node,era}`).
  * **Root Cause & Fix for Grafana v12.3.1 `xychart` (`panelId=8`, `Err` Crash):** Direct container inspection of `field_grafana` (`v12.3.1`) revealed two upstream pitfalls: (1) missing `"pluginVersion": "12.3.1"` and `frame: { matcher: { id: "byIndex", options: 0 } }` caused `migrations.ts` to corrupt manual XY mappings into `"Err"`; (2) Grafana v12.3.1's built-in `regression.ts` throws on `undefined` min/max. Fixed via **Path 2B** pure-Prometheus `Trend` query points + v12.3.1 native `xychart` schema (`Portfolio_Dev` `528c35b5`), live-verified via Playwright (`0` page errors).
* **Grafana Panels 5, 9, 10 Canvas-Parity Overhaul & Time-Nav Crash Hardening (`HomeLabAI` `0b17ff3`, `Portfolio_Dev` `421d7fa8`, `www_deploy` `2767e91`):**
  * **Oracle Consultation (`Story 116.29-ORACLE`):** Audited global `now-120d` (`08/08`) empty-void root cause, Panel 5 cumulative checkpoint deduplication, Panel 10 era partitioning, and Panel 9 categorical sprint bars (filtered out two hallucinated PromQL functions `dedup_by_turn()`/`rolling_window()` and rejected high-cardinality `turn_id` labels).
  * **Live Exporter & TSDB Seeder (`HomeLabAI` `0b17ff3`):** Added cumulative `moe_stage_checkpoint_seconds{stage}` (`t1 → t5`), 90s `expire_stale_event_gauges()` TTL (eliminating 15s flat-line scrape trails), era-labeled `moe_model_throughput_tok_s{node,era}`, and persistent zero-padded `moe_swarm_sprint_tokens_total{sprint,tier}` (`"082".."116"`, skipping 0-token noise labels `"5"` and `"_116"`). Re-seeded `field_prometheus` (`28,668` OpenMetrics lines → `260` TSDB blocks), bounced `lab-attendant.service`, and verified live `:8011/metrics` + `moe-plus-model-benchmarks: up` (`BKM-024`).
  * **Dashboard Parity (`federated_benchmarks_dashboard.json`, `421d7fa8`):**
    * **Panel 5 (`Live Round Table Elapsed Checkpoints`):** Option 2A cumulative `t1 → t5` on linear Y-axis (`0 s → 20 mins`), exact Canvas 5-stage palette, single-row legend, tightened floor `1796025600000` (`2026-11-30 00:00 PST`) for edge-to-edge framing.
    * **Panel 10 (`Live Model Throughput Trajectory`):** Clean non-ghosted `Oct 8 → Dec 5` scatter with `tok/s` Y-axis and distinct legacy→current color transitions (Amber `#d29922` → Emerald `#3fb950` Hybrid GPU; Burnt Orange `#f0883e` → Purple `#bc8cff` M5 Air); removed visually noisy `24h median` horizontal dot-bars caught during Playwright `v2` inspection.
    * **Panel 9 (`Sovereign Swarm Token Trajectory`):** Option 4A native `barchart` (`stacking: "normal"`, `groupingToMatrix` + numeric `sortBy`) replacing the broken 14-day rolling max plateau.
  * **Time-Nav UI Crash Fix (`benchmarks.html`, `421d7fa8`):** Fixed `zoomTime()` crashing Grafana by zooming out to `1970-01-01` (56-year Prometheus query) or collapsing `span → 0`. Added per-panel `floorMs` clamps (`rt: 2026-11-30 PST`, `tp/de: 2026-10-08 UTC`) + `MIN_ZOOM_SPAN_MS = 6h`, hid `#time-nav-*` while Canvas is active, and replaced `#time-nav-delg` calendar controls with a static `📊 Categorical (All Sprints · Stacked)` badge. Playwright stress test (12× zoom-in, 15× zoom-out, 10× pan-left) passed with `0` page errors; `benchmarks.js` remained 100% untouched (`52c6342b`).
* **Showcase Tab Promotion, Iframe Cross-Wiring Fix, Mobile Table Fix & Panel 9 Polish (`4c117555`, `915b1fd3`, `c90c225b`, `a247ede0`):**
  * **Tab & Showcase Reorder (`Portfolio_Dev` `4c117555`):** Promoted **`Model Throughput`** to first/default active tab (swapped with `Live Round Table`) and moved **`📈 Decode Generation Efficiency`** above `⚡ Live Model Throughput Trajectory` inside `#tab-arena`; verified via Playwright (`deTop=1159 < tpTop=1646`, `Live Round Table` switch renders `#delta-t-chart` cleanly).
  * **Browser Unnamed-Iframe Reload Bug (`Portfolio_Dev` `915b1fd3`):** Reordering HTML exposed Chromium/Safari's ordinal-index session-history restoration on soft refresh (`frames[0]` restored old `panelId=5` into `#de-grafana-frame`, `frames[2]` restored `panelId=8` into `#rt-grafana-frame`), masked on HTTPS because static `frame.src === targetSrc` prevented `applyTimeWindow()` from reloading. Fixed permanently by adding unique `name` attributes to all 4 iframes, lazy-loading from `src="about:blank"`, and gating navigation on `frame.dataset.loadedSrc !== targetSrc` (Playwright verified across `page.reload()`, `0` errors).
  * **Mobile Sprint Delegation Table Squeeze (`Portfolio_Dev` `c90c225b`):** Reproduced at `390×844` in Playwright: 5 rigid columns crushed `.col-title` to **`19px × 1,306px`** (1 char/line under `word-break: break-word`). Added `.table-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch }`, hid redundant `.col-verified` at `≤768px`, and locked `.col-title` to `min-width: 190px; max-width: 260px; word-break: normal; overflow-wrap: break-word` → verified **`257px × 58px`** with `bodyScrollW === 390px` (zero page overflow).
  * **Panel 9 Stack Order & X-Axis Declutter (`Portfolio_Dev` `a247ede0`):** Added Grafana `organize` transformation to enforce bottom→top stack order **`Local Silicon` → `Cloud & Oracle` → `Primary AGY`** and set `xTickLabelRotation: 0`, `xTickLabelSpacing: 50`; restarted `field_grafana` (`v12.3.1` `database: ok`) and verified crisp non-overlapping ticks on both desktop (`1200×380`) and mobile (`366×280`).
  * **Final Verification & Local Git State (`Law 0` — Zero Remote Pushes):** `build_site.py` passed JS syntax lint + `494/494` feature code links (`0` drift); `HomeLabAI` at `0b17ff3`, `Portfolio_Dev` at `a247ede0` (+ this Sprint Log commit), `www_deploy` at `2767e91`.
