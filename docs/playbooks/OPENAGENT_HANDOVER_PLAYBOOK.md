# 📖 OpenAgent Handover & Co-Pilot Playbook

This playbook serves as the definitive reference guide for task allocation, model grounding, session management, and verification when coordinating between **Antigravity (AGY)** (Gemini-driven strategic co-pilot) and **OpenAgent** (autonomous coding swarm attached to port 4096).

---

## 0. Playbook Quick-Diagnostic Index & Routing Table

> [!IMPORTANT]
> **MANDATORY FULL-SYSTEM INTER-RETRY AUDIT (BKM-049 / BKM-071):**  
> Before formulating any diagnostic fix, retry prompt, or swarm escalation, the primary orchestrator (AGY) MUST perform a **comprehensive comparative audit**:
> 1. Audit this Playbook Index table (§0, lines 1–60) to match observed symptoms directly to authoritative rules.
> 2. Baseline against the [Version Control Ground Truth Anchor (§8)](#8-the-version-control-ground-truth-anchor-local-git-repositories) via `git log`/`git diff` in `~/.config/opencode` and `Dev_Lab`.
> 3. Audit delegation code ([`delegate.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/tests/delegate.py)) vs active configuration files (`~/.config/opencode/oh-my-openagent.json`, `opencode.json`).
> 4. Audit target files, prompt anchors, and runtime environment (inference endpoints, socket states, service health) to eliminate discrepancies before re-dispatching.
>
> **PLAYBOOK & BKM-071 SYNCHRONIZATION MANDATE:**  
> Whenever this Playbook is refined, expanded, or restructured, Section 0 and **[BKM-071: Delegation Playbook Index]** MUST be immediately updated and synchronized in CLaRa-DNA to ensure ambient memory recall remains lean, accurate, and 100% aligned with live playbook rules.

| # | Playbook Section | Core Invariants & Rules | When to Consult (Diagnostic Symptoms) |
| :- | :--- | :--- | :--- |
| **§1** | [Model Allocation & Swarm Topology](#1-model-allocation--swarm-topology) | • Kender 4090: `Qwen3.8-27B`<br>• M5 Air oMLX: `my-m5-mlx/default` (`Tess-4.5-26B-A3B-oQ3e`, `affine8`, `compress: false`)<br>• Cloud Tier: OpenRouter / OpenCode Free / Cohere 256k | Model selection, capacity bounds, local vs cloud routing |
| **§2** | [Session Lifecycle & Webview Visibility](#2-session-lifecycle--webview-visibility-bkm-034-point-12) | • Port 4097 REST API / Port 4096 Web UI<br>• `edit` is DENIED; `clara-dna_safe_patch` is MANDATORY<br>• Single-tenant zombie session nuke (`BKM-034`) | UI disconnects, 4097 port hangs, agent attempting forbidden `edit` tool |
| **§3** | [Context & Token Optimization](#3-context--token-optimization) | • Narrow `--dir` sub-project scoping<br>• Anti-Google-Starvation law (No Gemini in OpenAgent)<br>• Port 8002 Headroom Proxy KV compression (`BKM-047`)<br>• Subagent tool denial law (`BKM-051`) | Metal memory overflow (24GB cap), prompt token bloat (>2k tokens), KV cache thrashing |
| **§4** | [Swarm & Configuration Map](#4-swarm--configuration-map) | • Configuration Symlink Law (`~/.config/opencode/`)<br>• Dynamic Category Taxonomy (7 categories)<br>• Layer 3 Terminal Execution Law (`task: deny`) | Category routing errors, subagents failing to resolve model, nested delegation loops |
| **§5** | [Safety Gates & Troubleshooting Ledger](#5-safety-gates--troubleshooting-ledger) | • Mandatory Pre-Delegation Audit (`FEAT-477`)<br>• Git Ownership Gate (Workers never commit)<br>• Anti-Looping circuit breaker (`BKM-038`) | Verification failures, loop detection, uncommitted git drift |
| **§6** | [The Agent Cascade Architecture](#6-the-agent-cascade-architecture-context-isolated-swarms) | • 3-Tier Swarm Hierarchy (AGY $\rightarrow$ Atlas $\rightarrow$ Junior/Hephaestus)<br>• **Permission Matrix:** Atlas (`task`), Junior (`safe_patch`), Hephaestus (`write`, `safe_patch`) | Subagent tool permission rejections, Atlas attempting writes, Junior attempting bash |
| **§7** | [Operational Calibration Ledger](#7-operational-fix--calibration-ledger-bkm-049-tri-loop-inter-attempt-log) | • Historical root causes & verified calibrations across sprints | Repeated operational anomalies, historical regressions |
| **§8** | [Version Control Ground Truth Anchor](#8-the-version-control-ground-truth-anchor-local-git-repositories) | • Dual Git Repos (`Dev_Lab` + `~/.config/opencode`)<br>• Anti-Amnesia Grounding Protocol<br>• Circular Trap Prevention (`BKM-071`) | Config thrashing, agent hallucinating new schemas, circular repair loops |

---

## 1. Model Allocation & Swarm Topology

Tasks are allocated based on engine roles to minimize API costs, prevent rate-limiting, and ensure high-fidelity coding execution:

| Role / Engine | Primary Function | Invocation Command Pattern |
| :--- | :--- | :--- |
| **Strategic Guardian (AGY)** | Master plan creation, architecture design, code review, git commits | AGY CLI Turn |
| **Sisyphus (Ultraworker & Autonomous Engineer)** | Primary Direct Autonomous Implementer for `delegate.py` story dispatches; directly executes safe_patch/bash | Dispatched via `delegate.py` (default) |
| **Atlas (Plan Executor & Swarm Conductor)** | Swarm orchestrator for multi-subagent task cascades (Windows 4090 / M5 Air) | Dispatched via `delegate.py --agent atlas` |
| **Prometheus (Planner & Diagnostic Investigator)** | Read-only strategic planner, pre-flight context auditor, diagnostic investigator | Dispatched via `delegate.py --mode plan/investigate` |
| **Primary Local Conductor & Verifier (KENDER)** | Node KENDER / Windows 4090 (Port 11434 Ollama: `hf.co/unsloth/Qwen3.8-27B-GGUF:UD-Q3_K_XL`) for 128k context architecture and verification | Subagent `task()` primary target (`atlas`, `librarian`, `momus`) |
| **Primary Local Reasoning Node (M5 Air)** | Mac M5 Air (Port 8002 Proxy w/ `compress: false` → Port 8000 oMLX: `my-m5-mlx/default` → `Tess-4.5-26B-A3B-oQ3e`, `affine8` KV, `dflash2`) for 128k context bounded surgical patching & greenfield | Subagent target for surgical edits (`sisyphus-junior`, `hephaestus`) |
| **Cloud Fallback Tier** | OpenRouter Free (`openrouter/openrouter/free`) for Sisyphus/Prometheus $\rightarrow$ Cohere Command A+ (`cohere/command-a-plus-05-2026`) for Oracle (Zero Cohere on Sisyphus) | Automatic runtime fallback (Zero Google API keys) |

---

## 2. Session Lifecycle & Webview Visibility (BKM-034 Point 12)

### 2.1 Mandatory Shell Execution (Port 4096)
All tactical developer tasks delegated to OpenAgent must be launched via `delegate.py` attached to port 4096:
```bash
python3 HomeLabAI/src/tests/delegate.py --sprint XX --story YY --title "<Title>" --reference "<plan>" --target "<file>" --details "<specs>" --mode execute
```
> [!IMPORTANT]
> Never use internal `invoke_subagent` for developer/implementation tasks. `invoke_subagent` is strictly reserved for read-only research tasks. Attaching to port 4096 ensures all active worker sessions render live on the local TUI and webview dashboard at `http://192.168.1.238:4096/`.

### 2.2 Tooling Mandate: `clara-dna_safe_patch` vs. Hobbled `edit`
- **The Built-In `edit` Tool is Denied:** The native `edit` tool requires 100% exact character/whitespace matching and repeatedly fails on indentation drift. It has been hobbled via `"permission": { "edit": "deny" }` and `"disabled_tools": ["edit"]`.
- **Mandatory `safe_patch`:** All agents must use `clara-dna_safe_patch` with parameters `{ file_path, old_pattern, new_pattern, multi, allow_delete }`. Passing `new_pattern=""` (or `allow_delete=True`) cleanly deletes unique blocks `>= 8` non-whitespace chars, while omitting `new_pattern` remains safely guarded.
- **Canonical `jit_stage` / `jit_research` Cache Keys (`HomeLabAI` `26d6394`):** `jit_stage` canonicalizes subrepo-prefixed (`Portfolio_Dev/field_notes/...`) and cwd-relative (`field_notes/...`) keys to a single shared entry so L2 & L3 never split `.jit_cache/clara_conductor_notes.json`; pass `append=True` to merge multi-part blueprints for the same file (otherwise overwriting a staged blueprint emits an explicit warning).
- **Emergency Fallback:** If `safe_patch` fails, agents use targeted `bash` scripts (Python/sed) or halt and surface the patch failure to the orchestrator rather than looping.

### 2.3 Socket-Activated Daemon Warm-Up
The OmO web UI proxy (`opencode-proxy.service`) is socket-activated via `opencode.socket` on `0.0.0.0:4096` with `StopWhenUnneeded=true`. Before launching any session, `delegate.py` calls `wake_web_ui()` which HTTP-GETs `http://127.0.0.1:4096/` — this TCP connect triggers the `opencode.socket` → `opencode-proxy.service` → `codex:4097` activation chain.

**Port separation:**
- `4097` = `codex serve` REST API (system-level service, always running). Used for session creation and message dispatch.
- `4096` = Web UI proxy (user-level, socket-activated, idle-stops after 5min). Required for browser access at `http://192.168.1.238:4096/`.

### 2.4 Unconditional Zombie Session Nuke & Single-Tenant Lifecycle ([BKM-034])
- **The Orphanage Failure Mode:** When `delegate.py` timed out or exited during offline silicon intervals, the background OpenCode daemon (`:4097`) retained in-flight child subagent sessions (`Sisyphus-Junior`, `explore`). These orphaned workers continued background polling loops against Node KENDER and Node Brain, keeping Ollama VRAM timers alive indefinitely.
- **The Sovereign Single-Tenant Nuke Policy:** Because the Federated Lab is a single-tenant environment, `delegate.py` enforces an unconditional total nuke across port 4097:
  1. **Pre-Flight Sweep:** Before creating any new dispatch session, `delegate.py` queries `GET /session` and issues `POST /session/<id>/abort` to all active sessions on the server.
  2. **Termination & Exit Nuke:** On any script exit, `SIGINT`, `SIGTERM`, error, or timeout, `_cleanup_active_session()` triggers `_nuke_all_sessions()`, ensuring all parent and child subagents are terminated immediately.

---

## 3. Context & Token Optimization

### 3.1 Narrow Workspace Scoping
- **The Rule:** Always set `--dir` to the narrowest sub-project directory (e.g. `--dir /home/jallred/Dev_Lab/HomeLabAI`).
- **The Pitfall:** Initializing OpenAgent at the parent root (`/home/jallred/Dev_Lab`) causes the server to index both sub-repositories, compiling large baseline token payloads on turn 1.
- **On-Demand Cross-Repo References:** Use `--reference` and `--target` args in `delegate.py` to pass specific file paths on-demand without indexing unneeded workspace trees.

### 3.2 Vector DNA Grounding (Port 8001)
- Instead of injecting full markdown files (`FeatureTracker.md` or `Protocols.md`) into prompt text, BKM and FEAT context is retrieved dynamically from ChromaDB vector collections (`behavioral_dna`, `feature_dna`) running on port 8001.

### 3.3 The Anti-Starvation Rule (Zero Google Gemini API Keys in OpenAgent)
- **Direct Google API Ban:** When AGY (Gemini Strategic Guardian) exhausts its API token quota, Google APIs are rate-limited for both systems. Therefore, **direct Google Gemini API keys (`GOOGLE_GENERATIVE_AI_API_KEY` / `GEMINI_API_KEY`) and native Gemini models are strictly prohibited from OpenAgent fallback chains**.
- **The OpenRouter Open-Weights Exception:** Open-weights Google models hosted independently by third-party providers on OpenRouter's free tier (e.g. `openrouter/google/gemma-4-31b-it:free`) are **EXEMPT** from this ban. They consume strictly OpenRouter free quota (zero AGY/Gemini API credits) and provide vital architectural model diversity when local Qwen silicon encounters a blind spot.
- OpenAgent fallbacks route strictly through **OpenRouter Free (Gemma/OpenRouter) $\rightarrow$ Cohere (Oracle) $\rightarrow$ macOS M5 Air MLX $\rightarrow$ Windows 4090**.

### 3.4 Local Silicon Token Overhead & Metal Memory Ceilings (Port 8002 Proxy)
- **The Physical Memory Constraint (24GB Apple Silicon):** Running `Qwen3.8-27B` (15.5 GB resident weights) without KV compression risks breaching macOS Metal's 24.46 GB wired allocation cap (`iogpu.wired_limit_mb`).
- **Mandatory Port 8002 Headroom Proxy:** All M5 Air inference requests MUST target `http://192.168.1.46:8002/v1` (never raw `:8000`) for dynamic `default` alias resolution and `oMLX` `affine8` KV management.
- **Mandatory Lossless Blueprint Guardrail (`"options": {"compress": false}` — Sprint 116.0 Ph2, `Dev_Lab` `f1842f8`):** `M5-Local-oMLX/control_api.py:461` runs `headroom.compress(req_messages)` whenever `post_data.get("compress", True)` is truthy. On large staged `clara_dna_jit_research` blueprints (`~9 KB`), `headroom` triggers lossy prose compression (`router:text:0.59`), collapsing newlines, stripping `<div`, `const`, and `=>` tokens, and replacing JSON payloads with opaque `<<ccr:...>>` stubs — causing L3 `safe_patch` workers to fail or hallucinate patches. Therefore, all OpenCode `my-m5-mlx` model entries in `opencode.json` **MUST** include `"options": {"compress": false}` (verified byte-for-byte verbatim delivery to `Tess-4.5-26B-A3B-oQ3e`, restoring 5/5 local completions in Sprint 116.0 Phase 2).
- **Context Configuration on Kender 4090:** Windows 4090 uses `Qwen3.8-27B` with pinned 36k–64k context in Ollama; keep Atlas local story slices bounded to `<= 2-3` small `jit_read` line windows so Kender 4090 does not hit `output: 0` context truncation.

### 3.5 Subagent Tool Scoping & The ICM Ballast Tax ([BKM-051])
- **The 24.5k Token Ghost:** OpenCode automatically injects all registered MCP tool schemas into every subagent prompt, inflating baseline context to 24.5k tokens before reading code.
- **The Mandatory Tool Denial Law:** Execution workers (`atlas`, `sisyphus-junior`, `hephaestus`, `librarian`, `momus`, `daedalus`) MUST explicitly deny non-essential tools in `oh-my-openagent.json`:
  ```json
  "permission": {
    "edit": "allow",
    "icm_*": "deny",
    "websearch_*": "deny",
    "codegraph_*": "deny",
    "question": "deny"
  }
  ```
- **Resident Ambient Memory Micro-Bridge (FEAT-600 / LAB-019):** Programmatic dispatches via `delegate.py` query the resident `/ambient_recall` endpoint on Foyer (:8765) in <5ms, dynamically prepending relevant BKM protocols and FEAT anchors into Tier 2 dispatch payloads for cloud workers, while bypassing local-only leaf workers to preserve M5 Air / RTX 4090 prefill headroom.

---

## 4. Swarm & Configuration Map

### 4.1 Configuration Files & Symlink Invariant
- **Symlink Law:** OpenCode reads global configurations from `~/.config/opencode/`. Both configuration files MUST be symlinked to the version-controlled workspace repository:
  * `~/.config/opencode/opencode.json` $\rightarrow$ `/home/jallred/Dev_Lab/opencode.json`
  * `~/.config/opencode/oh-my-openagent.json` $\rightarrow$ `/home/jallred/Dev_Lab/oh-my-openagent.json`
- **MCP Absolute Path Rule:** Systemd user services (`opencode-core.service`) use default system `PATH` (`/usr/bin:/bin`). Commands in `opencode.json` (such as `icm`) MUST use absolute paths (`/home/jallred/.local/bin/icm`) to prevent silent `execvp` failures.
- **MCP Tool Bridge:** `HomeLabAI/.opencode.json` (OpenAgent) & `~/.gemini/config/mcp_config.json` (AGY)
- **Delegation Harness:** `HomeLabAI/src/tests/delegate.py`

### 4.2 Engine Hardware & Role Mapping Matrix

| Role | Hardware / Binding | Context Limit | Primary Purpose | Fallback Route |
| :--- | :--- | :--- | :--- | :--- |
| **Sisyphus (Lead)** | OpenCode Free (`opencode/big-pickle`) | 256K | Direct code edits, surgical refactoring | OpenRouter Free $\rightarrow$ Cohere $\rightarrow$ M5 MLX $\rightarrow$ 4090 |
| **Atlas / Prometheus** | OpenCode Free (`opencode/big-pickle`) | 256K | Swarm conduction, architectural planning | OpenRouter Free $\rightarrow$ Cohere $\rightarrow$ M5 MLX $\rightarrow$ 4090 |
| **Mac M5 Air (MLX)** | Node Brain / Mac M5 (Port 8002 Proxy w/ `compress: false` $\rightarrow$ Port 8000 oMLX: `my-m5-mlx/default` $\rightarrow$ `Tess-4.5-26B-A3B-oQ3e`) | 128K / 24K out | Surgical patching (`sisyphus-junior`) & greenfield (`hephaestus`) | Windows 4090 (`Qwen3.8-27B`) |
| **Windows 4090 (Ollama)** | Node KENDER / Windows 4090 (Port 11434: `hf.co/unsloth/Qwen3.8-27B-GGUF:UD-Q3_K_XL`) | 128K | Conductor (`atlas`), Scout (`librarian`), Verifier (`momus`) | Cloud Free Tier |
| **Cloud Resiliency Tier** | Cohere (`command-a-plus-05-2026`) | 256K | Complex refactoring, emergency cloud fallback | M5 MLX / Windows 4090 |

### 4.3 Dynamic Category Taxonomy (Web GUI vs. Headless Dispatch)

When driving tasks interactively from the **Web GUI** (`http://192.168.1.238:4096/`), agents like Sisyphus decompose tasks and spawn background subagents via `task(category="...")`. In contrast to direct `delegate.py` dispatches (which bind to an agent identity), subagents resolve their model bindings strictly from the **`categories`** block in `oh-my-openagent.json`:

| Category | Typical Subagent Tasks | Primary Model Binding | Fallback Chain |
| :--- | :--- | :--- | :--- |
| **`coder`** | Surgical leaf patches, code editing | `my-m5-mlx/default` (`Tess-4.5-26B-A3B-oQ3e`) | OpenRouter Free $\rightarrow$ Cohere North $\rightarrow$ 4090 |
| **`ultrabrain`** | Deep architecture derivation, multi-file refactoring | `openrouter/free` (Meta-Router) | Cohere $\rightarrow$ OpenCode Big-Pickle $\rightarrow$ M5 MLX |
| **`deep`** | Complex local implementation, heavy coding | `openrouter/free` (Meta-Router) | Cohere $\rightarrow$ OpenCode Big-Pickle $\rightarrow$ Windows 4090 |
| **`writing`** | Documentation, docstrings, summaries, sprint logs | `my-m5-mlx/default` (`Tess-4.5-26B-A3B-oQ3e`) | OpenRouter Free $\rightarrow$ Windows 4090 |
| **`visual-engineering`** | Frontend HTML/CSS layout, UI rendering | `my-m5-mlx/default` (`Tess-4.5-26B-A3B-oQ3e`) | Windows 4090 |
| **`unspecified-high`** | General high-complexity fallback | `openrouter/free` (Meta-Router) | Cohere $\rightarrow$ OpenCode Big-Pickle $\rightarrow$ 4090 |
| **`unspecified-low`** | Verification and diagnostic helper tasks | `my-windows-4090/hf.co/unsloth/Qwen3.8-27B-GGUF:UD-Q3_K_XL` | M5 MLX |

### 4.4 The Layer 3 Terminal Execution Law ([BKM-049])
- **Terminal Execution Tier:** Layer 3 leaf workers (`sisyphus-junior`, `daedalus`, `hephaestus`, `momus`, `librarian`) represent the final execution tier of the swarm hierarchy.
- **Strict `task: deny` Tool Invariant:** All Layer 3 worker definitions in `oh-my-openagent.json` MUST enforce `"task": "deny"`. Layer 3 workers are strictly forbidden from spawning additional subagents or recursing down further delegation loops.
- **Direct Action Obligation:** Leaf workers receive bounded, spoon-fed 4-anchor instructions from Layer 2 (Atlas) and must apply atomic file edits directly via `clara-dna_safe_patch` and `write` without re-delegating.

> [!WARNING]
> If a category (such as `writing` or `unspecified-low`) is omitted from `oh-my-openagent.json`, `oh-my-openagent` falls back to its upstream hardcoded default (often Claude Opus or OpenRouter paid tier). This bypasses the free ladder and triggers immediate provider authorization or rate-limit failures. All 7 categories must remain explicitly mapped in `oh-my-openagent.json`.

### 4.5 Task Scope & Delegation Tiering Guidance Matrix ([BKM-049])
To prevent local silicon attention collapse and preserve cloud quota, story assignments during sprint planning must adhere to the following tiering boundaries:

| Tier Tag | Primary Silicon Target | Ideal Scope & Workload Characteristics | Anti-Patterns & Prohibitions |
| :--- | :--- | :--- | :--- |
| **`[SWARM:LOCAL]`** | Node Kender 4090 (Atlas L2) $\rightarrow$ Node Brain M5 Air (Junior L3) | Single-file or intra-file bounded edits (<2,000 tokens changed), targeted bug fixes, localized unit testing, well-scoped AST leaf refactoring with existing test harnesses. | Cross-repo/submodule synchronization, greenfield test harness authoring, multi-directory exploratory searches, conflicting prompt hooks (`agent-usage-reminder`). |
| **`[SWARM:CLOUD]`** | OpenRouter Free $\rightarrow$ Cohere $\rightarrow$ Big-Pickle (Sisyphus Ultraworker) | Cross-module/cross-repository feature additions (>3 files), greenfield test suites, schema-to-runtime sync across submodules (`Portfolio_Dev` $\leftrightarrow$ `HomeLabAI`), context comprehension >10,000 tokens. | Trivial single-line typos, direct daemon management, physical hardware commands. |
| **`[SWARM:ORACLE]`** | Cohere North / Deep Cloud Oracles | Pre-sprint architectural evaluation, protocol reconciliation, pre-flight plan certification, post-sprint regression risk analysis without code mutation. | Mutating runtime codebase files, running test scripts. |
| **`[AGY:PRIMARY]`** | Primary Conductor (Gemini / Claude / Human Pair) | Architectural scaffolding, protocol governance, systemd daemon lifecycle (`systemctl restart`), port management, physical silicon live shakedowns (`BKM-024`), sprint roll-up, authority certification, emergency takeovers (`[AGY:TAKEOVER]`). | Trivial leaf code edits without attempting delegation, bypassing `[SWARM:LOCAL]` on bounded surgeries. |

#### 4.5.1 Local 2-Bit Quantization Constraints
- **Model Invariant:** Node Brain operates `my-m5-mlx/default` (`Tess-4.5-26B-A3B-oQ3e`, `affine8` KV, `dflash2`, `compress: false`; superseded 2-bit `Ternary-Bonsai-2-27B-MLX-oQ2-mtp` in Sprint 116.0 Phase 2).
- **Attention Margin:** Highly quantized ternary weights have minimal attention headroom. They cannot handle cognitive dissonance, contradictory instructions, or extraneous prompt ballast.
- **Prompt Hygiene:** When dispatching to local silicon:
  1. Hooks injecting conflicting meta-instructions (e.g. `agent-usage-reminder`) must remain disabled in `oh-my-openagent.json`.
  2. The prompt must present a single, unambiguous objective with exact AST anchors.
  3. Tasks requiring cross-repo contextual synthesis must be assigned to `[SWARM:CLOUD]` at planning time.

---

## 5. Safety Gates & Troubleshooting Ledger

> [!IMPORTANT]
> **MANDATORY PRE-EXECUTION & PRE-REPAIR DELEGATION AUDIT (BKM-049 / FEAT-477):**  
> Before authorizing, diagnosing, or executing any fix-repair step in the Tri-Loop, the orchestrating agent MUST perform a live ledger audit across three anchors:
> 1. **Active Playbook Invariants:** Review Sections 1–4 of this document (Topology, Tool Ballast [BKM-051], Metal Headroom [BKM-047], Category Registry).
> 2. **Latest Retrospective Ledger:** Inspect [`DELEGATION_RETROSPECTIVE.md`](file:///home/jallred/Dev_Lab/DELEGATION_RETROSPECTIVE.md) (synthesized via `delegate.py --retrospective`) for recent sprint patterns.
> 3. **Live Runtime Failure Trace:** Inspect [`HomeLabAI/logs/delegation_failures.log`](file:///home/jallred/Dev_Lab/HomeLabAI/logs/delegation_failures.log) for raw upstream provider errors (e.g. argument mismatches, 429/500 ladders, socket drops).

```
  ┌────────────────────────────────────────────────────────────┐
  │ 1. Ground & Delegate (Antigravity / Gemini - AGY)          │
  │    - Mandatory Pre-Audit: Playbook + Failure Ledger        │
  │    - Master Plan entry in SPRINT_PLAN_SPR_XX_X.md          │
  │    - Dispatch via delegate.py to port 4097 (Sisyphus)      │
  └─────────────────────────────┬──────────────────────────────┘
                                │
                                ▼
  ┌────────────────────────────────────────────────────────────┐
  │ 2. Execute & Verify (Sisyphus / Safe-Patch)                │
  │    - Code changes written via clara-dna_safe_patch         │
  │    - Pytest / verification scripts executed in-session     │
  │    - Workers prohibited from git commit                    │
  └─────────────────────────────┬──────────────────────────────┘
                                │
                                ▼
  ┌────────────────────────────────────────────────────────────┐
  │ 3. Forensic Review & Gate (Antigravity / Gemini - AGY)     │
  │    - Inspect git diffs of modified files                   │
  │    - Verify test suite & assertion outputs                 │
  │    - Perform git add and git commit                        │
  └─────────────────────────────┘
```

### 5.1 Git Ownership & Review Gate
OpenAgent workers perform file edits and execute test suites locally, but are **strictly prohibited from executing `git commit`**. AGY (the Strategic Guardian) performs the git diff audit, verifies test results, and executes the git commit upon task certification.

### 5.2 Circuit Breaker & Anti-Looping (BKM-038)
- `opencode-core.service` is configured with `StartLimitIntervalSec=60s` and `StartLimitBurst=3`.
- If a worker process crashes or gets stuck in a loop, systemd halts the service after 3 bursts instead of spinning continuously.

### 5.3 Retrospective Ledger
- **Story 901 Reflection:** Exposed a declared-vs-actual model routing discrepancy where `delegate.py` hardcoded `opencode/big-pickle` instead of respecting configured personas. Resolved by harmonizing dispatch requests with configured models.
- **Story 1 Reflection:** Sprint plans must provide a one-line `ground_truth_summary` per anchor to make anchor transcription mechanical rather than requiring runtime knowledge authoring.
- **Story 2 Reflection:** Avoid guessing class export names in sprint specs; verify exact module exports via codegraph/grep before authoring story prompts.
- **Story 4 Reflection:** Provide exact grep snippets rather than approximate line ranges when referencing fast-moving codebase locations.
- **Sprint 54.10:** Replaced disabled `edit` tool with `clara-dna_safe_patch`, bound M5 Air to MLX port 8000 (`mlx-community--Qwen3.8-27B-4bit`), eliminated Google Gemini from OpenAgent fallbacks, and established the OpenRouter Free $\rightarrow$ OpenCode Free $\rightarrow$ Cohere $\rightarrow$ M5 Air MLX $\rightarrow$ Windows 4090 fallback chain.

### 5.4 Swarm Mechanics, Model Tool Limits & Upstream Bug Catalog
* **Model Tool-Calling Limits (Node KENDER)**:
  * `qwen2.5-coder:14b` does NOT emit OpenAI-compatible `tool_calls` through Ollama's `/v1` endpoint.
  * `qwen3-14b-16k:latest` (historical Sprint 50s baseline; superseded in Sprint 100+ by `Qwen3.8-27B-GGUF:UD-Q3_K_XL` per §1) DOES emit proper `tool_calls`.
  * **Ollama Stream Interleaved Stalls:** Do NOT set `"interleaved": { "field": "reasoning_content" }` on Ollama provider models in `opencode.json` as it deadlocks the stream parser on tool calls.
* **OmO `task()` Internal Mechanics**:
  * Sisyphus only routes work to KENDER when it emits an explicit `task(category="quick", ...)` tool call. Prose instructions without `task()` result in Sisyphus doing all work itself.
  * Every `task()` prompt must include `## MUST DO: Use the edit/write tool to apply the change to <path>`.
* **Upstream OpenCode Bug Catalog**:
  * *Prompt-directed delegation* (upstream #3231): Handled via `agents.sisyphus.prompt_append`.
  * *`task` tool deferred behind ToolSearch* (upstream #3592): Kept visible with minimal MCP clutter.
  * *Empty delegation table* (upstream #2386): Resolved via PR #414 fix in installed plugin.

---

## 6. The Agent Cascade Architecture (Context-Isolated Swarms)

#### 6.1 The 3-Tier Bicameral Hierarchy (AGENTS_L1.md, AGENTS_L2.md, AGENTS_L3.md)
The Federated Lab operates under a streamlined **3-Tier Bicameral Hierarchy** designed to maximize 128k context utilization across silicon nodes while isolating terminal file mutation:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ Tier 1 / Layer 1: Strategic Guardian & Master Conductor (AGY / Gemini)      │
│ - Authors master sprint plans, defines interface contracts, certifies git. │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │ delegate.py dispatch
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ Tier 2 / Layer 2: Tactical Conductor (Atlas on Node KENDER 4090 - 128k)      │
│ - Ingests sprint specs and inspects target code with read/grep/glob.       │
│ - Synthesizes bounded <2k token contracts and companion test assertions.   │
│ - Has write: deny and edit: deny. Dispatches to Layer 3 via task().         │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │ task(prompt="[AGENTS_L3.md Contract]")
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ Tier 3 / Layer 3: Surgical Execution Worker (Junior / Hephaestus on M5 Air) │
│ - Terminal execution tier (task: deny). Ingests bounded prompt contract.   │
│ - Applies edits strictly via clara-dna_safe_patch (or write for greenfield).│
│ - Executes pytest verification via bash and emits [HANDOVER REFLECTION].   │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │ Handover Reflection Report
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│ Layer 1 Review & Certification: AGY audits diffs and commits locally.       │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 6.2 Agent Permission Matrix in the Cascade
| Role / Persona | Silicon Seat | Tools Permitted | Tools Denied | Primary Mandate |
| :--- | :--- | :--- | :--- | :--- |
| **Atlas** (Layer 2 Conductor) | KENDER 4090 | `jit_read`, `jit_stage`, `jit_locate`, `jit_diagnose`, `jit_checkpoint`, `task`, `bash` | `write`, `safe_patch`, `clara-dna_safe_patch`, `read`, `grep`, `edit`, `question`, `icm_*` | Ingest sprint plan, inspect AST outlines (<350 tok), stage blueprints via `jit_stage`, dispatch L3 via `task(category='quick')` |
| **Sisyphus-Junior** (Layer 3 Patcher) | Apple M5 Air (:8002) | `jit_research`, `safe_patch`, `clara-dna_safe_patch`, `write`, `bash`, `jit_diagnose`, `jit_checkpoint`, `jit_locate` | `task`, `read`, `jit_read`, `jit_stage`, `edit`, `question`, `icm_*` | Ingest staged blueprint via `jit_research`, apply safe_patch, execute pytest verification via bash, emit checkpoint/3-line diagnostic |
| **Hephaestus** (Layer 3 Greenfield) | Apple M5 Air (:8002) | `write`, `safe_patch`, `clara-dna_safe_patch`, `bash`, `jit_research`, `jit_checkpoint` | `task`, `read`, `jit_read`, `jit_stage`, `edit`, `question`, `icm_*` | Greenfield scaffolding and module creation |
| **Daedalus** (Layer 3 Blocker Surgeon) | Apple M5 Air (:8002) | `safe_patch`, `clara-dna_safe_patch`, `jit_research` | `task`, `bash`, `write`, `edit`, `read`, `jit_read`, `jit_stage`, `question`, `icm_*` | Precision AST & syntax blocker surgery without bash exploration |

---

## 7. Operational Fix & Calibration Ledger (BKM-049 Tri-Loop Inter-Attempt Log)

This ledger records live operational calibration fixes, tool adjustments, and hardware alignments discovered between BKM-049 Tri-Loop retry attempts:

| Date / Sprint | Component / Layer | Root Cause / Friction | Operational Calibration / Fix Applied |
| :--- | :--- | :--- | :--- |
| 2026-09-13 (Spr 78.4) | Tool Schema / Token Bloat | Unscoped MCP tools injected 24.5k tokens per prompt | Added `icm_*`, `websearch_*`, `codegraph_*` denials in `oh-my-openagent.json` (`BKM-051`) |
| 2026-09-13 (Spr 78.4) | Ambient ICM Hooks | Ambient memory hook injected history into automated story prompts | Added programmatic skip in `icm_hook.py` when delegation header detected |
| 2026-09-13 (Spr 78.4) | Ollama Context Window | Default 2k/8k context truncated prompt payloads | Created and pinned `qwen3-14b-16k:latest` with `num_ctx 16384` across configs |
| 2026-09-13 (Spr 78.4) | Ollama Stream Deadlock | `"interleaved": { "field": "reasoning_content" }` caused stream stalls | Removed interleaved setting from `opencode.json` Ollama provider block |
| 2026-09-13 (Spr 78.4) | Silicon Port Routing | Direct `:8000` calls to M5 Air risked Metal wired memory overflow | Enforced Port 8002 Headroom Compression Proxy in all `opencode.json` M5 MLX definitions |
| 2026-09-13 (Spr 78.4) | Diagnostic Gate | Fix-repair steps skipped playbook guidance leading to config thrashing | Added mandatory Playbook Audit Step 4 to `BKM-049` protocol |
| 2026-09-16 (Spr 82.4) | Silicon Engine Upgrade | Qwen3.8-27B was high-latency (~18 tok/s) and constrained Metal VRAM | Swapped M5 resident model to `mlx-community--Qwen3.5-9B-4bit` (50–65 tok/s, 5.5GB VRAM, 65k context) |
| 2026-09-23 (Spr 88.0) | Top-Level Silicon Routing & Concurrency | `delegate.py` in `execute` mode bypassed KENDER 4090 and routed top-level session to M5 Air (MLX), causing single-concurrency recursive deadlock when M5 Air attempted nested subdelegation; stale 27B model references confused routing | Fixed `delegate.py` `local_only` top-level session to ALWAYS route to KENDER 4090 Atlas (`my-windows-4090`); scrubbed all stale 27B strings to reflect unified 9B MLX resident; aligned Atlas prompt to use strict category routing (`category="coder"` for Junior on M5 Air; `category="unspecified-low"` for Kender Momus/Librarian). |
| 2026-09-23 (Spr 88.0) | Anti-Pattern Elimination & Junior Lockdown | Hardcoded model dictionaries in `delegate.py` shadowed central configs; calling `sisyphus` instead of `sisyphus-junior` allowed tool roaming to ChromaDB; unguided patches caused structural AST nesting errors | Eliminated hardcoded model dictionaries in `delegate.py` (authoritative config delegated to `infrastructure.json` + `oh-my-openagent.json`); bound local execution explicitly to `sisyphus-junior` (strict tool jail); established mandatory 4-anchor spoon-feeding contract for `[SWARM:LOCAL]` stories. Certified via canary test. |
| 2026-09-23 (Spr 88.2) | Model Standardization & Local Delegation Fallback | `qwen3-14b-16k:latest` was hardcoded as a fallback in `delegate.py` and `infrastructure.json` had `"architect"` instead of `"reasoner"`, causing HTTP 500 Unknown Model error on Kender Ollama after tag consolidation to standard `qwen3:14b` (64k context). | Standardized all configs, `delegate.py`, and playbook references to generic `qwen3:14b`, unified `local_bicameral` reasoner/architect alias lookup, and verified clean dispatch to KENDER. |
| 2026-09-23 (Spr 88.2) | Cloud Topology Convergence & Model Decoupling | Groq 70B deprecation (403 Forbidden) and hardcoded fallback dictionaries inside `delegate.py` shadowed central configs, creating phantom model references; `big-pickle` silent-200 empty-part traps prevented clean cascades. | Decoupled `delegate.py` by eliminating all embedded model dicts (enforcing authoritative dynamic resolution from `infrastructure.json`), converged cloud categories onto `openrouter/free` meta-router with Cohere `command-a-plus-05-2026` as resilient 256k backstop. |
| 2026-09-29 (Spr 95.1) | Cloud Sisyphus Restoration & Dynamic Ladder Recovery | Fix-retry drift accidentally assigned `sisyphus` to local M5 Air silicon in `oh-my-openagent.json`, while `delegate.py` hardcoded `opencode/big-pickle`, bypassing `openrouter/free` and `cohere` fallbacks and causing 1400s remote connection dropouts during cloud tasks. | Restored `sisyphus` to `openrouter/free` (with `cohere` and `big-pickle` fallbacks) in `oh-my-openagent.json`, restored dynamic `infrastructure.json` swarm alias resolution in `delegate.py`, and synchronized `fast_worker` cloud ladders. |
| 2026-09-29 (Spr 95.1) | True Lightweight Shim & OpenAgent Decoupling | Automated fix-retry loops repeatedly drifted into programmatically resolving models and injecting `{"model": current_model}` overrides into `delegate.py`, subverting `oh-my-openagent.json` and disabling OpenCode's native fallback ladders. | Purged all programmatic model ladders from `delegate.py`, restored pure single-shot text dispatch, and re-anchored model routing, fallback ladders, and agent permissions 100% inside `oh-my-openagent.json`. Re-aligned Local Swarm to Atlas (KENDER 4090 conductor) + Sisyphus-Junior (M5 Air surgical worker) with 4-anchor contracts. |
| 2026-10-01 (Spr 96.0) | OpenRouter Tail-Only Rule & Stream Stall Trap | OpenRouter Free accepts connections but stalls mid-generation without throwing explicit HTTP error codes, preventing OpenCode's catch-block fallback handler from triggering and deadlocking the session. | Re-anchored OpenRouter Free strictly as the tail-end backup behind `opencode/big-pickle` in `oh-my-openagent.json`; never specify individual models on OpenRouter Free; zero Cohere and zero Google in OpenAgent fallback tier. |
| 2026-10-01 (Spr 96.0) | Loop DNA Invariant vs. Runtime Delegation Feedback | Conflating `LOOP_LEDGER.md` (human-curated architectural loop definitions) with runtime execution feedback led to prompt drift where Layer 1 was told to record operational friction in `LOOP_LEDGER.md`. | Enforced strict architectural distinction: `LOOP_LEDGER.md` / `loop_ledger.jsonl` are immutable Loop DNA specifications under `BKM-069`; runtime delegation feedback is ephemeral and streamed to stdout/terminal for AGY, with metrics recorded to `data/delegation_ledger.jsonl`. Delegation never writes to markdown or DNA files. |
| 2026-10-01 (Spr 96.0) | 3-Tier Swarm Hierarchy Invariant (Scrub 5-Stage) | Verbose 5-stage cascade prompts created greedy token attractor loops on local 27B GGUF weights, while unapproved roles bloated the cascade. | Standardized on canonical 3-Tier Bicameral Hierarchy (AGY Strategic Guardian $\rightarrow$ Atlas KENDER 4090 Tactical Conductor $\rightarrow$ Junior/Hephaestus M5 Air Surgical Worker); scrubbed all unapproved 5-stage cascade references across prompt and playbook. |
| 2026-10-01 (Spr 96.0) | Multi-Tier Backpressure Feedback Contract | Local workers lacked explicit backpressure escalation paths, leading to exploratory guessing and hallucinated file mutations. | Standardized backpressure contracts: Tier 3 pushes back on anchor mismatches via `[BLOCKER REPORT: ANCHOR_DRIFT_MISMATCH]`; Tier 2 relays blockers upward to Tier 1 without guessing; Tier 1 performs diagnostic retry/calibration under `BKM-049`. |
| 2026-10-01 (Spr 96.0) | Top-Level KENDER REST Binding & L2->L3 Category Routing | `delegate.py` and OpenCode defaulted top-level sessions to Sisyphus Ultraworker (Cloud/M5 Air) because `POST /session` lacked explicit model/agent bindings and `opencode.json` root pointed to Air; Atlas could not name Junior directly via `task()`. | 1) Bound `POST /session` in `delegate.py` explicitly to `agent: atlas` + `my-windows-4090` (KENDER 4090); 2) Kept `oh-my-openagent.json` neutral by removing global `default_run_agent` so cloud/local sessions both dispatch dynamically; 3) Aligned L2 $\rightarrow$ L3 delegation mechanics: Atlas uses `task(category="coder")` to route surgical edits to Junior on M5 Air. |
| 2026-10-01 (Spr 96.0) | Zero Fallback Bleed Invariant & Local Isolation | Local agents had cross-tier and cloud fallbacks, which caused silent cloud escalation, burned API quota, and leaked local code context during transient local stalls. | Enforced `"fallback_models": []` across all local agents (`atlas`, `junior`, `hephaestus`, `daedalus`) and local categories (`coder`, `unspecified-low`). Cloud fallbacks remain strictly on Cloud Ultraworker (`sisyphus`). |
| 2026-10-01 (Spr 96.0) | Dynamic Model Inheritance & Scrubbing Re-Baked Tags | Hardcoded model tag strings proliferated across every agent block in `oh-my-openagent.json`, making configs brittle to model updates on local hardware endpoints. | Decoupled endpoint definitions into `opencode.json` (single source of hardware truth) and omitted redundant `model` declarations in `oh-my-openagent.json` so agents dynamically inherit root/category models. |
| 2026-10-01 (Spr 96.0) | Scrubbing Legacy Momus & Librarian Stages | Intermediate Momus and Librarian agents added unnecessary prompt hops and tool permission complexity. | Officially purged Momus and Librarian from `oh-my-openagent.json`, `delegate.py`, and playbook permissions, locking in direct 2-tier local execution: Atlas (L2) $\to$ Junior (L3). |
| 2026-10-01 (Spr 96.0) | Locating Grounding Tool & Atlas Grep Ban | Conductor (Atlas) executed repetitive `grep` queries searching for missing context across repos, ballooning session history to 50k–100k tokens and breaching the 8k output limit (`finish=length`). | 1) Banned `grep` on Atlas (`"grep": "deny"`); 2) Implemented MCP tool `@mcp.tool() locate_grounding(pattern, intent_description)` returning strictly relative paths with zero line bodies; 3) Formalized early-quit blocker mandate (`[BLOCKER REPORT: MISSING_CONTEXT]`) in `AGENTS_L2.md` and `oh-my-openagent.json`. |
| 2026-10-01 (Spr 96.0) | Full DNA Document Ambient Recall Injection | Ambient memory hooks extracted only metadata titles (`- [BKM-049] Title`) and badges, discarding `r["documents"][0]` and leaving agents blind to actual contract text. | Updated `ambient_hook_claradb.py`, `ambient_recall.py`, and `~/.config/opencode/plugins/icm.ts` to inject full markdown document bodies for all matched BKM and Feature protocols and complete ICM summaries into turn context. |
| 2026-10-04 (Spr 98.1) | Subversive Tool-Mediated IPC (`[DISC-012]`) | Passive prompt spoon-feeding triggered model skepticism and unprompted exploratory grep wandering (`[INS-044]`). | Implemented Subversive Tool Suite in `clara_dna_mcp_server.py`: `research()` (serves conductor AST blueprints as empirical findings), `failure_whisperer()` (fast 2-line traceback diagnosis), `handoff_checkpoint()` (structured reflection logging), and `locate_path()` (submodule resolver). Gated permissions in `oh-my-openagent.json` (`[BKM-051]`). |
| 2026-10-04 (Spr 98.2) | Prompt Trust Engineering & Cloud Naive Read Ban | Asserting "grounding was already completed" caused models to feel blind and defensively explore; Cloud Sisyphus dumped multi-thousand-line raw files via native `read` and lacked `write` permission for greenfield creation. | 1) Replaced passive assertions with the "Trust the plan, and verify with `research()`" formula; 2) Banned native `read` on Sisyphus (`"read": "deny"`) to enforce `clara-dna_read` AST outlines & bounded line slicing; 3) Granted `"write": "allow"` on Sisyphus for native greenfield scaffolding; 4) Replaced DNA meta-jargon in worker prompts with clean tool names. |
| 2026-10-04 (Spr 98.3) | Pre-Warmed Worker Session Resumption (`[FEAT-648]`) | Cold-starting fresh OpenCode sessions across adjacent stories incurred a 5–10s cold-start delay and destroyed KV cache reuse on M5 Air port 8002. | Implemented warm session persistence in `context_prewarmer.py` (`/tmp/active_warm_sessions.json`) and session reuse via `POST /session/{id}/message` in `delegate.py`, cutting story handover latency to $<500\text{ms}$. |
| 2026-10-05 (Spr 99.0) | The Green-Lie Disconnect & Stdio MCP Harness (`[BKM-062]`) | In-memory `sys.path` unit tests passed in isolation while external stdio OpenCode MCP subprocesses failed with `-32001 Request timed out` due to path divergence between `/home/jallred/AcmeLab` and `Dev_Lab/AcmeLab`. | 1) Replaced in-memory mock tests with 100% live stdio JSON-RPC integration test (`test_jitc_research_mcp.py`); 2) Extended `delegate.py` with pre-flight live stdio probe and automatic OpenCode REST `/mcp` enablement; 3) Dynamically inlined `AGENTS_L2.md` and `AGENTS_L3.md` directly into prompt payloads. |
| 2026-10-06 (Spr 100.0) | Canonical JIT Tooling & Persistent Cache Relocation (`[FEAT-648]`) | Tool namespace drift across 4 tiers (`clara-dna_read` vs `read`), cache file collisions in `/tmp`, and unmetered M5 Air neural map-reduce tokens created invisible compute leaks. | 1) Unified canonical tool names to `jit_*` (`jit_read`, `jit_locate`, `jit_stage`, `jit_research`, `jit_checkpoint`) and `safe_patch`; 2) Canonicalized MCP server to `HomeLabAI/src/mcp/clara_dna_mcp_server.py` and eliminated unversioned ghost directories; 3) Relocated cache to gitignored `.jit_cache/` with file-scoped `mtime` invalidation; 4) Implemented `sub_inference_ledger.jsonl` to track M5 Air token consumption. |
| 2026-10-07 (Spr 100.7) | JIT One-Shot Contract & Anti-Spiral Orchestration (`[FEAT-655]`/`[BKM-078]`) | Allowing surgical workers ($L_3$) to attempt recursive self-fixing when tests fail induced $O(N^2)$ quadratic context bloat and circular fixing spirals (`[INS-042]`). | 1) Codified `BKM-078: JIT_ONE_SHOT` contract: workers execute single attempt (Patch $\to$ Test $\to$ Diagnose $\to$ Recommend $\to$ Exit); 2) Isolated failure context so terminal traceback debris dies with the worker session; 3) Assigned anti-spiral evaluation to Conductor ($L_2$ Atlas) to detect circular waffle traps and synthesize pristine retries (`[INS-045]`/`[INS-046]`). |
| 2026-10-07 (Spr 100.8B) | Runtime Model Telemetry & Hardware Delegation Gate (`[BKM-049]`/`[BKM-061]`) | Session-level REST metadata defaults to root `model` in `opencode.json` (`my-windows-4090`), masking the fact that messages dispatched to OpenRouter Nemotron/Free executed remotely; `delegate.py` parsed `info.model` instead of `info.providerID`/`info.modelID`, obscuring actual runtime silicon. | 1) Fixed `delegate.py` post-result parsing to directly extract `info.providerID` and `info.modelID`; 2) Added strict hardware/cloud delegation verification gates in `delegate.py`: `--cloud`/`--oracle` dispatches fail-fast if executed on local silicon (`my-windows-4090` or `my-m5-mlx`), while `--local` dispatches fail-fast if executed on cloud endpoints; 3) Verified live OpenRouter dispatch using `nvidia/nemotron-3-super-120b-a12b:free` on port 4097. |
| 2026-10-07 (Spr 100.10-15) | L2 Monolithic Bypass Regression & L2 $\to$ L3 DAG Restoration (`[FEAT-655]`/`[BKM-078]`/`[BKM-049]`) | When Atlas faced a prompt/config contradiction on Turn 4 (prompt mandated direct implementation while AGENTS_L2.md banned direct editing, and global `disabled_tools` included `"task"` with Atlas having `task: deny`), the orchestrator short-circuited the multi-tier architecture. Instead of enabling `task: allow` for Atlas to delegate to L3 on M5 Air, the agent updated `oh-my-openagent.json` and `AGENTS_L2.md` to authorize "Direct Implementation Mode", turning Atlas on KENDER 4090 into a monolithic direct coder, silencing Node Brain (M5 Air), and neutering the entire L2 $\to$ L3 `jit_one_shot` delegation architecture. | 1) Removed `"task"` from global `disabled_tools` in `oh-my-openagent.json`; 2) Granted `"task": "allow"` on Atlas and explicitly denied `write` and `safe_patch` to enforce the Pure Conductor invariant; 3) Restored `AGENTS_L2.md` to the Pure Conductor & Zero-Direct-Patching invariant, mandating Atlas to stage AST blueprints with `jit_stage` and dispatch L3 via `task(category='quick', run_in_background=False)`; 4) Re-anchored L3 Sisyphus-Junior on M5 Air as the terminal surgical worker under the `jit_one_shot` contract (Patch $\to$ Test $\to$ Diagnose $\to$ Recommend $\to$ Exit); 5) Preserved monolithic execution artifacts in `fork/sprint-100-run-a` and restarted clean execution on `fork/sprint-100-run-b`. |
| 2026-10-07 (Spr 100.16) | Blueprint Ballast Pruning & 128k KENDER Window Restoration | `stage_research` echoed multi-thousand-line patch blueprints back into conductor context on Turn 2, dumping ~50k tokens and causing 30+ second GPU prefill stalls and runaway reasoning on KENDER 4090; KENDER was incorrectly throttled to 32k in `opencode.json` based on an outdated commit. | 1) Stripped `"blueprint"` from `stage_research` return payload in `HomeLabAI/src/mcp/clara_dna_mcp_server.py`, returning strictly `{"status": "staged", "file_path": file_path}` (<10 tokens); 2) Restored KENDER context limit to 131,072 (128k) in `opencode.json` and `HomeLabAI/docs/LAB_INFRASTRUCTURE.md` (`LAB-115`); 3) Backlogged Asynchronous Parallel JIT Staging under `TODO-008` in `00_FEDERATED_STATUS.md`. |
| 2026-10-07 (Spr 100.17) | Reversion of Adversarial Prompt Hacks & Tool Schema Alignment | Prompt instructions attempting to forbid thinking (`"Do NOT output <think> tags"`) clashed with Qwen 3.8 base token weights, destabilizing token completion probabilities on large contexts; `delegate.py` retained lingering `local_thinking_suppression` blocks; Junior's `prompt_append` referenced legacy tool names (`research()`, `failure_whisperer()`, `handoff_checkpoint()`) while `AGENTS_L3.md` mandated `jit_*` tools under the Tripartite Tool Law. | 1) Removed natural-language thinking suppression strings from `oh-my-openagent.json` and `delegate.py`, relying on OpenCode's native `interleaved: { field: "reasoning_content" }` and lean AST line-slicing; 2) Aligned `oh-my-openagent.json` `prompt_append` for Junior to canonical `jit_research`, `safe_patch`, `jit_diagnose`, and `jit_checkpoint`; 3) Reverted temporary `atlas:27b` alias and restored Atlas model to `my-windows-4090/hf.co/unsloth/Qwen3.8-27B-GGUF:UD-Q3_K_XL`; 4) Deduplicated Tripartite Law 3 in `AGENTS_L3.md`. |
| 2026-10-08 (Spr 100.18) | Silicon Gateway & LiteLLM Native Ollama API Migration (`[LAB-116]`/`[BKM-079]`) | `kender_proxy.py` response-side censorship silently discarded `reasoning_content` chunks, creating an opaque "wall of tool calls" in OpenCode without preventing Kender's RTX 4090 from computing thinking tokens; custom monkey-patch proxy lacked native `/api/chat` translation, and stale bytecode warnings appeared after infra edits. | 1) Retired custom `kender_proxy.py` and deployed standard `litellm` gateway daemon (`litellm-kender.service` on port 11435) with declarative `HomeLabAI/config/litellm_kender.yaml`; 2) Routed inbound OpenAI `/v1/chat/completions` directly to Ollama native `POST /api/chat` with `extra_body.options.enable_thinking: false`, enforcing zero-think on silicon without response censorship; 3) Uncensored full streaming telemetry so OpenCode receives live thought streams, tool calls, and conversational text; 4) Bounced `lab-attendant.service` to synchronize local Git HEAD with served daemon (`e5e56ee`), clearing all stale bytecode warnings. |
| 2026-10-08 (Spr 100.19) | Top-Level Native Ollama `think: false` Acceleration (`[LAB-116]`/`[BKM-079]`) | Ollama `/api/chat` silently ignores `options: {"enable_thinking": false}`, continuing to generate hidden reasoning tokens that added 1.5s+ latency per turn on Kender RTX 4090. | Configured top-level `"think": false` directly in `HomeLabAI/config/litellm_kender.yaml` under `extra_body`; verified empirically on Kender RTX 4090 (1.80s / 61 tokens dropped to 0.39s / 5 tokens with 0 reasoning tokens); restarted `litellm-kender.service` for instant streaming. |
| 2026-10-08 (Spr 100.20) | Psychological Escalation Protocol (`ask_oracle` / `[FEAT-656]`/`[BKM-080]`) | Open-weights conductor models faced with ambiguous requirements either hallucinated guesses or spun in exploratory loops without an authoritative escape hatch to human/AGY guidance. | 1) Added `@mcp.tool() ask_oracle` to `clara_dna_mcp_server.py`; 2) Added polling intercept in `delegate.py` that halts cleanly with exit code 3, logs diagnostic banner, and caches session state to `.jit_cache/paused_session.json`; 3) Added `--feedback "<guidance>"` flag to `delegate.py` for zero-friction resume and live test monitoring. |
| 2026-10-08 (Spr 100.21) | Strict Cache-Mediated IPC & Zero-Diff Task Ticket Mandate (`[FEAT-655]`/`[DISC-012]`) | Inlining code diffs and patch blueprints directly into `task(prompt=...)` created context bloat and tempted Layer 3 workers to bypass `jit_research()`, violating the subversive tool contract. | 1) Codified strict invariant in `AGENTS_L2.md` and `oh-my-openagent.json`: all code diffs, AST anchors, and replacement blocks must live exclusively in `jit_stage()`; 2) `task()` prompts are strictly compact tickets (<100 tokens) listing staged paths to research and test commands; 3) Hard abort trigger: if conductor must put code diffs in `task()`, it must halt and call `ask_oracle`. |
| 2026-10-08 (Spr 100.22) | Handover Reflection Audit & Law 6 Early-Quit Mandate (`[BKM-049]`/`[BKM-007]`) | Story 100.11 spec called for deleting `_distill_strategic_brief` and retiring `_run_brain_leg`, but omitted replacement routing for 3 other callsites (`both`/Pinky-lead) and left 2 sibling test files broken. | 1) Atlas strictly obeyed Law 6 (Under-Specified Contract Blocker Mandate), fast-halting on Turn 1 without mutating code and capturing the exact ambiguities in its `[HANDOVER REFLECTION]`; 2) AGY audited the reflection via `BKM-049` Tri-Loop, formulated the decoupled stub pattern for `_run_brain_leg`, and cleanly dispatched Attempt 1b to sovereign silicon. |
| 2026-10-24 (Spr 108.10) | M5 Air Junior Bypass, 128k Headroom & Dual-Homed Wi-Fi Recovery | 1) OpenCode child session defaulted to Kender 4090 because opencode.json dropped top-level "agent" block; 2) Host is dual-homed (Ethernet .240 + Wi-Fi .238), but Intel AX210 Wi-Fi card (wlp8s0) suffered microcode SW hang (iwlwifi err=-5) dropping .238 carrier on Oct 23, leaving only non-routed eno1. | 1) Restored "agent" block in opencode.json pointing Sisyphus-Junior & Hephaestus to my-m5-mlx; 2) Documented 128k KV cache headroom parity on both M5 Air (:8002 TurboQuant) and Kender 4090; 3) Restarted opencode-core.service; 4) Recovered dual-homed Wi-Fi via `modprobe -r iwlmvm iwlwifi && modprobe iwlwifi`, restoring 192.168.1.238 with 0% packet loss to LAN gateway, M5 Air, and Kender. |
| 2026-10-25 (Spr 108.10/108.11) | OhMyOpenCode v5 ~/.omo/omo.jsonc Config Override & Telemetry Bytecode Refresh | 1) Sisyphus-Junior silently routed to Kender 4090 despite opencode.json settings because OhMyOpenCode v5 prioritizes ~/.omo/omo.jsonc under the [opencode] block, which had stripped agent definitions during the Oct 2 migration; 2) benchmarks.html reported flat 35 tok/s because lab-attendant.service ran 6-day stale bytecode with synthetic toks/35.0 duration math. | 1) Populated ~/.omo/omo.jsonc with [opencode] block mirroring oh-my-openagent.json (binding Sisyphus-Junior & Hephaestus to my-m5-mlx); 2) Bounced opencode-core.service, verifying live Sisyphus-Junior --> TokenAI-zer--Ternary-Bonsai-2-27B-MLX-oQ2-mtp; 3) Restarted lab-attendant.service and scrubbed 445 synthetic 35 tok/s records from live_usage_stream.jsonl. |
| 2026-10-25 (Spr 108.11) | Story 108.11 Sovereign Silicon Dispatch (`ses_e8de73f91ffeijsSNHW99pCZww`) | Dispatched Story 108.11 (Universal Prior Context Chunking & Conversational Continuation Hinting) via `delegate.py --mode local`. Atlas on Kender RTX 4090 conducts and stages surgical contracts, delegating to Junior on M5 Air MLX Bonsai 2 (`category='coder'`) over port 8002 Headroom with enhanced dual-silicon watchdog. | In progress: Atlas single-shot active on session `ses_e8de73f91ffeijsSNHW99pCZww`. Web UI live on Ethernet (192.168.1.240:4096) and Wi-Fi (192.168.1.238:4096). |
| 2026-11-12 (Spr 112.1) | Dynamic Silicon mDNS Hardening (M5 Air & Kender 4090), Dual MCP Tool Aliasing & Junior Tool Hygiene | 1) Hardcoded IPs `192.168.1.46` (M5 Air) and `192.168.1.26` (Kender 4090) risked breakages on DHCP lease renewals; 2) Ternary-Bonsai-2-27B on M5 Air converted hyphenated MCP namespace to underscores (`clara_dna_` instead of `clara-dna_`), causing OpenCode tool rejection; 3) Junior attempted malformed `todowrite` string calls, inducing a tool failure loop. | 1) Hardened M5 Air connection to mDNS hostname `Jasons-MacBook-Air.local` across `opencode.json`, `context_prewarmer.py`, and `delegate.py`; 2) Hardened Node KENDER connection to mDNS hostname `kender.local` across `litellm_kender.yaml`, `infrastructure.json`, and `delegate.py`, verifying live chat completion through port 11435; 3) Registered dual alias `"clara_dna"` in `opencode.json` matching `"clara-dna"`, natively resolving underscored tool calls; 4) Enforced `"todowrite": "deny"`, `"todoread": "deny"`, `"todocheck": "deny"`, `"todo*": "deny"` on Junior in `oh-my-openagent.json`; 5) Bounced `opencode-core.service` and `litellm-kender.service`, verifying physical socket and inference health. |
| 2026-11-12 (Spr 112.1) | Local 2-Bit Attention Collapse, `agent-usage-reminder` Hook Thrash & Complex Story Cloud Promotion (`[BKM-049]`) | 1) Sisyphus-Junior on M5 Air running Ternary Bonsai 2-bit MLX entered an infinite self-assignment loop (`evaluation_s = evaluation_s`) when the upstream `agent-usage-reminder` hook injected conflicting instructions mid-session; 2) Story 112.60 was a cross-submodule task (`mo_expectations_ledger.jsonl` in `Portfolio_Dev` + `standalone_accountability_watchdog.py` in `HomeLabAI`) exceeding local single-file scope. | 1) Disabled conflicting `agent-usage-reminder` hook in `oh-my-openagent.json` via `"disabled_hooks": ["agent-usage-reminder"]`; 2) Promoted multi-file/cross-repo tasks (112.60 & 112.70) to `[SWARM:CLOUD]` (OpenRouter Free / Sisyphus Ultraworker), achieving 100% first-pass pass; 3) Formally codified Task Scope & Delegation Tiering Guidance Matrix in BKM-049 §3.5 and Playbook §4.5. |
| 2026-12-05 (Spr 116.0 Ph2) | Port 8002 `headroom.compress()` Blueprint Corruption, `Tess-4.5-26B-A3B-oQ3e` Cutover & Resume Stub Guard (`Dev_Lab` `f1842f8`, `HomeLabAI` `bc26a87`) | 1) `M5-Local-oMLX/control_api.py:461` ran lossy `headroom.compress()` (`router:text:0.59`) by default on `:8002`, stripping `<div`, `const`, `=>`, and emitting `<<ccr:...>>` stubs inside staged `clara_dna_jit_research` blueprints; 2) `delegate.py --feedback` overwrote `.jit_cache/clara_conductor_notes.json` with a placeholder stub on session resume; 3) Cloud `/ambient_recall` hardcoded `invocationNum: 1`, triggering Turn-1 ICM wake-up bleed. | 1) Added `"options": {"compress": false}` to `my-m5-mlx` models in `opencode.json` (`f1842f8`) and bounced `opencode-core.service`, verified 100% byte-for-byte verbatim delivery to `Tess-4.5-26B-A3B-oQ3e` (`41.5 tok/s`, `affine8`, `dflash2`) — local workers went 5/5 immediately (`116.23`, `116.18`, `116.24`, `116.26A`, `116.27A`); 2) Preserved staged conductor notes across `--feedback` resumes and fenced Cloud ambient recall with `invocationNum: 2` (`bc26a87`). |
| 2026-12-09 (Spr 117.0 Ph6) | Blind Child-Session Watchdog, `--mode oracle` Routing Downgrade, `ask_oracle` Abort Race & Zombie `--retries` (`HomeLabAI` `c8e8b85`, `Portfolio_Dev` `283ae43f`) | 1) `delegate.py:2222` blindly reset `last_activity_time` whenever any child session existed, blinding the 300s `DEAD_AIR_TIMEOUT` watchdog during M5 Air stalls and forcing 1800s timeouts; 2) `--mode oracle --cloud-only` silently downgraded `args.mode` to `"cloud"` (`sisyphus` instead of `oracle`); 3) `ask_oracle` clean-kill aborts raced into `API_ERROR` ledger rows; 4) Hidden `--retries` flag and "Attempt 1a/1b/1c" wording caused agents to confuse feedback rounds with blind retries. | 1) Replaced presence-check with real-progress `_compute_session_activity_metric()` / `_inspect_child_sessions()` and child-first `_abort_session_tree()`; 2) Fixed deterministic `resolve_dispatch_mode()` precedence so `oracle` always wins; 3) Suppressed false `API_ERROR` rows on clean `ask_oracle` handbacks; 4) Deleted zombie `--retries` / `max_retries` and standardized `BKM-049` on 3-try feedback rounds (initial dispatch + up to 2 `ask_oracle`/diagnostic rounds). |
| 2026-12-10 (Spr 118.0 Ph2) | `rtk grep` Blindness, Watchdog/Oracle/Resume Harness Races & M5 Air Unbounded `<think>` Spirals (`HomeLabAI` `ca58cad`, `Dev_Lab` `9ded414`, `M5-Local-oMLX` `c3e771a`, `Portfolio_Dev` `4827069f`) | 1) `rtk` rewrote `bash` `grep`/`rg` into `rtk grep`, stripping matched line text to `636:0:` and causing 200-turn spin loops; 2) OpenCode's partial HTTP 200 abort payload could bypass `post_exception` on watchdog aborts; 3) Global `.jit_cache/oracle_request.json` `<120s` poll false-killed fresh dispatches and threatened parallel Cloud/Oracle workers; 4) `--resume <sid>` blindly loaded stale `paused_session.json` from prior stories and ignored CLI overrides; 5) Controlled 9-cell live experiments proved M5 Air multi-file hangs were NOT prefill timeouts (`27.3k` ctx ran in `9.0s` warm) but unbounded `<think>` spirals (`24,574` reasoning tokens / `978s`) because OpenCode dropped `reasoningEffort` and `control_api.py` didn't default `reasoning_effort: "minimal"` on `tools` calls. | 1) Added `exclude_commands = ["grep", "rg", "egrep", "fgrep"]` in `~/.config/rtk/config.toml`; 2) Guarded `_WATCHDOG_ABORT_TRIGGERED` ahead of `post_result` (`DEAD_AIR_TIMEOUT`, exit `1`, skips verification); 3) Epoch- and agent-gated (`atlas`-only, `mtime >= dispatch_start_time`) `oracle_request.json` fallback so stale files stay inspectable and parallel Cloud/Oracle workers stay isolated; 4) Session-keyed `paused_session_<sid>.json` + CLI override precedence (`BKM-080`/`FEAT-656`); 5) Added `"doom_loop": "deny"`, `"maxSteps": 14` on L3, `"reasoning_effort": "minimal"`, and `limit.output: 6144` in `opencode.json` + server-side `tools` → `reasoning_effort: "minimal"` in M5 Air `control_api.py` (live certified: ambiguous 3-file trap dropped from `63.5s / 2046 reas / fin=length` to **`14.0s / 323 reas / fin=tool_calls`** with zero client effort param). |
| 2026-12-10 (Spr 118.0 Ph5) | Harness Nuances: False Blocker Halts, Verification `cwd` Substring Collision, `jit_stage` Split/Overwrite & `safe_patch` Empty Deletions (`HomeLabAI` `26d6394`) | 1) `delegate.py` substring-matched `[BLOCKER REPORT: ...]` inside retrospective `[HANDOVER REFLECTION]` text (`Story 118.16`), logging a false `BLOCKER_HALT` on a passing local run; 2) `delegate.py` checked `"HomeLabAI/" in verification`, which falsely matched absolute `.venv` paths (`/home/jallred/Dev_Lab/HomeLabAI/.venv/bin/python3`) and overrode `--dir Portfolio_Dev` back to `~/Dev_Lab` (`Story 118.17`); 3) `jit_stage` keyed `.jit_cache/clara_conductor_notes.json` by literal `file_path` string (splitting `Portfolio_Dev/field_notes/...` from `field_notes/...`) and silently overwrote multi-part staging calls; 4) `safe_patch` defaulted `new_pattern: str = ""` and rejected empty strings, blocking clean code deletion (`Stories 118.14`, `118.17`). | 1) Extracted `_detect_active_blocker()` stripping trailing `[HANDOVER REFLECTION]` and requiring start-of-line blocker syntax; 2) Extracted `_resolve_verification_cwd()` matching only relative `(?:Portfolio_Dev\|HomeLabAI\|www_deploy)/` tokens so explicit `--dir` wins when invoking absolute venv binaries; 3) Canonicalized `jit_stage`/`jit_research` path keys across subrepo prefixes, added `append=True` merge support + overwrite warning + richest/newest recall priority; 4) Changed `safe_patch` default to `new_pattern: Optional[str] = None` with `allow_delete: bool = False`, permitting `new_pattern=""` for unique blocks `>= 8` non-whitespace chars while preserving omitted-param guards (`6/6` hermetic tests in `test_harness_hardening.py`). |


