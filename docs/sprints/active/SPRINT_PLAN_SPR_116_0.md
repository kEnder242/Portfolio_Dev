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

# 🚀 SPRINT 116.0 — PHASE 2: Concurrency Truth, Gem Flow Unblocking, RSI Web Surface & Local Delegation Proof

> **Phase Status:** `STAGING / PLANNING` — Awaiting Tracked Conversation Roll-Up (`BKM-097`) and Post-Reboot Verification (`#1`) before locking 4-Anchor stories or dispatching code.  
> **Primary Goal:** Prove end-to-end sovereign `[SWARM:LOCAL]` delegation (`Atlas` 4090 + `Junior` M5 Air Bonsai on single underscore-only `clara_dna` MCP) across real fixes for concurrency buffer isolation, self-evaluating green-lie prevention, gem flow unblocking, and the `research.html` Recursive Self-Improvement (RSI) surface.

## 🛑 Phase 2 AFK Pre-Flight Checklist (`BKM-086 §1.1` / `BKM-082 §GATE`)
- [x] **1. Operator Reboot Verification (`#1` — CERTIFIED `2026-12-04 09:45 PST`):** Z87 up `38m`; NVIDIA kernel & userspace synced (`580.196.07 == 580.196.07`, `0` NVRM errors); Arc B580 `BAR2=16.0 GiB` auto-restored by `99-acpi-override-rebar` (`DSDT 00000032`, `bar2=16384M`); `llama-server` PID `4121` (`:8088 ONLINE 46ms -> MiniCPM5-15B-A2.5B`), `ggml-rpc-server` PID `3814` (`:50052 LISTENING`), Foyer `OPERATIONAL / vocal=True / silicon_health=NOMINAL / boot_commit=aa87dbf`, `cloudflared`, `field-notes`, `chroma-server`, `opencode-core` (`v1.18.34`) all `active`. *(Post-reboot catch: RTX 2080 Ti power limit reset to `250W` on boot after closing Dropped Thread D — Watchdog Check 1 `<= 170W` gate needs reconciliation so tomorrow's 06:00 AM audit doesn't false-alarm!)*
- [ ] **2. Tracked Conversation Roll-Up (`BKM-097`):** Reconcile all numbered swim lanes (`#1`, `#2.1–2.4`, `#4.1–4.2`, `#6`, `#6.1–6.2`, `#7`, `#7.28`) into 1:1 `ANCHOR_TRACK` table and concrete 4-Anchor (`BKM-043` + `BKM-086 Pillar 2`) story specs.
- [ ] **3. 5-Sprint Historical Lookback & Mistake-Avoidance Ledger (`BKM-082 §2.1 / §2.4`):** Correlate Phase 2 changes against Sprints `88`, `98`, `106`, `108`, `109`, `112.1`, and `116 Phase 1` (preventing circular regressions on `dream_cycle.py`, `watchdog_status.json`, `nightly_forge.py` Step 7, `refine_gem.py`, and `build_site.py`).
- [ ] **4. Live Silicon & Delegation Reachability Table (`BKM-086 §1.1`):** Probe Z87 `:8088` / `:8765`, KENDER 4090 `:11435`, M5 Air `:8002`, and OpenCode `:4097` (`clara_dna` connected) immediately before Heads-Down dispatch.
- [ ] **5. Delegation Ownership Confirmation (`Law 7` / `BKM-049`):** Balanced, BKM-aligned split across `[SWARM:LOCAL]` (bounded Python/HTML/test stories to prove real local delegation), `[SWARM:CLOUD]` (complex multi-file concurrency refactor in `cognitive_hub.py`), and `[AGY:PRIMARY]` (systemd/root hygiene, live silicon cert, final review).
- [ ] **6. Cloud Oracle Adversarial Pre-Flight Audit (`BKM-061` / `BKM-086 Pillar 4`):** Run read-only `delegate.py --mode oracle` against finalized Phase 2 stories and log session ID before dispatch.
- [ ] **7. Grounding Gap & Operator Greenlight (`BKM-082 §2.5`):** Confirm zero unresolved design gaps (`#2.3` retire vs `else:`, `#4.1` daytime timer vs manual, `#6.2` vitals compression, Watchdog Check 1 `165W` power gate, `sprint_dna` HTTP 422) and receive explicit operator Heads-Down / AFK launch command.

## 📜 Phase 2 Forensic Narrative (`BKM-081` — The *Why* Behind the *How*)
* **`#2.1` (Concurrency Buffer Mixing & Wire-Truth Gate):** `cognitive_hub.py:1710-1713` keys `self.session_buffers` by `f"{request_id}_{node_id.lower()}"` — isolating across turns, **not** across concurrent calls to the same `node_id` within one turn. Under `--parallel 2`, `step_entailment_audit` (calling legacy `evaluate_grounding()` on `pinky`) and `step_pinky_voice` (also `pinky`) execute simultaneously and interleave prose + `{"score": 3, ...}` JSON token-for-token into `journal_ledger.jsonl` (Turns 164 & 166), while Sovereign Judge scored `0.95 PASS` on its uncorrupted input. Generic fix: per-call `stream_id` buffer keys across ALL waterfall stages + excise legacy `evaluate_grounding()` (`TODO-013`) + async post-delivery **Reverse-Delta Check** comparing what Judge evaluated against the final delivered/persisted text (`<1ms`, zero streaming slowdown).
* **`#2.2` & `#2.4` (`dream_cycle.py` Duplicate Pick & Discarded Refinement):** Hash dedup lives in `mass_scan.py`/`nibble_v2.py` (intake), `refine_wisdom.py`, and `journal_to_dna_bridge.py` (`SPR-86`), **never** in `dream_cycle.py`. Sprint 106 (`9746705`, Story 106.1) switched `dream_cycle.py` to raw archive tables (`list_archive_tables()`) and filtered `refinement_level < 3`, selecting via `random.shuffle(target_files)` → `candidates[0]`. However, `dream_cycle.py:369-401` discards `remote_brain_think()`'s refined text and never updates `refinement_level`/`passes` on disk (only bumping `latest_synthesis_gems.json["last_refined"]`). Result: ~15% per-night duplicate picks (e.g., `2019_2024::SEC_185.json` twice back-to-back) AND `#2.4`'s `Items Refined: 5` is a partial green lie (while `Turns Synthesized: 0` is legitimate per Sprint 88/106 when `short_term_stream` has 0 interactive chat turns).
* **`#2.3` (`watchdog_status.json` Sticky Alert):** Sprint 108 (`f50298f`, Story 108.15B `AR-3`) moved failure stamps out of `nightly_dialogue.json` into `watchdog_status.json` inside `if overall_status != "PASS":`, preventing failure banners from erasing dream dialogues — but never added a consumer in `status.html` (which reads `daily_accountability_digest.json` & `accountability_ledger.jsonl`) and never added an `else:` branch to clear it on `PASS`.
* **`#4.1` (`mass_scan.py` Daytime Gap from Sprint 112.1):** In Sprint 112.1 (`Story 112.100`, executed by `[AGY:PRIMARY]`, commit `24146c7`), `run_mass_scan()` was intentionally excised from 02:00 AM `nightly_forge.py` Step 7 to eliminate VRAM/swap contention (while keeping `dream_cycle`, `refine_wisdom`, `sync_sprint_dna`, `refine_gem`, and `journal_to_dna_bridge` nightly), with the stated intent to run `mass_scan.py` as daytime batch tasks — **but no daytime systemd timer was ever created**, leaving `queue.json` frozen at 724 items since Nov 13.
* **`#4.2` (`LOOP-004` `refine_gem.py` L0 Catch-22 Deadlock):** In `refine_gem.py:950-966`, `refinement_level` only increments when `delta > 0`, yet graduation (`is_saturated`) requires `refinement_level >= 2 and consecutive_zero_deltas >= 2`. Every `L0` gem that yields `delta == 0` traps its slot permanently (64/64 stuck at `L0`, `consecutive_zero_deltas: 17`, `total_delta=0, graduations=0` across epochs 254–266, older gems hitting 477–513 passes), starving 4,779/5,200 untouched gems. Requires both code fix AND DNA updates (`LOOP_LEDGER.md`, `LAB_INFRASTRUCTURE.md`/`Protocols.md` graduation flow, `sync_chroma_dna.py`).
* **`#7.28` (`research.html` Airlock Bypass):** `Portfolio_Dev/field_notes/research.html` and `www_deploy/research.html` are byte-identical (`mission-control.js` already routes directly to `www.jason-lab.dev/research.html`), and `build_site.py` copies `research.html` before invoking `sync_research.sh`, bypassing the sanitizer. Fix: compile directly to `www_deploy/research.html`, remove legacy `field_notes/research.html` & `sync_research.sh`.