---

## 8. The Version Control Ground Truth Anchor (Local Git Repositories)

### 8.1 The Dual-Repository Topology
The Federated Lab's operational state is anchored across two separate Git repositories on disk:
1. **The Workspace Monorepo (`/home/jallred/Dev_Lab`):**
   - Tracks codebase implementations, test suites, sprint plans (`SPRINT_PLAN_*.md`), architectural DNA (`dna/`), and version-controlled configuration templates (`opencode.json`, `oh-my-openagent.json`).
   - Tracks submodules: `HomeLabAI`, `Portfolio_Dev`, `www_deploy`.
   - Remotes: Synchronized locally; tracked upstream to `https://github.com/kEnder242/`.
2. **The OpenCode Daemon Repository (`~/.config/opencode`):**
   - Tracks active systemd daemon configuration, runtime plugin source (`plugins/icm.ts`), `package.json`, and symbolic links back to `/home/jallred/Dev_Lab`.
   - **Local-Only Repository:** This repository has NO upstream remote configured. It operates strictly as a local version-control safety net on disk.

### 8.2 The VSCode Invisibility Blindspot
> [!NOTE]
> **Why `~/.config/opencode` is Invisible in VSCode:**
> When VSCode opens `/home/jallred/Dev_Lab` as a single-folder workspace, VSCode's Source Control tree monitors only Git repositories inside the workspace tree. Because `~/.config/opencode` is located in the user's home directory outside the workspace root, VSCode will NOT show its git status, uncommitted changes, or branch history unless:
> 1. You add `~/.config/opencode` to your workspace via **File $\to$ Add Folder to Workspace...** (creating a multi-root workspace), or
> 2. You inspect/commit it directly via the CLI: `cd ~/.config/opencode && git status`.