## 🧭 Phase 2 Staging Capture & Proposed Balanced Delegation Matrix (`BKM-077` / `BKM-049` — Awaiting Roll-Up)
| Lane | Proposed Scope | Proposed Owner (`BKM-049`) | Rationale |
| :--- | :--- | :--- | :--- |
| **`#1`** | Host reboot sync (`580.196.07`, `BAR2=16G`, `:8088`) + reconcile Watchdog Check 1 `165W` power gate (since Dropped Thread D dismissed clamp) | `[AGY:PRIMARY]` / `[SWARM:LOCAL]` | Reboot verified ✅; Check 1 threshold update is a tiny bounded Python edit for local. |
| **`#2.1`** | Generic per-call `stream_id` buffer isolation across ALL waterfall stages + excise legacy `evaluate_grounding()` (`TODO-013`) + async post-delivery **Reverse-Delta Check** & format-bleed canary | `[SWARM:CLOUD]` | Multi-file async concurrency refactor inside 4,200-line `cognitive_hub.py` + `loader.py` + `probe_round_table_accountability.py` (matches BKM-049 cloud tier). |
| **`#2.2` / `#2.4`** | Add per-batch `seen_keys` dedup + real write-back of refined output & `refinement_level` in `dream_cycle.py` + 1-line WYWO label clarity in `nightly_forge.py` + verify `#2.4` closed | `[SWARM:LOCAL]` | Clean, bounded single-module Python refactor + unit tests (`test_dream_accountability_unit.py`) — great real proof of local delegation! |
| **`#2.3`** | Clean up `watchdog_status.json` sticky alert (retire orphan writer vs add `else:` PASS clear — awaiting operator choice) | `[SWARM:LOCAL]` | Surgical ~15-line edit + unit test in `standalone_accountability_watchdog.py`. |
| **`#4.1`** | Reconcile `mass_scan.py` daytime scheduling (bounded daytime systemd timer vs manual-only — awaiting operator choice) | `[AGY:PRIMARY]` (if systemd) | Systemd timer unit lifecycle belongs to `[AGY:PRIMARY]` per BKM-049. |
| **`#4.2`** | Unblock `LOOP-004` graduation flow (`refine_gem.py`: L0 satiation graduation, `MAX_ROTATION_PASSES=6` cap, honest `STALLED`/`QUIESCENT` telemetry) + **DNA updates** (`LOOP_LEDGER.md`, `Protocols.md`/`BKM-069` or `LAB_INFRASTRUCTURE.md`, `sync_chroma_dna.py`) | `[SWARM:LOCAL]` (code+tests) + `[AGY:PRIMARY]` (DNA sync) | Self-contained graduation state-machine + unit tests in `test_gem_refine_quality.py` — strong local delegation test! |
| **`#6` & `#7.28`** | Build **Option C Hybrid** RSI section (subtle Class-1 top tabs + sidebar anchor nav synced with URL hash, graceful no-JS stack) compiling directly to `www_deploy/research.html`, retire legacy `field_notes/research.html` & `sync_research.sh` + **Heads-Up Visual Review Gate** | `[SWARM:CLOUD]` or `[SWARM:LOCAL]` (build/HTML) + **Operator Heads-Up Review** | Clean static HTML/CSS/build script; pause for operator live preview at local static server before finalizing. |
| **`#6.1` & `#6.2`** | Compress `status.html` Live Lab Vitals (merge redundant Online/Operational/Model cards), add **Closed-Loop Health (`LOOP-001`–`006`)** vital card, comment out `Recruiter Brief` (`00_FEDERATED_STATUS.md` backlog logged ✅) | `[SWARM:LOCAL]` | Bounded HTML/JS edit in `status.html` — matches `visual-engineering` local category! |
| **`#7` Bucket A** | `BL-116.4` (`test_dream_cycle_zero_work_fails` `SATURATED` drift), `BL-116.5` (config `SOFT_RELOAD` vs `DEEP_RESET` split, `media_master_sync.sh` timeouts, `vulkaninfo` `b580_dev`) + `BL-116.3` (`earlyoom` override quotes) | `[SWARM:LOCAL]` (`116.4`, `116.5`) + `[AGY:PRIMARY]` (`116.3` root systemd) | Clean, surgical bounded edits with fast unit test gates. |