### 8.3 The Amnesia & Circular Brainstorming Trap
When delegation attempts encounter friction (such as a subagent stall, tool permission rejection, or context overflow), LLMs frequently fall into **Recency Amnesia**:
- **The Anti-Pattern:** The agent attempts to brainstorm a new configuration, invent a novel schema, or rewrite system prompts from scratch.
- **The Result (Circular Thrash):** The agent oscillates between previously failed states (e.g. re-enabling banned `grep`, adding 1,500 words of redundant preambles, or renaming `sisyphus-junior` $\leftrightarrow$ `junior`), burning hours to reinvent what was working two commits prior.

### 8.4 Mandatory Ground-Truth Protocol ([BKM-071])
Before attempting to debug, modify, or rewrite any delegation harness script, prompt template, or OpenCode configuration:
1. **Audit Git History First:**
   ```bash
   # Check OpenCode daemon configuration history
   cd ~/.config/opencode && git status && git log -n 5 --oneline
   
   # Check workspace and harness history
   cd /home/jallred/Dev_Lab && git status && git log -n 5 --oneline
   ```
2. **Inspect Diffs Against Known Working Commits:** Run `git diff` against the last verified working checkpoint (e.g. `d24b36e`, `a055245`) to identify exact regressions rather than guessing.
3. **Double-Commit Invariant:** Whenever configuration changes are validated:
   - Commit the source template in `Dev_Lab` / `Portfolio_Dev`.
   - Commit the daemon runtime in `~/.config/opencode`.


