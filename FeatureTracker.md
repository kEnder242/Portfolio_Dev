# Feature Tracker: The DNA Association Matrix
**Role: [FEAT] Technical Capabilities | [VIBE] Persona & Style**

# Philosophy

**Features as "The Bones"**: Prototyping is fluid, but established system capabilities must be frozen as features with unique Feature IDs in [FeatureTracker.md](https://github.com/kEnder242/Portfolio_Dev/blob/main/FeatureTracker.md). These features form the rigid, skeletal bones of the codebase.

**AI Grounding via Token Anchors**: During iterative refactoring or bug fixes, AI co-pilots are prone to context drift and accidental deletion of logic. To prevent this, we reference Feature IDs directly in prompts and code comments. This leverages the model's self-attention, anchoring the AI to our documented structural constraints and preserving the codebase's integrity.

---

## [FEAT-030] Unity Pattern (Multi-LoRA Residency) [SCAR #5]
**Status:** ACTIVE
**Code:** [src/start_vllm.sh](https://github.com/kEnder242/HomeLabAI/blob/main/src/start_vllm.sh#L3) — Unity Pattern (Multi-LoRA Residency) [SCAR #5].
**Logic:** Run all concurrent local nodes (Pinky, Shadow Brain, Lab Actor) on a shared **Unified 3B Base Model** footprint. 
**Rationale:** To maximize VRAM efficiency on the 11GB 2080 Ti. By sharing the base weights, we only pay the VRAM penalty once, while switching "personalities" through low-overhead LoRA adapters.
**SCAR #5:** Windows Isolation. Windows (Node 'Brain') remains Sovereign and decoupled from Linux model sync.
**Mechanism:** vLLM 0.16.0 with `--enable-lora` support for dynamic adapter switching.

## [FEAT-154] Environmental Awareness Node (The Lab Actor)
**Status:** ACTIVE (UNITY-ALIGNED)
**Code:** [src/debug/manual_vllm_igniter.sh](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/manual_vllm_igniter.sh#L14) — Environmental Awareness Node (The Lab Actor).
**Logic:** The "Lab" is a first-class LLM resident running on the **Unified 3B Base**.
**Rationale:** To maintain [FEAT-030] Unity compliance. The Lab Actor shares the same VRAM footprint as Pinky and the Shadow Brain, ensuring zero additional memory overhead.
**Mechanism:** A specialized, low-latency LoRA adapter (`lab_sentinel_v1`) that transforms the 3B base into a situational auditor. It "hears" user input + hardware telemetry and outputs high-level coordination hints (e.g. `[EXIT_LIKELY]`, `[STRATEGIC]`) to the other nodes.

## [FEAT-155] Sovereign Ultra Sovereignty (Qwen 27B)
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L565) — Sovereign Ultra Sovereignty (Qwen 27B).
**Logic:** High-fidelity reasoning on **KENDER** (4090) using the Claude-distilled Qwen 27B model.
**Rationale:** 8B models lack the "Logic Glue" for high-fidelity synthesis. 27B distilled model maintains complex reasoning chains and high instructional adherence.
**Rule:** Unified residency. This model handles BOTH strategic chat and nightly synthesis tasks to maintain logic continuity. No active swapping required during sessions.

## [FEAT-039] [DEFEATURED] Banter Decay (Adaptive Reflex)
**Status:** DEFEATURED (Feb 2026)
**Code:** *none found (documented only)*
**Reason:** Replaced by [FEAT-152] (Metabolism of Presence). Frequency-based idling was too system-noisy.

## [FEAT-054] [DEFEATURED] Banter Decay Test
**Status:** DEFEATURED (Feb 2026)
**Code:** *none found (documented only)*
**Reason:** Simulation for frequency decay is obsolete.

## [FEAT-047] [DEFEATURED] Reflex Tics
**Status:** DEFEATURED (Feb 2026)
**Code:** *none found (documented only)*
**Reason:** Replaced by Mode-Aware Grounding in [FEAT-152].

## [FEAT-068] [DEFEATURED] Persona-Locked Dispatch (The Iron Gate)
**Status:** DEFEATURED (Feb 2026)
**Code:** *none found (documented only)*
**Reason:** Rigid isolation prevented the "Collaborative Turn" required for emergent thought. Replaced by [FEAT-153].

## [FEAT-033] [DEFEATURED] Iron Gate (Persona Isolation)
**Status:** DEFEATURED (Feb 2026)
**Code:** *none found (documented only)*
**Reason:** isolation prevented collaborative synthesis. Replaced by [FEAT-153].

## [FEAT-028] Strategic Ping (Generation Probe)
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L830) — Strategic Ping (Generation Probe).
**Logic:** Functional Logic Verification verifying the *Mind* is alive (not just the process).
**Mechanism:** Single-token generation probe in `acme_lab.py` to trigger Brain-to-Shadow failover.

## [FEAT-023] The Stoic Strategist (Identity Anchor)
**Status:** ACTIVE (RE-GROUNDED)
**Code:** [field_notes/evaluate_rag.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/evaluate_rag.py#L160) — The Stoic Strategist (Identity Anchor).
**Logic:** Brain is the "Stoic Reasoner" (Opus Distillation); Pinky is the "Intuitive Foil" (AYPWIP literalism). 
**Verification:** `src/debug/test_persona_bugs.py`.

## [FEAT-036] VRAM Guard (Conscious Attendant) [SCAR #1]
**Status:** ACTIVE
**Code:** [src/v5/ignition/manager.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/ignition/manager.py#L324) — VRAM Guard (Conscious Attendant) [SCAR #1].
**Logic:** A "Deep Sleep" protocol that stubs the Brain/Pinky nodes if VRAM pressure exceeds critical thresholds (95%) or engines fail to load.
**SCAR #1:** Feb 20 "Aggressive Healing" collision during 550 driver install. Resolved via [FEAT-138].
**Mechanism:** `vram_watchdog_loop` in `lab_attendant.py`.
**Verification:** `src/test_vram_guard.py`.

## [FEAT-037] Hierarchical Mind (The Architect)
**Status:** ACTIVE (Dormant)
**Code:** [src/nodes/lab_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/lab_node.py#L62) — Hierarchical Mind (The Architect).
**Logic:** A specialized node (`architect_node.py`) capable of generating BKMs and building semantic maps of the archive.
**Mechanism:** `generate_bkm` and `build_semantic_map` tools.
**Note:** Code exists but active utilization in the loop is currently low.

## [FEAT-038] Nightly Recruiter
**Status:** ACTIVE
**Code:** [src/test_recruiter.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/test_recruiter.py#L4) — Nightly Recruiter.
**Logic:** An automated logic path that matches the CV summary against cached job descriptions or recruiter queries.
**Verification:** `src/test_recruiter.py` (Verify existence).

## [FEAT-053] Contextual Tics
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L418) — Contextual Tics.
**Logic:** Updates `monitor_task_with_tics` to provide Brain-health-specific feedback (e.g., "Resonating weights", "Sovereign unreachable") during long reasoning tasks.

## [FEAT-055] Manual Task Trigger (Fast Alarm)
**Status:** ACTIVE
**Code:** [src/debug/trigger_mute.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/trigger_mute.py#L6) — Manual Task Trigger (Fast Alarm).
**Logic:** Adds `--trigger-task` flag to `acme_lab.py` to allow immediate execution of scheduled jobs (Recruiter/Architect) for debugging.

## [FEAT-066] The "Temporal Moat" (Context Aging)
**Status:** ACTIVE (TRANSFORMING)
**Code:** [src/debug/test_banter_decay.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_banter_decay.py#L21) — The "Temporal Moat" (Context Aging).
**Logic:** Dynamically shifts Pinky's cognitive mode and polling interval (`reflex_ttl`) based on session interaction density.
**Rationale:** Simple frequency decay was too system-noisy. Mode-based scaling allows Pinky to remain a constant presence while shifting focus between "Collaborative Frame" (High Activity) and "Literal Grounding" (Idle).
**Modes:**
1.  **High-Activity (Collaborative):** Pinky frames and pre-fills Brain's strategic derivations.
2.  **Idle (Literal Grounding):** Pinky focuses on literal hardware vitals and AYPWIP-style "I think so Brain, but..." absurdity.
**Mechanism:** Hub state variable `metabolism` influencing node system prompts via situational hint injection, while scaling `reflex_ttl` from 1s to 6s.

## [FEAT-067] Diamond Dreaming (Subconscious Consolidation)
**Status:** ACTIVE
**Code:** [src/nodes/brain_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/brain_node.py#L6) — Diamond Dreaming (Subconscious Consolidation).
**Logic:** A background process (`dream_cycle.py`) that periodically synthesizes chaotic interaction logs into high-density "Diamond Wisdom" paragraphs.
**Mechanism:** Employs a cross-host fallback (Windows 4090 -> Local 2080 Ti) to ensure memory evolution even during partial outages.

## [FEAT-069] Hardware-Aware Adaptive Runtime (Resilience Ladder) [SCAR #2]
**Status:** ACTIVE
**Code:** [field_notes/jellyfin_autotune.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/jellyfin_autotune.py#L4) — Hardware-Aware Adaptive Runtime (Resilience Ladder) [SCAR #2].
**Logic:** Automatically "Downshifts" or suspends reasoning engines based on real-time NVML telemetry to maintain Lab availability during hardware multi-tenancy.
**SCAR #2:** Feb 13 "333MiB Wall" / Turing BF16 initialization deadlock.
**Mechanism:**
1.  **Tier 1 (Primary)**: Standard Ollama using **Unified Base (Llama-3.2-3B)**. 
2.  **Tier 2 (Downshift)**: Transition to **Llama-3.2-1B** or **TinyLlama** when moderate GPU pressure is detected (>8GB VRAM used by external apps).
3.  **Tier 3 (Hibernation)**: Full SIGTERM of AI engines during critical GPU pressure (e.g., 4K Gaming). 
4.  **Preservation**: Session context is preserved in the Hub's `recent_interactions` list, allowing for a "Warm Start" once resources are freed.
**Verification:** `src/debug/test_downshift_protocol.py`.

## [FEAT-070] Hallucination Shunting
**Status:** ACTIVE
**Code:** [src/infra/cognitive_audit.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/cognitive_audit.py#L24) — Hallucination Shunting.
**Logic:** If a reasoning node attempts to use an unknown or hallucinated tool, the orchestrator intercepts the error and shunts it back to the Pinky Gateway for characterful recovery and user feedback.

## [FEAT-064] Static Site Synthesis & Public Airlock Invariant (build_site.py)
**Status:** ACTIVE
**Tags:** `#airlock`, `#build_site`, `#www_deploy`, `#hash_parity`, `#anti_fake_fixes`, `[FEAT-461]`, `[FEAT-528]`, `[FEAT-549]`
**Code:** [field_notes/build_site.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/build_site.py#L1) — Static Site Synthesis & Public Airlock Invariant.
**Logic:**
1. **The Airlock Derivative Invariant:** `www_deploy` is an air-gapped, compiled public mirror and cache. It is NEVER the primary source of truth for application logic, scripts, or styles. Direct edits or manual patches to `www_deploy` are strictly classified as "Fake Fixes" because any subsequent build sweep will wipe or diverge from them.
2. **Canonical Source Residency:** All frontend application code, UI styling, and logic live exclusively in `Portfolio_Dev/field_notes/` (e.g., `benchmarks.js`, `benchmarks.html`, `style.css`, `script.js`).
3. **Internal vs Public Segregation:**
   - **Public Airlock Pages (`www.jason-lab.dev`):** `index.html`, `stories.html`, `protocols.html`, `research.html`, and sanitized `public_benchmarks.html`. Only public assets are deployed to `www_deploy`.
   - **Internal Mission Control Pages (`notes.jason-lab.dev`):** `benchmarks.html`, `features.html`, `intercom.html`, `status.html`, `files.html`. These are served directly from live source on port 9001 and are NEVER mixed into `www_deploy`.
4. **Automated Synthesis Pipeline (`build_site.py`):**
   - Compiles dynamic markdown schemas (`research.html`, `protocols.html`, `features.html`, `dna_forge.html`, `wisdom.html`, `timeline.html`).
   - Calculates MD5 cache-busting hashes for all `SOURCE_FILES` (`style.css`, `script.js`, `benchmarks.js`, `intercom_v2.js`, etc.) and injects `?v=<hash>` into all HTML asset references.
   - Generates Git anchor telemetry (`git_anchor.json`).
   - Enforces byte-level parity via `deploy_to_airlock()`, synchronizing root assets whenever destination is missing, mtime is newer, or content hash differs (`get_hash(src) != get_hash(dst)`).
5. **Agent Working Rule:** When addressing any UI issue, agents must edit `Portfolio_Dev/field_notes/` first, then run `python3 Portfolio_Dev/field_notes/build_site.py` to synthesize public assets. Direct edits to `www_deploy` are rejected in code review.
**Mechanism:** Runs `python3 field_notes/build_site.py` to trigger versioned cache-busting, dynamic markdown compilation, and airlock synchronization.

## [FEAT-065] Cross-Platform Synchronization
**Status:** ACTIVE
**Code:** [src/infra/delegate_retrospective.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/delegate_retrospective.py#L4) — Cross-Platform Synchronization.
**Logic:** Shell-based synchronization (`sync_to_linux.sh`, `sync_to_windows.sh`) using `rsync` and Google Drive mounts to maintain code parity across the hybrid lab.

## [FEAT-062] Protocol Handshake (Version Sync)
**Status:** ACTIVE (Passive)
**Code:** [release.sh](https://github.com/kEnder242/HomeLabAI/blob/main/release.sh#L24) — Protocol Handshake (Version Sync).
**Logic:** CLI and Web clients send a `handshake` packet with their local `VERSION` string upon connection. 
**Mechanism:** Orchestrator logs the client version and responds with its own server-side `VERSION` in the initial `status` broadcast.

## [FEAT-063] Cache-Busting Deployment
**Status:** ACTIVE
**Code:** [src/tests/test_live_audio_memory_benchmark.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_live_audio_memory_benchmark.py#L7) — Cache-Busting Deployment.
**Logic:** Uses query-string versioning (e.g., `script.js?v=fc6916a8`) in `intercom.html` to force browsers and Cloudflare to bypass stale caches during infrastructure updates.

## [FEAT-058] Strategic Console Routing
**Status:** ACTIVE
**Code:** [field_notes/tests/routing_test.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/tests/routing_test.html#L1) — Strategic Console Routing.
**Logic:** Intercom UI (`intercom_v2.js`) distinguishes between "TRUE Brain" messages and "Brain (Shadow)" predictions.
**Mechanism:** Shadow predictions and true insights route to the Brain's Insight panel, while triage/banter stays in Pinky's console.
**Verification:** `field_notes/tests/routing_test.html`.

## [FEAT-059] Real-Time PCM Audio Streaming
**Status:** ACTIVE
**Code:** [src/tests/test_live_audio_memory_benchmark.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_live_audio_memory_benchmark.py#L3) — Real-Time PCM Audio Streaming.
**Logic:** Browser-based voice capture downsamples audio to 16kHz mono and converts to Signed Int16 PCM before WebSocket streaming.
**Verification:** `src/debug/test_web_binary.py`.

## [FEAT-076] Sovereign Response Verification
**Status:** ACTIVE
**Code:** [src/infra/cognitive_audit.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/cognitive_audit.py#L13) — Sovereign Response Verification.
**Logic:** A multi-layered test suite that verifies the Brain's reasoning capacity and its primary-to-fallback lifecycle.
**Verification:** 
- `src/debug/test_pi_flow.py`: Verifies end-to-end technical accuracy and bicameral delegation.
- `src/test_lab_integration.py`: Verifies node-to-orchestrator connectivity and life-cycle management.

## [FEAT-077] Fidelity Gate (Quality Gate)
**Status:** ACTIVE
**Code:** [src/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/cognitive_hub.py#L3) — Fidelity Gate (Quality Gate).
**Logic:** Intercepts "Thin" or empty reasoning responses and triggers autonomous retries or strategic pivots.
**Rationale:** To prevent high-latency models from providing low-fidelity or hallucinated "short" answers.
**Mechanism:** `CognitiveHub` word-count check and [BKM-015.1] bypass for technical constants.

## [FEAT-075] Content Immutability (The 18-Year Lock)
**Status:** ACTIVE (Mandate)
**Code:** [src/infra/delegate_retrospective.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/delegate_retrospective.py#L6) — Content Immutability (The 18-Year Lock).
**Logic:** Explicitly protects technical narrative assets (e.g., `stories.html`) from LLM-driven "summarization" or truncation.
**Rule:** Structural UI updates (CSS/JS/Sidebar) are allowed, but paragraph-level content must remain 100% word-faithful to the original 18-year engineering history.
**Verification:** Manual `diff` and word-count checks during UI refactors.

## [FEAT-060] Multi-Pane Workspace (EasyMDE)
**Status:** ACTIVE
**Code:** [src/test_draft_agency.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/test_draft_agency.py#L1) — Multi-Pane Workspace (EasyMDE).
**Logic:** Integrated Markdown editor with live WebSocket save/load and resizable split-pane layout.
**Verification:** `src/test_draft_agency.py`.

## [FEAT-056] MIB Memory Wipe (Neuralyzer)
**Status:** ACTIVE
**Code:** [src/tests/test_live_audio_memory_benchmark.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_live_audio_memory_benchmark.py#L3) — MIB Memory Wipe (Neuralyzer).
**Logic:** Allows user to manually clear the interaction context using trigger phrases like "Look at the light" or "Neuralyzer".
**Mechanism:** Resets `self.recent_interactions` in `acme_lab.py`.
**Verification:** `src/debug/test_mib_wipe.py`.

## [FEAT-057] Deep Context (Amnesia Removal)
**Status:** ACTIVE
**Code:** [src/debug/harness_brain.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/harness_brain.py#L13) — Deep Context (Amnesia Removal).
**Logic:** Removed amnesic slicing (`[-3:]`) and increased interaction cap from 10 to 50, providing Pinky with deep mid-term memory.
**Verification:** `src/debug/test_mib_wipe.py`.

## [FEAT-043] Dead-Man's Switch
**Status:** ACTIVE
**Code:** [field_notes/assets/marked.min.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/assets/marked.min.js#L65) — Dead-Man's Switch.
**Logic:** Triggers a `CRITICAL` alert to `pager_activity.json` if the Lab port 8765 is unresponsive for more than 5 minutes, signaling unrecoverable failure.

## [FEAT-048] Monitor Task with Tics
**Status:** ACTIVE
**Code:** [src/debug/monitor_wall.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/monitor_wall.py#L16) — Monitor Task with Tics.
**Logic:** Sends periodic "Thinking..." updates to the user during long-running Brain reasoning tasks to provide progress feedback.

## [FEAT-049] Scheduled Tasks (Alarm Clock)
**Status:** ACTIVE
**Code:** [src/forge/serial_harvest_v2.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/serial_harvest_v2.py#L9) — Scheduled Tasks (Alarm Clock).
**Logic:** Background loop that triggers automated jobs: Nightly Recruiter (02:00 AM) and Hierarchy Refactor (03:00 AM).

## [FEAT-050] Strategic Vibe Check on Save
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1704) — Strategic Vibe Check on Save.
**Logic:** Automatically triggers a Brain-level validation of technical logic and architectural advice whenever a file is saved in the workspace.

## [FEAT-031] Logger Isolation (The Montana Fix)
**Status:** ACTIVE
**Code:** [src/nodes/pinky_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/pinky_node.py#L4) — Logger Isolation (The Montana Fix).
**Logic:** Hardens the Lab against stdout/stderr hijacking by asynchronous libraries.
**Mechanism:** 
1.  **Redirection**: Routes `acme_lab.py` and `loader.py` logging to `sys.stderr`.
2.  **Reclamation**: Employs `reclaim_logger()` to strip global handlers after heavy imports (NeMo, ChromaDB).
**Verification:** `src/debug/test_forensic_logging.py`.

## [FEAT-133] Staged Resident Ignition (Sequencing)
**Status:** ACTIVE
**Code:** [field_notes/sanitize_achievements.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/sanitize_achievements.py#L6) — Staged Resident Ignition (Sequencing).
**Logic**: Prevents initialization deadlocks and VRAM spikes by serializing the boot sequence of inference nodes.
**Mechanism**:
1.  **Serialization**: The orchestrator loads nodes sequentially: `archive` -> `pinky` -> `brain`.
2.  **Staggered Sleep**: Enforces a mandatory 2-second delay between node starts to allow the event loop and memory buffers to stabilize.
**Verification**: `src/test_liveliness.py` (Verify sequential ready states).

## [FEAT-032] Strategic Sentinel (Amygdala Filter)
**Status:** ACTIVE
**Code:** [src/nodes/thought_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/thought_node.py#L6) — Strategic Sentinel (Amygdala Filter).
**Logic:** Dual-gated input filter. Voice mode uses keyword sentinel (strat_keys); Typing mode uses 1B model (stubbed) to prevent casual clutter.
**Mechanism:** `self.mic_active` toggle in `acme_lab.py`.

## [FEAT-034] Barge-In Logic (Interrupts)
**Status:** ACTIVE
**Code:** [src/tests/test_routing_logic.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_routing_logic.py#L2) — Barge-In Logic (Interrupts).
**Logic:** Allows user to cancel long reasoning cycles using voice interrupt keys ("wait", "stop", "hold on", "shut up").
**Mechanism:** `ear_poller` loop in `acme_lab.py`.

## [FEAT-035] Zombie Port Recovery
**Status:** ACTIVE
**Code:** [src/lab_attendant.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/lab_attendant.py#L1) — Zombie Port Recovery.
**Logic:** The Lab Attendant monitors port 8765. If the process is alive but the port is unresponsive for 3 intervals, it triggers an autonomous engine swap.
**Mechanism:** `vram_watchdog_loop` in `lab_attendant.py`.

## [FEAT-029] Absolute Zero Hardware Purification
**Status:** ARCHIVED (Feb 19 BKM)
**Code:** [field_notes/jellyfin_autotune.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/jellyfin_autotune.py#L4) — Absolute Zero Hardware Purification.
**Logic:** To break circular dependency deadlocks during driver installation, the system purges all GPU-polling services and physically erases module files (`.ko.zst`) to secure a 100% vacant hardware window.
**Mechanism:** `SESSION_BKM_FEB_19.md`.

## [FEAT-027] Iron Partition (Identity Separation)
**Status:** ACTIVE
**Code:** [src/infra/atomic_io.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/atomic_io.py#L15) — Iron Partition (Identity Separation).
**Logic:** Server-side identity gating that ensures session artifacts and short-term context are strictly re-initialized during context switches.
**Rationale:** Prevents "Cross-Session Pollution" and ensures the Lab foyer remains a clean slate for new users.

## [FEAT-071] Internal Debate (Offline Collaboration)
**Status:** ACTIVE
**Code:** [src/internal_debate.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/internal_debate.py#L7) — Internal Debate (Offline Collaboration).
**Logic:** Logic allowing nodes to exchange 3-5 turns of dialogue on a specific topic without user input. 
**Mechanism:** `InternalDebate` class in `src/internal_debate.py`.

## [FEAT-072] Morning Briefing
**Status:** ACTIVE
**Code:** [src/tests/test_memory_architecture.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_memory_architecture.py#L8) — Morning Briefing.
**Logic:** Pinky summarizes the "Nightly Dialogue" or "Dream Synthesis" upon the user's first connection of the day.

## [FEAT-073] Insight Pruning (Curated Redaction)
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L381) — Insight Pruning (Curated Redaction).
**Logic:** A surgical tool in the Archive Node (`prune_insights`) that allows for pattern-based trimming of note summaries within a date range.
**Constraint:** Follows the "trim, don't rewrite" mandate, using regex to replace specific strings (like last names) while preserving technical context.

## [FEAT-080] Dynamic Model Fluidity
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L218) — Dynamic Model Fluidity.
**Logic:** Dynamically selects the best available model on a host by querying `/api/tags`.
**Mechanism:** `_resolve_best_model` in `loader.py` matches host capabilities against a prioritized preference list.

## [FEAT-081] Hemispheric Decoupling
**Status:** ACTIVE
**Code:** [src/legacy_deepagent/original_audio_server.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/legacy_deepagent/original_audio_server.py#L23) — Hemispheric Decoupling.
**Logic:** Allows Brain and Pinky to use host-appropriate models independently.
**Mechanism:** `lab_attendant.py` sets `BRAIN_MODEL` and `PINKY_MODEL` environment variables based on host affinity (KENDER vs Local).

## [FEAT-082] Neural Priming
**Status:** ACTIVE
**Code:** [src/debug/test_kender_restore.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_kender_restore.py#L13) — Neural Priming.
**Logic:** Proactively loads the selected model into VRAM upon WebSocket connection.
**Mechanism:** Triggers an immediate `check_brain_health` probe with `num_predict: 1` in `acme_lab.py` during the handshake.

## [FEAT-083] Smaller Sovereign (8B Priority)
**Status:** ACTIVE
**Code:** [src/test_liger.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/test_liger.py#L21) — Smaller Sovereign (8B Priority).
**Logic:** Prioritizes 8B class models (Llama 3.1) over large models (Mixtral) to guarantee <10s load times.
**Verification:** Forensic logs confirm `llama3.1:8b` selection on KENDER despite LARGE tier request.

## [FEAT-084] Neural Persistence (Resolution Cache)
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L796) — Neural Persistence (Resolution Cache).
**Logic:** Caches the resolved engine/model mapping for 60 seconds to eliminate per-query network overhead.
**Mechanism:** `_engine_cache` in `loader.py` with automatic invalidation on request failure.

## [FEAT-085] Intelligent Keep-Alive
**Status:** ACTIVE
**Code:** [src/debug/test_frontend_5x5.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_frontend_5x5.py#L26) — Intelligent Keep-Alive.
**Logic:** Proactively primes the Brain every 2 minutes only while a client is connected.
**Mechanism:** Conditional generation probes in `acme_lab.py` ensure the model remains resident in VRAM during active sessions.

## [FEAT-086] Tiered Brain Response (Preamble)
**Status:** ACTIVE
**Code:** [src/infra/cognitive_audit.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/cognitive_audit.py#L13) — Tiered Brain Response (Preamble).
**Logic:** Provides sub-second feedback for deep strategic tasks by broadcasting an immediate "Thinking..." message.
**Mechanism:** Hardcoded async broadcast in `acme_lab.py` triggered before shunting to the reasoning node.

## [FEAT-087] Intelligent Handshake Priming
**Status:** ACTIVE
**Code:** [release.sh](https://github.com/kEnder242/HomeLabAI/blob/main/release.sh#L34) — Intelligent Handshake Priming.
**Logic:** Forces VRAM residency of the primary model upon first connection.
**Mechanism:** High-priority generation probe (`force=True`) inside the `handshake` packet handler in `acme_lab.py`.

## [FEAT-088] Semantic Career Recall
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L879) — Semantic Career Recall.
**Logic:** The "Receptionist" intent detection that triggers RAG. The fundamental ability to query 18 years of technical history via natural language based on semantic intent rather than rigid regex.
**Mechanism:** Vector search via ArchiveNode bridging the local JSON logs to the reasoning nodes. Uses the Lab Node's Intent (RECALL) as the sole authority.
**Refactor Strategy:** Expand to improve multi-year "Neighborhood" search depth, allowing the system to automatically retrieve context for preceding years to ensure narrative continuity.

## [FEAT-089] Zero Trust Guest Expansion
**Status:** ACTIVE
**Code:** [field_notes/intercom_v2.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/intercom_v2.js#L20) — Zero Trust Guest Expansion.
**Logic:** Securely allows authorized third-party recruiters (e.g., from `intel.com`) to access the technical lobby.
**Mechanism:** Cloudflare Access Policy updates for `notes.jason-lab.dev` and `monitor.jason-lab.dev` (with all Foyer traffic riding same-origin `notes.jason-lab.dev/attendant/`).

## [FEAT-090] Non-Blocking Parallel Dispatch
**Status:** ACTIVE (HYBRID)
**Code:** [src/tests/test_delegate_canary.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_delegate_canary.py#L4) — Non-Blocking Parallel Dispatch.
**Logic:** Stream components individually to the UI for "Live Feedback" [VIBE-002], but bundle them in the `conversations.log` for unified turn history.
**Mechanism:** Node responses are broadcast to the user as they finish using `asyncio.as_completed` (or parallel handlers), allowing Pinky's fast replies to appear instantly while Brain calculates.

## [FEAT-091] Tiered Thinking (Shallow Mode)
**Status:** ACTIVE
**Code:** [src/internal_debate.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/internal_debate.py#L47) — Tiered Thinking (Shallow Mode).
**Logic:** Dynamically selects reasoning depth based on intent and direct address.
**Mechanism:** `shallow_think` tool in Brain node uses a laconic system prompt and low token cap for greetings and quips, while `deep_think` handles strategic complexity.

## [FEAT-092] Persona De-personalization (Cognitive Firewall)
**Status:** ACTIVE
**Code:** [src/train/distill_training_data.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/train/distill_training_data.py#L27) — Persona De-personalization (Cognitive Firewall).
**Logic:** Explicitly separates user-narrative (Portfolio) from agent-logic (HomeLabAI) to prevent identity bleed.
**Mechanism:** Refactored system prompts and taxonomy to remove specific professional history anchors (e.g., "18 years", "Silicon Validation") from core cognitive profiles.

## [FEAT-093] Dynamic Environment Portability
**Status:** ACTIVE
**Code:** [src/debug/test_federated_failover.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_federated_failover.py#L10) — Dynamic Environment Portability.
**Logic:** Ensures the Lab is not hardcoded to a specific network or hardware set.
**Mechanism:** Dynamic IP resolution (`resolve_ip`) and configuration-driven node affinity (`infrastructure.json`) allowing deployment outside the primary lab.

## [FEAT-094] Lively Room Banter (Handover Fillers)
**Status:** ACTIVE
**Code:** [src/train/distill_training_data.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/train/distill_training_data.py#L24) — Lively Room Banter (Handover Fillers).
**Logic:** Improves perceived responsiveness by having the Gateway (Pinky) provide filler acknowledgments during strategic handovers.
**Mechanism:** Async broadcast of characterful quips (e.g., "Hmm...") immediately after shunting tasks to the Brain.

## [FEAT-105] Multi-Agent Simulation (MAS)
**Status:** ACTIVE
**Code:** [src/debug/atomic_patcher.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/atomic_patcher.py#L56) — Multi-Agent Simulation (MAS).
**Logic:** Treat the Lab as a collaborative session between nodes that coordinate answers in real-time.
**Mechanism:** Combined with [FEAT-094] and [FEAT-108] to simulate inter-agent coordination rather than a linear API flow.

## [FEAT-106] Async Coordination Engine
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L673) — Async Coordination Engine.
**Logic:** Enables Pinky to provide "Thinking Fillers" while the Brain's reasoning cycle is in-flight.
**Mechanism:** Refactored `process_query` to allow asynchronous interjections during the parallel dispatch window.

## [FEAT-108] Inter-Agent Handover Signal
**Status:** ACTIVE
**Code:** [src/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/cognitive_hub.py#L9) — Inter-Agent Handover Signal.
**Logic:** Immediate low-latency trigger from Hub to Brain upon strategic intent detection.
**Mechanism:** Dedicated trigger packet sent to Brain node to initiate a `shallow_quip` while Pinky generates fillers.

## [FEAT-107] System-Agnostic IPC
**Status:** ACTIVE
**Code:** [src/infra/setup_sysrq_earlyoom.sh](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/setup_sysrq_earlyoom.sh#L65) — System-Agnostic IPC.
**Logic:** Decouples the Lab from hardcoded hostnames or network paths.
**Mechanism:** Generalizing KENDER/localhost resolution via `infrastructure.json` and dynamic DNS fallbacks.

## [FEAT-095] Search Indexing Pipeline (v2.1)
**Status:** ACTIVE
**Code:** [src/debug/simulate_moe_pipeline.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/simulate_moe_pipeline.py#L4) — Search Indexing Pipeline (v2.1).
**Logic:** Automated generation of a flattened keyword-to-ID mapping for lightning-fast static search.
**Mechanism:** `scan_pinky.py` processes raw notes to produce `search_index.json`.

## [FEAT-096] Blue Tree ASCII Navigation (v7.0)
**Status:** ACTIVE
**Code:** [field_notes/timeline.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/timeline.html#L1) — Blue Tree ASCII Navigation (v7.0).
**Logic:** A hierarchical, indented directory navigation UI that mimics a terminal-based system administrator experience.
**Mechanism:** Recursive DOM generation in `timeline.html` based on yearly JSON aggregates.

## [FEAT-097] Dynamic Typewriter Rendering
**Status:** ACTIVE
**Code:** [field_notes/intercom_v2.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/intercom_v2.js#L1) — Dynamic Typewriter Rendering.
**Logic:** Simulates a "Live AI" feel by rendering text character-by-character inside the tree structure.
**Mechanism:** Custom JavaScript interval loop in `timeline.html` and `intercom_v2.js`.

## [FEAT-098] RAPL-Sim Custom Exporter (v3.0)
**Status:** ACTIVE
**Code:** [monitor/rapl_sim/app.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/monitor/rapl_sim/app.py#L3) — RAPL-Sim Custom Exporter (v3.0).
**Logic:** Translates real hardware telemetry (thermal zones) into simulated power metrics for validation logic testing.
**Mechanism:** Python web server (`monitor/rapl_sim/app.py`) utilizing the `prometheus_client` library.

## [FEAT-099] Grafana Provisioning as Code
**Status:** ACTIVE
**Code:** [field_notes/bench_models.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/bench_models.py#L360) — Grafana Provisioning as Code.
**Logic:** Ensures dashboards are reproducible and version-controlled by defining them in JSON/YAML.
**Mechanism:** Docker volume mounts mapping `./grafana/provisioning` to the Grafana container.

## [FEAT-100] Librarian Heuristic File Classification
**Status:** ACTIVE
**Code:** [field_notes/scan_librarian.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/scan_librarian.py#L1) — Librarian Heuristic File Classification.
**Logic:** Distinguishes between daily logs, reference documents, and strategic summaries using "Deep Sample" body analysis.
**Mechanism:** Heuristic rules engine in `scan_librarian.py`.

## [FEAT-101] [CONSOLIDATED] Dual-Pipeline Synthesis & Load-Aware Nibbling
**Status:** CONSOLIDATED (Superseded by [FEAT-416], [LAB-110], and `field_notes/nibble_v2.py` via `field-notes-nibbler.timer` in Sprint 116 Phase 2 Story 116.21)
**Code:** [field_notes/nibble_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/nibble_v2.py#L438) — Superseded by FEAT-416 sparse daytime oneshot nibbler.
**Logic:** Historical Phase 9 dual-pipeline scanner (`mass_scan.py` continuous daemon + H2 Lean Sleep daytime hibernation blackout). Superseded after `LAB-110` retired daytime hibernation and `SPR-110`/`SPR-112.1`/`SPR-116.21` transitioned daytime ingestion to `field_notes/nibble_v2.py` driven by Linux `systemd` `field-notes-nibbler.timer` (`*:00,30`, quiet `02:00–05:59`, native `limit=2`).
**Mechanism:** Superseded by `[FEAT-416]` (`nibble_v2.py` + `field-notes-nibbler.timer`).


## [FEAT-102] Nuclear Cache Busting
**Status:** ACTIVE
**Code:** [src/tests/test_live_audio_memory_benchmark.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_live_audio_memory_benchmark.py#L7) — Nuclear Cache Busting.
**Logic:** Forces mobile browsers and Cloudflare to bypass stale caches during infrastructure updates.
**Mechanism:** Global versioning via `?v=X.X` query strings and forced timestamp updates in `build_site.py`.

## [FEAT-103] Cynical Ranking Algorithm
**Status:** ACTIVE
**Code:** [field_notes/ai_engine_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/ai_engine_v2.py#L218) — Cynical Ranking Algorithm.
**Logic:** Assigns a 0-4 "Showcase Value" scale to artifacts, with Rank 4 ("Diamond") representing high-value technical gems.
**Mechanism:** AI-driven classification in `scan_artifacts.py` based on technical density and impact.

## [FEAT-104] Research Pipeline Ledger & Recursive Self-Improvement (RSI) Surface
**Status:** ACTIVE
**Code:** [field_notes/research_build.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/research_build.py#L1) — Direct Class-1 Airlock Compiler for `www_deploy/research.html`.
**Logic:** Compiles ArXiv research pedigree ("The Researcher's Ledger") and Recursive Self-Improvement closed loops (`LOOP-001`–`LOOP-006`) directly into sanitized public `www_deploy/research.html` with Option C Hybrid top tabs + sidebar anchor navigation and graceful `.no-js` fallback (retiring legacy `field_notes/research.html` and bypassed `sync_research.sh` per Sprint 116 Phase 2 Story 116.22).
**Mechanism:** `field_notes/research_build.py` invoked by `field_notes/build_site.py` targeting `www_deploy/research.html`.

## [FEAT-109] Synthesis of Authority
**Status:** ACTIVE
**Code:** [src/legacy_deepagent/original_audio_server.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/legacy_deepagent/original_audio_server.py#L40) — Synthesis of Authority.
**Logic:** Refines Brain's output to prioritize brevity and actionable insights over technical lectures.
**Mechanism:** Refactored `BRAIN_SYSTEM_PROMPT` to enforce "Brevity is Authority" and adaptive depth.

## [FEAT-111] Cognitive Identity Lock
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L17) — Cognitive Identity Lock.
**Logic:** Hardened persona boundaries for failover nodes.
**Mechanism:** Explicit "ANTI-BANTER" and "Laconic Authority" tokens in the `[FAILOVER ARCHITECT]` prompt in `acme_lab.py`.

## [FEAT-112] Sequential Brain Strategy Chain
**Status:** ACTIVE
**Code:** [src/debug/test_live_fire_triage.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_live_fire_triage.py#L8) — Sequential Brain Strategy Chain.
**Logic:** Prevents remote engine collisions by serializing "Quip" and "Deep Think" tasks.
**Mechanism:** Async `brain_strategy_chain` in `acme_lab.py` ensures the 4090 handles one reasoning task at a time.

## [FEAT-113] DNS Trap Recovery
**Status:** ACTIVE
**Code:** [src/tests/test_lab_sprint20.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_lab_sprint20.py#L71) — DNS Trap Recovery.
**Logic:** Ensures the Lab can recover network pathing to remote hosts without a service restart.
**Mechanism:** Dynamic `resolve_brain_url()` call inside the live health-check loop.

## [FEAT-114] Sovereign Bridge (Handover Context)
**Status:** ACTIVE
**Code:** [src/debug/harness_brain.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/harness_brain.py#L13) — Sovereign Bridge (Handover Context).
**Logic:** Injects the results of the initial "Signal" quip or Hub-level strategic intent into the technical derivation's context window.
**Rationale:** Moves from isolation to "Overhearing." Rigid isolation prevented cross-hemispheric synergy. This feature allows nodes to "overhear" Hub-level strategic intent before generation.
**Mechanism:** Hub injects the results of the Brain's "Strategic Signal" (FEAT-028) directly into Pinky's context window *before* dispatching the final turn. 

## [FEAT-115] The Ultimate Patcher (Soft Fail)
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L30) — The Ultimate Patcher (Soft Fail).
**Logic:** Allows surgical, diff-based updates to the workspace with an optional "Soft Fail" lint-gate.
**Mechanism:** `patch_file` tool in `archive_node.py` handles fuzzy matching and optionally persists changes even if `ruff` reports warnings.

## [FEAT-121] Lab Fingerprint (Distributed Tracing)
**Status:** ACTIVE
**Code:** [src/test_lab_integration.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/test_lab_integration.py#L26) — Lab Fingerprint (Distributed Tracing).
**Logic:** Implements a 4-part execution identity `[BOOT_HASH : COMMIT_SHORT : NODE_ROLE : PID]` to eliminate ghost processes and verify sync trust.
**Mechanism:** Dynamic hex hash generation at init and Git short-hash injection into all log streams and heartbeats.

## [FEAT-122] Kernel-Level Visibility (Proc Title)
**Status:** ACTIVE
**Code:** [src/acme_lab.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/acme_lab.py#L8) — Kernel-Level Visibility (Proc Title).
**Logic:** Renames Python processes in `ps`/`htop` to their full Fingerprint using `setproctitle`.
**Mechanism:** `HUB` and `RESIDENT` nodes update their process title at startup to betrayed stale/un-parented zombies.

## [FEAT-117] Multi-Stage Retrieval (Discovery Pattern)
**Status:** DESIGN
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L844) — Multi-Stage Retrieval (Discovery Pattern).
**Logic:** Two-stage RAG. Stage 1 (ChromaDB) identifies the anchor; Stage 2 (Filesystem) retrieves the raw JSON truth.
**Hemispheres:** Brain receives raw data for derivation; Pinky receives summaries for contextual banter.

## [FEAT-118] Resonant Oracle (Magic 8-Ball Preambles)
**Status:** ARCHIVED (Superseded by FEAT-414 / FEAT-436 Intent-Preamble Engine)
**Code:** [src/tests/test_sprint51_escapes.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_sprint51_escapes.py#L5) — Resonant Oracle (Magic 8-Ball Preambles).
**Logic:** Early V4 dynamic telemetry-weighted preamble picker prototype (`get_oracle_signal()`). Superseded by modern unified Intent-HyDE Pre-Reflection (`FEAT-436`) and MoE+ Preamble streaming (`FEAT-414`).
**Categories:** `RETRIEVING`, `UNCERTAIN`, `VRAM_STRESS`, `HANDSHAKE`.

## [FEAT-119] The Blacklist Law (Process-Strict Lifecycle) [SCAR #3]
**Status:** ACTIVE (V5 Refactor)
**Code:** [src/train/refine_persona.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/train/refine_persona.py#L3) — The Blacklist Law (Process-Strict Lifecycle) [SCAR #3].
**Logic:** Ensures the Lab's physical ports and GPU VRAM are clear before boot by explicitly targeting ONLY processes we own.
**SCAR #3:** Feb 11 "Ghost PID" port contention during marathon reload.
**Purge-Before-Poll Hardening:** Explicitly DEPRECATED `fuser -k`. We now use `pkill -9` targeted strictly at our `setproctitle` hashes (e.g., `acme_foyer_v5`) and the vLLM engine binary. This prevents suicidal client drops (e.g., Gemini CLI crashes) when external processes touch the ports.
**Mechanism:** `ExecStopPost` in `lab-attendant.service`.

## [FEAT-372] Pre-Emptive Sensory Boot
**Status:** ACTIVE
**Code:** [src/tests/test_memory_foil.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_memory_foil.py#L20) — Pre-Emptive Sensory Boot.
**Logic:** Loads the NeMo EarNode immediately on Foyer startup and exempts it from hibernation.
**Rationale:** Preserves the ~1.5GB VRAM footprint permanently to eliminate the 45-second latency delay upon waking, ensuring voice interactiveness is instantly available.

## [FEAT-373] Multi-Language Safe-Scalpel (Passive Mode)
**Status:** ACTIVE
**Code:** [field_notes/utils.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/utils.py#L122) — Multi-Language Safe-Scalpel (Passive Mode).
**Logic:** Upgrades `atomic_patcher.py` to support `ruff` for Python and `bash -n` for shell scripts, operating strictly in a *passive* mode.
**Rationale:** Enforces BKM-011 by providing awareness of linting issues without acting as a rigid block to developer velocity. It will always patch, but will warn if linting fails.

## [FEAT-165] Resident Handshake Gate
**Status:** ACTIVE
**Code:** [src/attendant_liveliness.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/attendant_liveliness.py#L105) — Resident Handshake Gate.
**Logic:** Implements a mandatory initialization barrier for Lab residents.
**Why:** The Hub often reports "READY" once the server port is open, but before nodes have finished their internal engine handshake. This causes initial queries to fail or fall back unnecessarily.
**Mechanism:** `acme_lab.py` awaits a "Confirmed Link" signal from all resident nodes before broadcasting the final `ready` status.

## [FEAT-123] The Truth Sentinel (Grounding Hardness)
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L1169) — The Truth Sentinel (Grounding Hardness).
**Logic:** Prevents Brain hallucinations when years are empty or invalid by providing a strict "Total Archive Silence" mandate.
**Mechanism:** `process_query` in `acme_lab.py` detects empty RAG history and injects a high-priority "Do NOT invent" constraint.

## [FEAT-125] Smart-Reuse Protocol (Warm Start)
**Status:** ACTIVE
**Code:** [src/test_lab_integration.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/test_lab_integration.py#L10) — Smart-Reuse Protocol (Warm Start).
**Logic:** Accelerates developer velocity by reusing active Lab instances if the code-on-disk matches the code-in-RAM.
**Mechanism:** Handshake status includes `boot_hash` and `git_commit`. Test scripts verify parity and perform a `Neuralyzer` memory wipe before proceeding, bypassing the 30s boot sequence.

## [FEAT-126] Yearly Summary Injection
**Status:** ACTIVE
**Code:** [src/dream_cycle.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/dream_cycle.py#L123) — Yearly Summary Injection.
**Logic:** Automatically includes the high-level yearly summary (e.g., 2023.json) as a reference whenever a year is detected.
**Mechanism:** `ArchiveNode.get_context` checks for the existence of `{year}.json` in the data directory and injects it into the `sources` metadata array.

## [FEAT-127] Cumulative Synthesis (Layered Refinement)
**Status:** ACTIVE
**Code:** [src/nodes/thought_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/thought_node.py#L6) — Cumulative Synthesis (Layered Refinement).
**Logic:** Archive refinement must follow a cumulative pattern where new technical insights are layered onto existing history rather than replacing it.
**Mandate:** A strict semantic de-duplication gate (0.85 similarity) must be enforced within the same calendar day to prevent redundant narratives while ensuring no previous engineering work is lost.
**Mechanism:** `aggregate_years.py` groups monthly JSONs, merges them with existing yearly summaries, and performs cross-file de-duplication. Integrated into `mass_scan.py` lifecycle.

## [FEAT-128] The Strategic Anchor
**Status:** ACTIVE
**Code:** [field_notes/nibble_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/nibble_v2.py#L274) — The Strategic Anchor.
**Logic:** Ingests high-level `META` documents (Insights, Focals) to provide the "Why" behind the "What" for any given year.
**Mechanism:** `scan_librarian.py` classifies target files as `META`. The Nibbler extracts strategic points using the "Expert Career Strategist" prompt, saving them as high-rank `[STRATEGIC_ANCHOR]` events at the top of `YYYY.json` files for UI and RAG prioritization.

## [FEAT-130] Atomic State Updates
**Status:** ACTIVE
**Code:** [field_notes/nibble_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/nibble_v2.py#L384) — Atomic State Updates.
**Logic:** Ensures scanner integrity by only marking a file as "Processed" if the AI worker successfully extracts valid events.
**Mechanism:** `nibble_v2.py` only updates the `chunk_state.json` hash after the `extract_json_from_llm` function returns a non-empty list.

## [FEAT-131] Robust JSON Extraction
**Status:** ACTIVE
**Code:** [field_notes/nibble_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/nibble_v2.py#L121) — Robust JSON Extraction.
**Logic:** Prevents parsing failures caused by LLM conversational filler or Markdown wrapping.
**Mechanism:** Implements a recursive regex-based fallback in `nibble_v2.py` that hunts for `[...]` or `{...}` blocks before attempting `json.loads`.

## [FEAT-129] The Philosophical Core
**Status:** DESIGN
**Code:** [field_notes/nibble_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/nibble_v2.py#L308) — The Philosophical Core.
**Logic:** Explicitly extracts core engineering principles ("Class 1", "Verify over Velocity") from the 2024 Philosophy document.
**Mechanism:** Injected into the Architect Node's system prompt and RAG context to influence the overall personality and decision-making logic of the Lab.

## [FEAT-045] Neural Pager Interactivity (The Status Model)
**Status:** DORMANT (Restoration Active)
**Code:** [src/forge/serial_harvest.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/serial_harvest.py#L47) — Neural Pager Interactivity (The Status Model).
**Logic:** High-fidelity interactive tree for lab alerts using the **Split Status Model**.
**Bifurcation Mandate:** 
1. **Volatile Status (Liveness):** Real-time system health and indicators (e.g. VRAM pressure) retrieved directly from the Lab Attendant API (:9999/heartbeat).
2. **Forensic Ledger (History):** Append-only record (`pager_activity.json`) of all historical alerts.
**Visuals:** Professional color-coding (Red/Orange/Blue) with slide-down terminal effects and simulated console typing.

## [FEAT-078] Neural Trace (Inference Mirror)
**Status:** DORMANT (Restoration Active)
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L806) — Neural Trace (Inference Mirror).
**Logic:** Black-box logging of all inference payloads (System + Prompt + Response) for technical auditability.
**Mechanism:** `_mirror_trace` in `loader.py` persists full JSON payloads to `HomeLabAI/logs/trace_*.json`.

## [FEAT-134] AFK Resource Guard (Autonomous Unload)
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L547) — AFK Resource Guard (Autonomous Unload).
**Logic**: Protects GPU resources from idling if the Agent/User session is disconnected or forgotten.
**Mechanism**:
1.  **Default Timeout**: The server enforces an internal 60s inactivity window (overridable via `--afk-timeout`).
2.  **Action**: If no WebSocket traffic is detected, the server SIGTERMs inference engines to free the local GPU for non-AI tasks.
**Verification**: `src/debug/test_sigterm_protocol.py`.

## [FEAT-136] Safe-Pilot Autonomous Ignition [SCAR #4]
**Status:** ACTIVE
**Code:** [src/infra/nightly_forge.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/nightly_forge.py#L5) — Safe-Pilot Autonomous Ignition [SCAR #4].
**Logic**: Enables the Lab to come online automatically after a system reboot without manual operator intervention, while maintaining a safety guard against VRAM collisions.
**SCAR #4:** Mar 2 "Cold Start" misunderstanding / Reboot recovery gap.
**Mechanism**:
1.  **Boot Grace**: A 60s delay post-service-start to bypass I/O storms and ensure Docker daemon stability.
2.  **Telemetry Gate**: Queries VRAM usage; aborts if >1GB is already allocated (assumes external task like Gaming).
3.  **Self-Ignition**: Triggers the `handle_start` sequence for the Unified Base (3B) model if the gate is clear.
**Verification**: Simulated reboot test and VRAM collision test.

## [FEAT-142] Service Quiesce (The Freeze)
**Status:** DESIGN
**Code:** [monitor/notify_gatekeeper.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/monitor/notify_gatekeeper.py#L13) — Service Quiesce (The Freeze).
**Logic:** Native Attendant method to enter a safe maintenance state.
**Mechanism:** `POST /quiesce`. Sets `maintenance.lock`, stops active residents, and reaps all ports.

## [FEAT-143] Command Ignition (Manual Start)
**Status:** DESIGN
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L632) — Command Ignition (Manual Start).
**Logic:** Direct API override for the Safe-Pilot sequence.
**Mechanism:** `POST /ignition`. Removes `maintenance.lock` and triggers immediate boot.

## [FEAT-144] Native Health Ping
**Status:** DESIGN
**Code:** [src/start_server_fast.sh](https://github.com/kEnder242/HomeLabAI/blob/main/src/start_server_fast.sh#L7) — Native Health Ping.
**Logic:** Integrated health verification via the Attendant API.
**Mechanism:** `POST /ping`. Triggers internal generation probe and returns token fidelity.

## [FEAT-137] vLLM 0.17.0 Infrastructure
**Status:** ACTIVE
**Code:** [src/start_vllm.sh](https://github.com/kEnder242/HomeLabAI/blob/main/src/start_vllm.sh#L2) — vLLM 0.17.0 Infrastructure.
**Logic**: Establishes a stable environment for vLLM 0.17.0 on Turing (2080 Ti) hardware.
**Mechanism**:
1.  **Venv**: Dedicated environment at `/home/jallred/Dev_Lab/.venv_vllm_017`.
2.  **Models**: Staged in `/speedy/models/` (Qwen2.5-3B-Instruct, Llama-3.2-3B-Instruct-AWQ).
3.  **Tuning**: Optimized via `TRITON_ATTN` and `0.5` utilization characterization.
**Verification**: `src/debug/test_vllm_017_stability.py`.

## [FEAT-145] "Unity" Dispatcher (Hub Logic)
**Status:** ACTIVE
**Code:** [src/acme_lab.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/acme_lab.py#L53) — "Unity" Dispatcher (Hub Logic).
**Logic:** Refactors the communication hub to support addressing specific LoRA adapters within a unified vLLM instance.
**Mechanism:** `loader.py` and `acme_lab.py` include the `lora_name` in the OpenAI completion payload when `lab_mode == "vLLM"`.

## [FEAT-148] SML Fidelity Ladder (Resilience Ladder)
**Status:** ACTIVE
**Code:** [field_notes/data/vram_characterization.json](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/data/vram_characterization.json#L1) — SML Fidelity Ladder (Resilience Ladder).
**Logic:** Implements an abstracted model hierarchy (Small/Medium/Large) to allow the Lab to adapt reasoning depth to available VRAM headroom.
**Mechanism:** 
1. **Characterization**: `vram_characterization.json` maps abstract tiers to physical weight files and utilization targets.
2. **Orchestration**: Lab Attendant executes a `quiesce` -> `start` sequence to swap the "Unity Base" when a tier shift is requested.
3. **Resilience**: Enables "Downshifting" to 1B models during high-concurrency or sensory peaks (EarNode active).
**Note:** SML is the "Tier Swapper" and should not be conflated with [FEAT-030] (Unity), which is the "Shared Foundation" rule.

## [FEAT-149] Resident Heartbeat / Auto-Bounce
**Status:** ACTIVE
**Code:** [src/debug/test_goodnight_bounce.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_goodnight_bounce.py#L95) — Resident Heartbeat / Auto-Bounce.
**Logic:** Implements a persistent loop for the communication hub in `SERVICE_UNATTENDED` mode. 
**Behavior**: Detects graceful shutdowns triggered by the `close_lab` tool and automatically restarts the resident boot sequence instead of terminating the process.
**Mechanism**: A `while True` loop wrapping the server execution in `acme_lab.py`.
**Verification**: `src/debug/test_goodnight_bounce.py`.

## [FEAT-151] Unified Trace Monitoring (Forensic Ledger)
**Status:** ACTIVE
**Code:** [src/debug/test_goodnight_bounce.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_goodnight_bounce.py#L19) — Unified Trace Monitoring (Forensic Ledger).
**Logic:** Provides "Appliance-Grade" visibility during autonomous transitions by capturing raw log traces directly in the **Forensic Ledger** (`pager_activity.json`).
**Mandate:** All system alerts and deltas are preserved for long-term auditability. The **Atomic File Swap Protocol [BKM-022]** must be used for ledger updates to ensure the integrity of the historical sequence without data loss.
**Mechanism:** `TraceMonitor` utility marks EOF at start and captures only the "Delta" (new lines) if a failure or state transition occurs.
**Verification**: Integrated into `src/debug/test_goodnight_bounce.py`.

## [FEAT-211] Shadow Archivist (Proactive Context Grafting)
**Status:** ACTIVE
**Code:** [src/debug/harness_brain.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/harness_brain.py#L13) — Shadow Archivist (Proactive Context Grafting).
**Logic:** The Shadow Brain acts as the "Proactive Archivist," retrieving relevant historical JSONs/links during the 4090's warm-up period.
**Rationale:** Eliminates "Wait-to-Ask" latency. High-fidelity context is "grafted" onto the Sovereign's derivation before it begins.
**Mechanism:** `cognitive_hub.py` triggers a parallel `archive.get_context` call via the Shadow Brain when strategic intent or years are detected.

## [FEAT-207] Bicameral Airtime (Tricameral Sync)
**Status:** ACTIVE
**Code:** [src/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/cognitive_hub.py#L3) — Bicameral Airtime (Tricameral Sync).
**Logic:** A three-layered response hierarchy (Pinky -> Shadow -> Sovereign) to mask latency and improve accuracy.
**Consolidation:** This feature consolidates and supersedes **[FEAT-004]** (Shadow Dispatch), **[FEAT-172]** (Hemispheric Interjection), and **[FEAT-186]** (Predictive Warm-up).
**Rationale:** To eliminate "Brain Silence" and provide immediate characterful and technical feedback while the primary model processes.
**Mechanism:** `CognitiveHub` parallel dispatch with inter-agent context injection (Neural Resonance).

## [FEAT-004] [CONSOLIDATED] Shadow Dispatch (Predictive Intent)
**Status:** CONSOLIDATED (Mar 2026)
**Code:** [src/debug/simulate_moe_pipeline.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/simulate_moe_pipeline.py#L48) — Shadow Dispatch (Predictive Intent).
**Reason:** Absorbed into [FEAT-207] Tricameral Airtime and [FEAT-211] Shadow Archivist.

## [FEAT-156] SSE Evolution (Hot Link)
**Status:** ACTIVE
**Code:** documented only (legacy `lab_attendant_v2.py` `GET /events` SSE transport; superseded by V5 Foyer WebSocket in `HomeLabAI/src/v5/foyer/router.py`).
**Logic:** Implements a Server-Sent Events transport for the Attendant to allow non-TTY remote tool connectivity.
**Rationale:** The original FastMCP implementation required a TTY, which failed inside systemd services. SSE provides a persistent "Hot Link" for the Gemini CLI to stay connected to the active service without spawning redundant processes.
**Mechanism:** `GET /events` endpoint in `lab_attendant_v2.py`.
**High-Fidelity Signal:** Heartbeats include **Live VRAM Characterization**, allowing the Agent to perceive VRAM limits before attempting heavy tool calls.

## [FEAT-157] Hybrid Contextual Unification
**Status:** ACTIVE
**Code:** [field_notes/scan_artifacts.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/scan_artifacts.py#L14) — Hybrid Contextual Unification.
**Logic:** Transitions from weight-based character dependency to prompt-based character injection.
**Rationale:** Removes the "Dependency Fragility" of physical LoRA binary files. If an adapter is missing or a model version changes, the Lab maintains its character through direct context injection. This acts as the "Safety Fallback" for character continuity.
**Mechanism:** Hub injects high-fidelity persona traits directly into the system prompt. 

## [FEAT-158] Grounded Shadow Protocol
**Status:** ACTIVE
**Code:** [src/tests/test_memory_foil.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_memory_foil.py#L13) — Grounded Shadow Protocol.
**Logic:** Refactors the Brain-to-Shadow failover from a "Pinky Hallucination" into a "Stoic Shadow" mode.
**Rationale:** Previous failovers led to unhelpful hallucinations. The Stoic Shadow provides clinical, lead-engineer precision when the primary Sovereign is offline.
**Mechanism:** Uses local weights to perform technical derivations with a clinical persona when KENDER is offline.

## [FEAT-160] Pedigree Refinement Pipeline & Hardware-Paced Training
**Status:** ACTIVE
**Code:** [src/forge/train_expert.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/train_expert.py#L36) — Pedigree Refinement Pipeline & Hardware Pacing.
**Logic:** Automated LoRA "Burn" orchestrator and thermal pacing controller. Physically encodes engineering pedigree into model weights based on Rank 4 "Gems" found in the archive. Includes `HardwarePacingCallback` (5.0s inter-step delay with CUDA cache purging and VRAM de-fragmentation) and micro-batching (batch_size=1, grad_accum=4, warmup=10, max_seq_length=1536) to pace compute bursts and allow host VRMs, PSU capacitors, GDDR6 memory controllers, and PCIe power rails to settle into baseline P8/P5 idle thermal states.
**Rationale:** Encodes 18-year history into neural weights while eliminating host di/dt electrical trips and thermal exhaustion during sustained multi-epoch backpropagation.
**Mechanism:** `train_expert.py` (Unsloth LoRA fine-tuning, dynamic `libnvJitLink.so.13` preloading, `HardwarePacingCallback`, `record_forge_telemetry()`). Consolidated from former FEAT-452.

## [FEAT-161] Synthetic Character Distillation
**Status:** ACTIVE
**Code:** [field_notes/mass_scan.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/mass_scan.py#L266) — Synthetic Character Distillation.
**Logic:** Autonomous distillation engine in `mass_scan.py` (Step 6 TLC) that extracts Rank 4/5 gems and standalone code artifacts (`artifacts_*.json`) into bidirectional instruction-tuning pairs in `journal_ledger.jsonl` (593 active pairs). Grounded in GenRead ([arXiv:2209.10063](https://arxiv.org/abs/2209.10063)) and Query2Doc ([arXiv:2303.07678](https://arxiv.org/abs/2303.07678)).
**Rationale:** Transforms terse notes and standalone tools into natural-language training pairs with forward tool inquiries and reverse Jeopardy category searches, eliminating catastrophic forgetting via cumulative full-replay training.
**Mechanism:** `distill_journal_ledger()` in `field_notes/mass_scan.py`, `test_forge_distillation_unit.py`.

## [FEAT-162] Multi-LoRA Cognitive Loadout
**Status:** ACTIVE (Dormant)
**Code:** [src/debug/atomic_patcher.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/atomic_patcher.py#L56) — Multi-LoRA Cognitive Loadout.
**Logic:** Dynamic loading of pedigree-hardened weights at runtime via vLLM.
**Rationale:** vLLM `--enable-lora` allows specific task-adapters (e.g. `pedigree_v2`) to be requested per-query, providing a specialized "Cognitive Loadout" for high-stakes tasks like career strategy.
**Status:** Awaiting `pedigree_v2` weights from Phase 7 burn.

---

## 🎭 THE VIBE LEDGER (Technical Behaviors & Scenarios)
*This section tracks high-level agentic capabilities and interaction scenarios.*

### [VIBE-012] Hemispheric Independence
**Objective:** Maintain unconstrained strategic depth while optimizing resident efficiency.
**Behavior:** The Agent acknowledges the split between Linux residency (Unified model) and Windows sovereignty (typically larger model pre-loaded). No attempts are made to sync or match models across the bridge.

### [VIBE-011] The "Always Ready" Resident (Peer Presence)
**Objective**: Transition the Lab from a "Reactive Service" to a "Resident Peer."
**Logic**: High-availability interaction style where the "Heart" (STT) and "Mind" (Reasoning) are persistent anchors of the environment.
**Behavior**: The system is designed to be "Always On" following a power cycle. If the Agent encounters an offline state, it is treated as an anomaly rather than the default, triggering immediate diagnostic reporting.

### [VIBE-010] The "Diagnostic Partner" Shift (Engine Halt)
**Objective**: Maintain safety and transparency when the physical environment fails.
**Logic**: A persona-level transition triggered by hardware instability or orchestration failure.
**Triggers**:
*   **Zombies**: Orphaned PIDs ignoring `pkill -9`.
*   **OOM**: System-level `OutOfMemoryError` despite orchestration guards.
*   **Driver**: NVIDIA driver communication loss or `nvidia-smi` hangs.
*   **Disk Pressure**: `df -h` reporting >95% usage on `/` or `/home` (rpool pressure).
*   **Orchestration Gap**: Lab Attendant (`:9999`) returning 404, Connection Refused, or timing out.
**Behavior**: The Agent instantly shifts from "Autonomous Execution" to "Diagnostic Reporting." It stops all tool-use, presents the system vitals (PID, VRAM, Disk, Attendant logs), and adopts a "Passive Observer" stance.
**Mandate**: Do not attempt `reboot` or `sudo` cleanup without explicit "Greenlight" from the Lead Engineer.

### [VIBE-001] Tool-First Instinct
**Status:** DESIGN (v4.9)
**Logic:** Prioritizes native MCP tools and established diagnostic scripts over generic shell one-liners.
**Behavior**: Intercepts the "LLM Instinct" to write raw `python -c` or `curl` commands by providing high-signal native interfaces.

### [VIBE-002] Non-Blocking Validation
**Status:** ACTIVE
**Logic:** Mandates the "Trigger-Poll-Observe" pattern for all logic tests.
**Behavior**: Pulse the Lab state (via Attendant), poll the registers (Heartbeat), and observe the evidence (Trace Delta). Never block inside a trigger.

### [VIBE-008] Performance Verbiage & Coaching Escape Sentinel (The Privacy Filter)
**Status:** ACTIVE (Modernized Sprint 112 / Story 112.170)
**Logic:** Automatic detection, tripwire capture, and surgical excision of manager feedback and coaching verbiage from archive synthesis.
**Context:** High-fidelity career documents (Reviews, Insights) and raw note self-assessment drafts contain personal feedback, ratings, and development goals that must not appear in the public technical timeline.
**Refactor Strategy:** Excised legacy pre-LLM guillotine in favor of a dual-bucket, dual-layer approach per [BKM-015]: (1) Dual-bucket focal draft mapping (`focal_draft_mapping.json`) at the gem level to distinguish Positive Anchors (technical deliverables to preserve & amplify) from Negative Anchors (managerial critique/coaching to excise), and (2) Post-LLM tripwire (`audit_focal_coaching_tripwire()`) that intercepts leaks into `sanitization_escape_ledger.jsonl` under [LOOP-006], backed by ClaraDB semantic similarity audits.
**Keywords & Structural Anchors:**
- **Positive Anchors (Preserve):** `Key Accomplishments`, `Key Deliverables`, `Results Feedback`, `Evaluation: Strengths`, `Inclusion`, `Results Orientation`.
- **Negative Anchors (Scrub):** Structural appraisal headers: `AREAS FOR IMPROVEMENT/DEVELOPMENT`, `EVALUATION: DEVELOPMENT AREAS`, `Results Coaching`, `Behaviors Coaching`, `Performance Summary with Rating`, `Rating:\s*(?:Successful|Needs Improvement)`. (Specific personal critique phrases and feedback patterns are externalized to untracked `~/.config/homelab/focal_negative_anchors.json` per LAB-125 / BKM-061).
**Rule:** Synthesis engines MUST preserve Positive technical anchors in public `YYYY.json` event streams while strictly excluding Negative coaching/appraisal text and quarantining escapes.

### [VIBE-007] The "Validation Journal" Pattern
**Structure:**
- **Order:** Latest-First (Reverse Chronological).
- **Head:** Temporary TODOs, lists, and active "Today" buffers.
- **Section Dividers:** Heavy ASCII lines (`=======` or `-------`).
- **Anchors:** `[ctrl-F10 s]` reminder usually signals the start of the "DONE" or "Today" event block.
- **Bulk:** Daily dated entries (M/D/YYYY) containing technical evidence.
- **Tail:** Stale TODO lists and a "Contacts" directory.
**Archaeology (Pre-2008 Outliers):**
- **Fuzzy Chronology:** Early files (e.g., `notes_2005.txt`, `ras-viral.txt`) lack regular timestamps. Dates must be gleaned from surrounding context or header markers.
- **Role Alignment:** "Year" notes often span multiple years, correlating with career roles (EPSD, DSD, MVE, PAE, PIAV). (This alignment is saved and tracked in file_manifest.json)
- **Team Tags:** Acronyms in filenames (DSD, MVE, PIAV) correspond to specific engineering teams and should be preserved as high-fidelity metadata.
**Constraint:** Classification MUST skip the head/tail noise and focus on the ASCII-delimited middle bulk to verify "LOG" status.

### [VIBE-004] Internal Debate (Peer Review)
**Logic:** The scenario where Pinky and the Brain "duel" over a technical risk to reach a moderated consensus.

### [VIBE-005] Subconscious Dreaming
**Logic:** The automated background cycle that transforms chaotic raw logs into "Diamond Wisdom" abstracts.

## [FEAT-548] Nightly Recruiter (Target Acquisition)
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L879) — Nightly Recruiter (Target Acquisition).
**Logic:** Autonomous background worker that retrieves 3x3 CVT context from the Archive Node and tasks the Brain with agentic job searching via `deep_think`. 
**Verification:** Confirmed via `test_recruiter.py` with mock job identification.

## [FEAT-549] Public Research Ledger (Static Airlock)
**Status:** COMPLETE
**Code:** [field_notes/research_build.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/research_build.py#L3) — Public Research Ledger (Static Airlock).
**Logic:** Sanitize the internal `research.html` for public deployment by stripping Zero Trust dependencies and inlining high-density CSS.
**Artifacts:** `www_deploy/research.html`, `www_deploy/sync_research.sh`, and `assets/research_snapshot.png`.

## [LAW-021] Hardware Verification Law (The "Wall" Audit)
**Status:** ACTIVE
**Logic:** Mandatory gate for inference engine changes. Requiring 100% stable `POST /ping` heartbeat verification of the **333MiB Breakthrough** (Turing VRAM threshold).
**Pedigree:** Anchored in **[ENGINEERING_PEDIGREE.md](../HomeLabAI/docs/ENGINEERING_PEDIGREE.md)**.

## [FEAT-171] Intelligent Lifecycle Matrix (Disconnect vs. Close)
**Status:** DESIGN
**Code:** [src/test_lab_integration.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/test_lab_integration.py#L9) — Intelligent Lifecycle Matrix (Disconnect vs. Close).
**Logic:** Context-aware lifecycle management distinguishing between passive network events and explicit tool triggers.
**Rationale:** To ensure debug sessions clean up properly on exit without interrupting persistent background operations (Dreaming/Recruiter).

| Trigger | Mode | Action |
| :--- | :--- | :--- |
| **Socket Disconnect** | Debug / Co-Pilot | **Graceful Shutdown**: Start 5-minute idle timer. If no client reconnects, execute full cleanup. |
| **Socket Disconnect** | `SERVICE_UNATTENDED` | **Ignore**: Lab remains resident in VRAM for background tasks. |
| **`close_lab`** (Tool) | Debug / Co-Pilot | **Immediate Exit**: Terminate process and return control to the Gemini CLI. |
| **`close_lab`** (Tool) | `SERVICE_UNATTENDED` | **Bounce**: Shutdown nodes and trigger autonomous re-ignition (engine refresh). |

## [FEAT-172] Hemispheric Interjection (The Active Buffer)
**Status:** DESIGN
**Code:** [src/tests/live_fire_integration.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/live_fire_integration.py#L52) — Hemispheric Interjection (The Active Buffer).
**Logic:** Transforms the Gateway (Pinky) from a reactive narrator into an active co-processor that manages the "Latency Gap" between human intent and Brain latency.
**Rationale:** To eliminate "Brain Silence" and improve technical accuracy by identifying gaps in queries before the deep reasoning cycle finishes.
**Mechanisms:**
1.  **The Lag Shield**: Pinky perceives the `deep_think` state and provides strategic fillers or status updates (e.g., "The Brain is chewing on the 580 driver logs, but Narf! Did you include the `dmesg` output?") to maintain engagement.
2.  **Pre-emptive Probing**: Parallel pass where Pinky identifies missing technical parameters (IPs, versions, hardware IDs) and asks for them *while* the Brain is generating.
3.  **Organic Interrupt**: Ability for Pinky to broadcast a `[HALT]` signal if she detects a "Hardware Reality" conflict (e.g., thermals or VRAM limits) that invalidates the Brain's current derivation.
4.  **Context Hot-Plugging**: Injects user's intermediate answers into the Brain's active context window to steer generation mid-flight.

## [FEAT-173] Agentic Backtracking (Autonomous Exploration)
**Status:** DESIGN
**Code:** [src/tests/live_fire_integration.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/live_fire_integration.py#L56) — Agentic Backtracking (Autonomous Exploration).
**Logic:** Implements the AT2QA (arXiv:2603.01853) pattern of decoupling agents from rigid retrieval workflows in favor of iterative tool-decision agency.
**Rationale:** To solve the "Search Trap" where a single thin tool-result leads to reasoning failure or hallucination.
**Mechanism:** 
1.  **Post-Tool Evaluation**: After a tool call (e.g. `ArchiveNode.get_context`), the node performs a high-speed self-evaluation of the data fidelity.
2.  **Strategic Pivot**: If results are "Thin" or temporally inconsistent, the node autonomously triggers a follow-up query with refined parameters (e.g., widening the date range or shifting from "Log" to "Focal" metadata) without user prompting.
3.  **Agency over Workflow**: The node is granted the authority to "Backtrack" up to 3 times before providing a final derivation to the user.

## [FEAT-174] Multi-LoRA Expert Routing (Poor Man's MoE)
**Status:** ACTIVE
**Code:** [src/debug/atomic_patcher.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/atomic_patcher.py#L56) — Multi-LoRA Expert Routing (Poor Man's MoE).
**Logic:** Applies Mixture-of-Experts (MoE) architectural lessons to a Multi-LoRA environment on small resident models (3B).
**Rationale:** To achieve "Ultimate Expert Specialization" (DeepSeekMoE) without the VRAM penalty of a 14B+ model. 
**Mechanisms:**
1.  **The "Pre-Gated" Pass**: The Cognitive Hub acts as the "Router," identifying the task domain before the inference call and selecting the corresponding specialized LoRA "glasses."
2.  **Fine-Grained Adapters**: Replaces monolithic personas with tiny, high-density domain experts (e.g. `telemetry_v1`, `security_v1`, `recruiter_v1`) trained via Unsloth.
3.  **Adaptive Residency**: Leverages vLLM's ability to keep the base weights fixed while hot-swapping or layering adapters in milliseconds.
**Theoretical Anchor:** [ARX-2401.06066], [ARX-2402.07033].

---

## [TECHNICAL DEBT]
- **[DEBT-001] Shadow Moat (Narf Scrub):** Current implementation uses regex sanitization to strip Pinky-isms from Brain sources. This is a functional "hack."
    *   *Stable Solution Task:* Move to explicit negative constraint fine-tuning or 1B-model tone verification.

## [FEAT-180] Tiered Resource Governance (The Resilience Ladder)
**Status:** ACTIVE (REFINED)
**Code:** [src/infra/atomic_io.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/atomic_io.py#L8) — Tiered Resource Governance (The Resilience Ladder).
**Logic:** Replaces the monolithic Hard Stop with a multi-stage degradation hierarchy to maintain Lab availability during moderate hardware pressure.
**Rationale:** Fallbacks introduce "Logic Drift," but a total shutdown is the final resort. Tiered governance ensures the Lab only dies when hardware integrity is at true risk.
**Tiered Hierarchy:**
1. **Tier 1 (vLLM):** Primary high-throughput mode.
2. **Tier 2 (Ollama Fallback):** Auto-restart into Ollama with a 1B/3B model if VRAM pressure is >85% but <95%.
3. **Tier 3 (Hard Stop):** SIGTERM only when VRAM > 98% or load > 12.0.
**Mechanism:** 'lab_attendant_v2.py' monitor loop triggers state-transitions or 'SIGTERM' based on thresholds. Uses the **Atomic File Swap Protocol [BKM-022]** for all status and ledger updates.

## [FEAT-181] Behavioral DNA Registry (ChromaDB Bones)
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L194) — Behavioral DNA Registry (ChromaDB Bones).
**Logic:** Replaces static intent mapping with a vector-driven 'Vibe' retrieval system.
**Rationale:** To comply with [BKM-015.1]. Eliminates hardcoded keyword-to-expert mapping, allowing the Lab's orchestration to evolve semantically as new expertise is added to the archive.
**Mechanism:** New 'behavioral_dna' collection in ChromaDB queried by the Cognitive Hub during the pre-gating phase.

## [FEAT-182] Neural Resonance (Strategic Interjection)
**Status:** ACTIVE
**Code:** [src/debug/test_pi_flow.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_pi_flow.py#L11) — Neural Resonance (Strategic Interjection).
**Logic:** Implements true 'overhearing' synergy using the [FEAT-172] Active Buffer mechanism.
**Rationale:** Eliminates the 'Hollow Echo Chamber' by ensuring Pinky's initial intuition informs the Brain's deep reasoning chain in real-time.
**Mechanism:** Injects a [PINKY_HEARING] block into the Brain's context window containing the results of the triage facilitate task.

## [FEAT-183] CLaRa-Based Continuous Refinement
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L1358) — CLaRa-Based Continuous Refinement.
**Logic:** Applies Continual Learning and Retrospective Analysis to behavioral anchors.
**Rationale:** Ensures the 'Tendons' (Vibes) of the system strengthen based on real-world interaction success rather than manual developer tuning.
**Mechanism:** Post-session audit task where the Lab Actor audits the 'Vibe' success and generates new anchors.

## [FEAT-184] The "Amygdala" Weight (Sentinel v2.1)
**Status:** ACTIVE
**Code:** [src/tests/test_memory_architecture.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_memory_architecture.py#L10) — The "Amygdala" Weight (Sentinel v2.1).
**Logic:** Refines the sentinel from a keyword list into a true "Uncertainty Gate."
**Rationale:** Keyword sentinels are too rigid. A logic-based check can decide if the Brain needs to interject based on the complexity or inconsistency of the query.
**Mechanism:** `cognitive_hub.py` Uncertainty Gate reflex plumbed into the triage layer.

## [FEAT-185] Alluring Instrumentation (Juicy Tooling)
**Status:** DESIGN
**Code:** [src/nodes/thought_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/thought_node.py#L9) — Alluring Instrumentation (Juicy Tooling).
**Logic:** Refactors tool descriptions to be highly enticing and precise for agentic reasoning.
**Rationale:** If tool descriptions sound like high-precision instruments of truth, the LLM is statistically more likely to reach for them during complex reasoning.
**Mechanism:** Applying 'The Strategic Architect's Scalpel' terminology across the toolset.

## [FEAT-186] The "Pre-warm" Lobby (Predictive Warm-up)
**Status:** DEFEATURED (Superseded by Systemd Socket Activation & Scale-to-Zero)
**Code:** [src/tests/test_lab_sprint20.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_lab_sprint20.py#L73) — The "Pre-warm" Lobby (Predictive Warm-up).
**Logic:** Implemented predictive Brain loading during Pinky triage. Defeatured because aggressive pre-warming constantly fought and broke the Hibernation Matrix idle windows. Replaced by clean systemd socket activation.

## [FEAT-187] CLaRa Model Re-training (Unified 3B Refinement)
**Status:** DESIGN
**Code:** [src/debug/harness_prompt_iteration.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/harness_prompt_iteration.py#L9) — CLaRa Model Re-training (Unified 3B Refinement).
**Logic:** Fine-tunes the Unified 3B Base (Llama 3.2) using "Synergy Pairs" from interaction logs.
**Rationale:** Moves beyond prompt injection to make "Neural Resonance" a native behavior of the resident nodes.
**Mechanism:** Utilizes the [FORGE-01] infrastructure to train on processed conversation turns where Pinky/Brain cooperation was successful.

## [FEAT-188] Resonant Memory (Bicameral Momentum)
**Status:** ACTIVE
**Code:** [src/tests/test_live_audio_memory_benchmark.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_live_audio_memory_benchmark.py#L3) — Resonant Memory (Bicameral Momentum).
**Logic:** Expands the 'Overhearing' mechanism from a single-turn injection to a multi-turn semantic buffer.
**Rationale:** To build behavioral momentum. The Brain should 'overhear' not just the immediate triage intuition, but the evolution of Pinky's sentiment over the last 3 interactions.
**Mechanism:** CognitiveHub maintains a 3-turn buffer of Pinky's triage results and injects them as a [RESONANT_HISTORY] block.

## [FEAT-189] Vibe-Driven Tool Pruning
**Status:** ACTIVE
**Code:** [src/forge/generate_sentinel_curriculum.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/generate_sentinel_curriculum.py#L34) — Vibe-Driven Tool Pruning.
**Logic:** Dynamically filters the Brain's available MCP toolset based on the Hub's Vibe Check.
**Rationale:** Reduces the 'Hallucination Surface Area.' If the vibe is 'Tactical,' the Brain should only see high-precision diagnostic tools, preventing it from reaching for broad archival tools unnecessarily.
**Mechanism:** Hub generates a 'tool_allowlist' based on the retrieved vibe metadata.

## [FEAT-190] Cognitive Audit (The Judge)
**Status:** ACTIVE
**Inspiration Anchor:** [INS-042] (The Waffle Trap & Circular Fixing Traps) / [INS-038] (The Rug Bump Law)
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L225) — Cognitive Audit (The Judge).
**Logic:** Automated test and runtime validation using a logic-based auditor routine.
**Rationale:** To break the 'Waffle Trap' of hardcoded string matching. Replaces length-based heuristics in the Fidelity Gate with semantic judgment.
**Mechanism:** Uses the **Lab Node Sentinel** (via residents['architect'] or residents['pinky'] LoRA) to judge the technical consistency and 'Vibe' of an output.
**Verification:** Hub calls 'src/infra/cognitive_audit.py' during the Fidelity Gate check.


## [FEAT-191] Judicial Feedback Loop (The Audit)
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L1214) — Judicial Feedback Loop (The Audit).
**Logic:** Integrate the 'CognitiveAudit' routine into the nightly 'dream_cycle.py' process.
**Rationale:** To perform autonomous self-correction on synthetic memories. Synthetic wisdom is peer-audited for technical accuracy before being committed to long-term memory.

## [FEAT-195] Archival Topography Injection
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L1389) — Archival Topography Injection.
**Logic:** Provides the Brain with a topographical view of the 18-year archive to enable multi-hop chronological retrieval.
**Rationale:** Solves the 'Granularity Gap' where nodes only receive small portions of files. By knowing the archive's structure (The Map), the Brain can request specific 'Deep Samples' or date ranges.
**Mechanisms:**
1.  **peek_strategic_map**: Tool allowing the Brain to see which years/themes contain the most evidence.
2.  **read_chronological_excerpts**: Tool for requesting full JSON logs for specific months/years.
3.  **Map Injection**: Automated Hub-level context injection of the semantic map during Forensic vibes.

## [FEAT-196] Multi-Hop Archival Reasoning
**Status:** ACTIVE
**Code:** [src/nodes/brain_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/brain_node.py#L52) — Multi-Hop Archival Reasoning.
**Logic:** Enables the Brain node to use archival topography tools as proxies to navigate multiple years autonomously.
**Rationale:** To empower the Sovereign Brain to connect historical breadcrumbs across large temporal gaps without user re-prompting.
**Mechanism:** BrainNode proxy methods for 'peek_strategic_map' and 'read_chronological_excerpts'.

## [FEAT-197] Sequential Thinking (The Chain)
**Status:** ACTIVE
**Code:** [src/nodes/thinking_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/thinking_node.py#L18) — Sequential Thinking (The Chain).
**Logic:** Provides structured, multi-step reasoning blocks to Pinky and the Shadow Brain.
**Rationale:** Prevents logic-drift during complex derivations by forcing the LLM to commit to intermediate steps before generating a final answer.
**Mechanism:** `thinking_node.py` resident providing the `sequential_thinking` tool.

## [FEAT-199] Hub-Level CORS Support
**Status:** ACTIVE
**Code:** [src/test_liger.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/test_liger.py#L5) — Hub-Level CORS Support.
**Logic:** Implements 'aiohttp_cors' in 'acme_lab.py' to allow cross-origin WebSocket handshakes.
**Rationale:** Necessary for browser-based Intercom access when the UI is served via a different port (e.g., 9001) or hostname.
**Mechanism:** CORS configuration in Hub's 'run' loop allowing all origins by default.

## [FEAT-198] Safe-Scalpel (Surgical MCP Tool)
**Status:** ACTIVE
**Code:** [src/debug/system_scalpel.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/system_scalpel.py#L6) — Safe-Scalpel (Surgical MCP Tool).
**Logic:** A system-level MCP server providing the `safe_scalpel` tool for lint-gated code patching directly to the Gemini CLI.
**Rationale:** Promotes the surgical patching logic from a "resident" tool to a first-class system capability. Ensures exactly-once replacement and provides detailed linting feedback (Ruff/ESLint).
**Mechanism:** `system_scalpel.py` standalone MCP server registered in `settings.json`.

## [FEAT-200] UI Debug Visibility
**Status:** ACTIVE
**Code:** [src/tests/test_relay_interest_buildup.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_relay_interest_buildup.py#L7) — UI Debug Visibility.
**Logic:** Injects comprehensive packet logging into the Intercom UI.
**Rationale:** To provide the Lead Engineer with real-time visibility into Hub-to-UI data flow, facilitating rapid forensic diagnostics of connection or routing issues.
**Mechanism:** 'console.log("[WS RECV]", data)' in 'intercom_v2.js'.

## [FEAT-201] Neural Shock (Negative Feedback Loop)
**Status:** ACTIVE
**Code:** [src/behavior_test.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/behavior_test.py#L15) — Neural Shock (Negative Feedback Loop).
**Logic:** Replaces extreme shutdowns with a logic-based "Shock" to the LLM when it hallucinations a tool.
**Rationale:** Halts logic-drift without killing the session. Provides a negative penalty header forcing the node to re-derive its reasoning.
**Mechanism:** `[SYSTEM_SHOCK]` interjection re-injected into the query context on tool-execution error.

## [FEAT-202] Decoupled Extraction Pipeline
**Status:** ACTIVE
**Code:** [src/forge/deep_connect_epoch_v2.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/deep_connect_epoch_v2.py#L6) — Decoupled Extraction Pipeline.
**Logic:** Bifurcates the "Deep-Connect" epoch into two stages: 1) Raw Asynchronous Capture and 2) Offline Surgical Refinement.
**Rationale:** Eliminates the "Thrash and Wait" cycle. High-latency LLM calls are captured into a persistent buffer (`raw_stage_1.jsonl`) regardless of parsing success, allowing for iterative regex refinement without re-running inference.
**Mechanism:** `deep_connect_epoch_v2.py` performs raw logging; `refine_bones.py` performs the nuclear parsing pass.

## [FEAT-203] Bicameral Bridge: Neural Signal Extraction
**Status:** ACTIVE
**Code:** [src/forge/refine_bones.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/refine_bones.py#L39) — Bicameral Bridge: Neural Signal Extraction.
**Logic:** Hardens the Hub's parsing layer (The Corpus Callosum) using recursive regex and hybrid (Pipe/JSON) triage recognition.
**Rationale:** 3B models frequently output artifacts under pressure. This refactor ensures signal-to-noise integrity across the bridge.
**Mechanism:** `bridge_signal_clean` utility and hybrid triage loop in `cognitive_hub.py`.

## [FEAT-204] CLI Persona Induction
**Status:** ACTIVE
**Code:** [src/forge/dedupe_prompts.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/dedupe_prompts.py#L6) — CLI Persona Induction.
**Logic:** Aggregates multi-year Gemini CLI prompt history into a consolidated manifest, refined by length gates, debug noise removal, and semantic de-duplication (85% threshold).
**Rationale:** Enables the creation of a "User Voice" LoRA adapter, allowing the Lab to predictively align with the engineer's technical tone and directive style.
**Mechanism:** `extract_gemini_prompts.py` -> `refine_prompts.py` -> `dedupe_prompts.py` (4,410 unique entries).

## [FEAT-208] Manifest Authority
**Status:** ACTIVE
**Code:** [src/forge/dedupe_prompts.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/dedupe_prompts.py#L8) — Manifest Authority.
**Logic:** Links the extraction harvester to the Librarian's `file_manifest.json` for dynamic source file resolution.
**Rationale:** Eliminates hardcoded log mappings. Ensures that new files categorized by the Librarian are immediately accessible to the Bridge.
**Mechanism:** `serial_harvest_v2.py` performs a real-time year/type lookup against the manifest.

## [FEAT-209] Double-Tap Search Pattern
**Status:** ACTIVE
**Code:** [src/behavior_test.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/behavior_test.py#L25) — Double-Tap Search Pattern.
**Logic:** Implements redundant archival searching by querying both the raw daily log (`type:LOG`) and the distilled review/resume (`type:META`) for a given artifact year.
**Rationale:** Maximizes technical block yield. If a detail is missing from the chronological log, the high-level performance review often contains the "Physical Truth."
**Mechanism:** Sequential multi-file loop in `serial_harvest_v2.py` for every identified gem.

## [FEAT-210] Lifecycle Gauntlet (Shakedown Protocol)
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L83) — Lifecycle Gauntlet (Shakedown Protocol).
**Logic:** A rapid-verification script that executes a 1-sample pass of the entire 01:00 AM - 04:00 AM automation sequence.
**Rationale:** To provide the Lead Engineer with high-confidence verification of the Lab's "Tendons" (Dreaming, Harvesting, Mapping, Dialogue) before concluding a session.
**Mechanism:** `lifecycle_gauntlet.py` script shunting 1-gem/1-prompt batches through the pipeline.

---

### [VIBE-006] Neural Resonance (The Overhearing)
**Logic:** Transforms the Hub into a "Corpus Callosum" that bridges Pinky's fast intuition with the Brain's deep derivation.
**Rationale:** Eliminates "Hollow Parallelism." Pinky acts as the "gut instinct" that the Brain can validate or override.
**Vibe:** Emergent Synergy.

### [VIBE-013] Sequential Blending (The Fuel Travel Model)
**Status:** ACTIVE (Modernization Planned Sprint 31)
**Logic:** Prioritize context density over raw parallel speed. 
**Sequence:**
1.  **Lab Node (Sentinel)**: Performs Triage & Domain routing.
2.  **Pinky (Reflex)**: Provides situational interjection (Visible).
3.  **Shadow Brain (Archivist)**: Provides technical intuition + Proactive RAG Context (Visible).
4.  **Sovereign Brain (Architect)**: Receives the "Blended" history of the previous three turns to produce the definitive synthesis (Visible).
**Rationale:** The "Fuel Travel" model mandates that every node that consumes fuel and produces a thought **must** be visible in the Intercom. You should see the triage framing, the technical guess, and the final grounded synthesis as a sequential "Waterfall."
**Refactor Strategy:** Address visual jitter. Refactor the Intercom's "Thought Pop" logic to ensure the sequential waterfall feels fluid rather than a series of abrupt updates.

---
**DEFEATURED REASONING (Mar 2026):**
- **[VIBE-014]**: Redundant. The user prefers a "Live Chamber" where all intuition turns are visible during the 4090 grind.
- **[FEAT-083] & [FEAT-085]**: Redundant following the consolidation of the Unified 3B resident base and Attendant-led Safe-Pilot [FEAT-136] sequences.

## [FEAT-213] Autonomous Forge (VRAM Handover)
**Status:** ACTIVE
**Code:** [src/infra/nightly_forge.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/nightly_forge.py#L67) — Autonomous Forge (VRAM Handover).
**Logic:** REST-driven VRAM Handover in `nightly_forge.py` that sends `POST /release_nodes` and `POST /shutdown` to Foyer (port 8765) to evict resident models and reclaim VRAM down to 620MB, executes Unsloth LoRA training on the local GPU, and re-ignites the lab via `POST /wake` and `POST /status_update {"state": "OPERATIONAL"}`.
**Mechanism:** `src/infra/nightly_forge.py`, Foyer REST endpoints (`/release_nodes`, `/shutdown`, `/wake`, `/status_update`).

## [FEAT-214] Parameterized Nightly Forge
**Status:** ACTIVE
**Code:** [src/forge/train_expert.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/train_expert.py#L130) — Parameterized Nightly Forge.
**Logic:** Updates `train_expert.py` to support `--steps`, `--dataset`, and `--output` CLI flags with dynamic base-model resolution from `infrastructure.json`, enabling autonomous and on-demand fine-tuning cycles.
**Mechanism:** `src/forge/train_expert.py` CLI argument parsing and model auto-detection.

## [FEAT-219] Service Handshake (Hardened Gate)
**Status:** ACTIVE
**Code:** [src/dream_cycle.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/dream_cycle.py#L18) — Service Handshake (Hardened Gate).
**Logic:** UI sends a key extracted from the style.css cache-busting hash; Attendant validates via middleware.
**Mechanism:** 'key_middleware' in 'lab_attendant_v3.py' supports Header (X-Lab-Key) or Query Param (?key=).

## [FEAT-220] Diplomatic Immunity Protocol
**Status:** DEFEATURED (Superseded by Systemd CGroup Memory Limits)
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L61) — Diplomatic Immunity Protocol.
**Goal:** Prevented Attendant suicide loops during V4 PGID process reclamation. Defeatured in V5 by moving process management into single-user SystemD cgroups (`50-MemoryMax.conf`).

## [FEAT-221] Crosstalk Status Line
**Status:** ACTIVE
**Code:** [field_notes/utils.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/utils.py#L32) — Crosstalk Status Line.
**Logic:** Offloads inter-agent "thinking" banter from the primary Pinky console to a dedicated 1-line status bar.
**Mechanism:** 
1.  'intercom_v2.js' intercepts 'crosstalk' packets and updates the '#crosstalk-bar' element.
2.  Mobile UI hides the resizer bar to make room for the status line above input.
3.  'cognitive_hub.py' tick rate reduced to 10-15s intervals.

## [FEAT-222] Cognitive De-Warping (Source-First Routing)
**Status:** ACTIVE
**Code:** [field_notes/build_site.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/build_site.py#L140) — Cognitive De-Warping (Source-First Routing).
**Logic:** Prioritizes Source (Brain/Pinky) for panel routing. Removes yellow internal aesthetics.
**Mechanism:** 
1. 'intercom_v2.js' routes all BRAIN packets to Right, PINKY packets to Left.
2. All interim 'Thinking...' tics are shunted to the technical ledger.
3. Clean, high-density clinical log view.

## [FEAT-223] Global Error Sentry
**Status:** ACTIVE
**Code:** [field_notes/script.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/script.js#L1) — Global Error Sentry.
**Logic:** Prevents "Silent Death" of the UI by catching syntax and runtime errors before scripts load.
**Mechanism:** 
1. Inline script in <head> hooks window.onerror and unhandledrejection.
2. Surfaces critical failures as high-visibility red blocks directly in the console ledger.

## [FEAT-233] Inter-Node Waterfall (Buffered Streaming)
**Status:** ACTIVE 
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L169) — Inter-Node Waterfall (Buffered Streaming).
**Logic:** Transition from turn-based handovers to real-time, buffered token streaming between nodes.
**Mechanism:** 
1. `CognitiveHub` extracts tokens mid-stream.
2. Tokens are buffered in 100ms chunks before hitting the websocket (The Token Batching Victory), solving UI jitter during long reasoning chains.
**Anti-Pop / Anti-UX-Streaming Section:** Waterfall buffering is strictly an internal, inter-node pipeline mechanism (node-to-node). It is categorically prohibited from streaming tokens into user conversational chat bubbles. UI dialogue bubbles receive only completed, post-processed atomic turns.

## [FEAT-234] Pure Scalar Fuel (Multiplicative Orchestration)
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L944) — Pure Scalar Fuel (Multiplicative Orchestration).
**Logic:** Replaces binary triage with a balanced importance function: `Fuel = ((1.0 - casual) * (intrigue + importance)) / 2`.
**Mechanism:** 
1. Lab Node outputs high-fidelity scalar scores for topic and importance.
2. Routing depth (Shadow vs. Brain) is governed solely by the calculated Fuel thresholds (0.2 / 0.6).

## [FEAT-235] Operational Shortcut (Direct Execution)
**Status:** ACTIVE
**Code:** [src/dream_cycle.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/dream_cycle.py#L41) — Operational Shortcut (Direct Execution).
**Logic:** Bypasses the parallel relay for system-level commands to save VRAM and latency.
**Mechanism:** 
1. Hub intercepts `OPERATIONAL` intent from the Lab Node stream.
2. Immediately triggers the target tool (e.g. Close/Restart) via a fast Pinky-facilitated quip.

## [FEAT-228] Agnostic Context Engine (get_context)
**Status:** PLANNED
**Code:** [field_notes/evaluate_rag.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/evaluate_rag.py#L5) — Agnostic Context Engine (get_context).
**Goal:** Decouple "Historical Pedigree" from core Lab logic.
**Mechanism:** 
1. A standalone tool that fetches evidence based on a semantic axis (Year, Topic, Device).
2. Allows the Lab to map against any database without conflating the data with the Lab's identity.

## [FEAT-236] Relay Route Awareness
**Status:** ACTIVE
**Code:** [src/tests/test_routing_logic.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_routing_logic.py#L18) — Relay Route Awareness.
**Logic:** Injects situational "Route Data" (Role, Fuel, Destination) into node context windows to prevent hemispheric identity bleed.
**Rationale:** Prevents small models from "Roleplaying" other nodes (e.g., Pinky calculating Pi). Nodes become aware of their specific duty in the current turn sequence.
**Mechanisms:**
1.  **Role Injection**: Hub tags Pinky as [MODE: FRAME_ONLY] if high fuel is detected.
2.  **Fuel Awareness**: Shadow receives the raw fuel scalar to determine technical verbosity.
3.  **Route Awareness**: Nodes receive a [ROUTE] block indicating which nodes have already fired or are upcoming.
**Related Features:** [FEAT-233] (Waterfall), [FEAT-234] (Scalar Fuel), [FEAT-111] (Identity Lock).

## [FEAT-238] Council of Hemispheres (Peer Vote & Dynamic Evidential Damping)
**Status:** ACTIVE
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1), [`HomeLabAI/src/nodes/brain_node.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/nodes/brain_node.py#L19) — Council of Hemispheres (Peer Vote & Dynamic Evidential Damping).
**Logic:** Enables mid-relay adjustment of the turn's fuel level based on node-level reasoning and evidence verification. Brain emits `<boost_interest>` (+0.20) when deep technical bedrock is discovered, or `<damp_interest>` (-0.25) when candidate evidence is absent, irrelevant, or on casual banter.
**Rationale:** Prevents cascade runaway on casual turns (e.g. *"How are you and Brain?"*). If Brain discovers zero bedrock truth, it damps fuel below $0.35$, cleanly gating Deep Thought into quiescence (`dt_synthesis = ""`) and allowing Pinky to deliver a terse, single-sentence response without cascading.
**Mechanism:** `CognitiveHub._run_two_mice_handover` parses discrete semantic tags (`<boost_interest>`, `<damp_interest>`, `<upvote>`, `<downvote>`), computes Dual-Channel Evidential Accounting, updates `self.current_interest`, and gates downstream Deep Thought synthesis.

## [FEAT-239] Neural Action Tags
**Status:** ACTIVE
**Code:** [field_notes/scan_librarian.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/scan_librarian.py#L142) — Neural Action Tags.
**Logic:** Uses natural language interjections like [ACTION: UPLINK] or [ACTION: THINK MORE] at the end of persona responses to provide relay hints.
**Rationale:** Replaces brittle JSON tool-calling for steering. Pinky can maintain her voice while still "Handwaving" to her smarter friend (Brain).
**Mechanism:** Hub uses regex to extract and strip tags, adding scalar "Hints" (+0.3 fuel) to the relay baseline.

## [FEAT-240] Native MCP Sampling Bridge
**Status:** ACTIVE
**Code:** [src/nodes/brain_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/brain_node.py#L70) — Native MCP Sampling Bridge.
**Logic:** Transition from turn-based handovers to standard MCP sampling requests.
**Mechanism:** `residents["pinky"].create_message(query, tools=[ask_brain])`.

## [FEAT-242.1] Handshake Tic
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L483) — Handshake Tic.
**Logic:** Mid-stream Crosstalk status updates to mask node transport latency.
**Mechanism:** 'cognitive_hub.py' broadcasts crosstalk packets signaling node activation.

## [FEAT-244] Speaker Masking
**Status:** ACTIVE
**Code:** [src/tests/test_rude_gauntlet.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_rude_gauntlet.py#L80) — Speaker Masking.
**Logic:** Hub-side selective muting based on the `addressed_to` scalar from Sentinel.
**Mechanism:** Prevents nodes from speaking if they are not the intended target of the semantic address.

## [FEAT-245] Identity Shielding (Semantic Isolation)
**Status:** ACTIVE (Modernization Planned Sprint 31)
**Code:** [src/test_cache_integration.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/test_cache_integration.py#L10) — Identity Shielding (Semantic Isolation).
**Logic:** Distinction between Current Lab State (The Brain) and Historical Archive (Deep Thought) to prevent memory bleed.
**Refactor Strategy:** Merge into [VIBE-012] (Hemispheric Independence). Enforce boundaries through modular prompt injection.
**Rationale:** Prevents \"Memory Bleed\" where nodes hallucinate personal experiences from the 18-year archive.

## [FEAT-246] Unified Vibe Schema
**Status:** ACTIVE
**Code:** [src/forge/generate_sentinel_curriculum.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/generate_sentinel_curriculum.py#L34) — Unified Vibe Schema.
**Logic:** Consolidation of topic and vibe into a single classification loadout for BKM-015.1.
**Rationale:** Simplifies training and makes routing more semantically predictable.

## [FEAT-247] Physical Audit Gate
**Status:** PLANNED
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1155) — Physical Audit Gate.
**Logic:** Refinement of the Cooldown phase where Pinky audits Brain's synthesis for hardware feasibility.
**Mechanism:** Refactored 'evaluate_grounding' in Cognitive Hub.

## [FEAT-249] VRAM Hibernation Matrix (Deep Sleep)
**Status:** ACTIVE
**Code:** [pulse_monitor.sh](https://github.com/kEnder242/Dev_Lab/blob/main/pulse_monitor.sh#L6) — VRAM Hibernation Matrix (Deep Sleep).
**Logic:** Tiered VRAM reclamation based on client connectivity and activity timers.
**Mechanism:** Reclaims ~6GB VRAM after 10m idle time.

## [FEAT-249.3] Verified Hibernation (VRAM Polling)
**Status:** ACTIVE
**Code:** [src/tests/test_attendant_sprint20.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_attendant_sprint20.py#L30) — Verified Hibernation (VRAM Polling).
**Logic:** NVML-based confirmation of weight unloading.
**Mechanism:** `mcp_hibernate` polls VRAM used until it drops below 2000MB.

## [FEAT-249.4] Shadow Mute Recovery [FOR REVIEW]
**Status:** ACTIVE
**Code:** [src/tests/test_memory_foil.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_memory_foil.py#L13) — Shadow Mute Recovery [FOR REVIEW].
**Logic:** Lowers Shadow activation threshold to 0.0 when KENDER is offline.
**Rationale:** Ensures local technical failover is always active when sovereign compute is unreachable.

## [FEAT-249.5] Sovereign Fallback (Double-Tap Shadow)
**Status:** ACTIVE
**Code:** [field_notes/intercom_v2.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/intercom_v2.js#L7) — Sovereign Fallback (Double-Tap Shadow).
**Logic:** Re-invokes Shadow at high fuel (>0.6) for technical synthesis when Brain is offline.

## [FEAT-250] Surgical Ignition (Immunity-Aware)
**Status:** ACTIVE
**Code:** [start_lab.sh](https://github.com/kEnder242/Dev_Lab/blob/main/start_lab.sh#L30) — Surgical Ignition (Immunity-Aware).
**Logic:** Enable engine-only reloading while sparing the active Hub process.
**Mechanism:** Assassin spares Port 8765 if `engine_only` is requested.

## [FEAT-251.2] Forensic Wait (Early Crash Detection)
**Status:** ACTIVE
**Code:** [field_notes/jellyfin_autotune.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/jellyfin_autotune.py#L5) — Forensic Wait (Early Crash Detection).
**Logic:** Monitor logs for 'Traceback' during boot to bypass blind 120s timeouts.

## [FEAT-252] Dynamic Secret Rotation
**Status:** ACTIVE
**Code:** [field_notes/features_build.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/features_build.py#L3) — Dynamic Secret Rotation.
**Logic:** Unique `uuid4` session tokens generated on every ignition to invalidate old sessions.

## [FEAT-253] Dynamic Role Discovery
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L48) — Dynamic Role Discovery.
**Logic:** `BicameralNode` parses `--role` from `sys.argv` to resolve identity and host mapping.

## [FEAT-254] VRAM Pre-Flight Gate
**Status:** ACTIVE
**Code:** [src/debug/test_perf_5x5_timed.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_perf_5x5_timed.py#L34) — VRAM Pre-Flight Gate.
**Logic:** Refuse ignition if `FreeVRAM < RequiredVRAM`.

## [FEAT-257] Physical Pre-Flight Purge (Nuclear Assassin)
**Status:** ACTIVE
**Code:** [src/train/refine_persona.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/train/refine_persona.py#L4) — Physical Pre-Flight Purge (Nuclear Assassin).
**Logic:** OS-level port clearing and process reaping via systemd.
**Mechanism:** `ExecStopPost` logic in `lab-attendant.service` ensuring a clean process state when the service exits.

## [FEAT-259] Targeted Hibernation (The Butler Pattern)
**Status:** ACTIVE
**Code:** [src/behavior_test.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/behavior_test.py#L25) — Targeted Hibernation (The Butler Pattern).
**Logic:** Surgical reaping of session-specific engine processes during hibernation while sparing the management layer.
**Mechanism:** 
1.  **SPARE**: Hub (`acme_lab.py`) and Resident Nodes are spared.
2.  **REAP**: AI Engines carrying the session token are killed.

## [FEAT-260] Fast-Path STUB Engine (Model Proxy)
**Status:** ACTIVE
**Code:** [src/debug/harness_prompt_iteration.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/harness_prompt_iteration.py#L9) — Fast-Path STUB Engine (Model Proxy).
**Logic:** A high-speed simulation mode that bypasses physical GPU hardware gates.
**Mechanism:** Bypasses VRAM pre-flight and subprocess spawning for rapid state testing.

## [FEAT-261] Traceable Awakening (Mandatory Reasoning)
**Status:** ACTIVE
**Code:** [src/infra/live_telemetry.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/live_telemetry.py#L124) — Traceable Awakening (Mandatory Reasoning).
**Logic:** Enforces a mandatory `reason` argument for all engine ignition events to ensure auditability.
**Mechanism:** 
1.  **Enforcement**: `/start` and `/ignition` require a `reason`.
2.  **Audit Trail**: Reasons are logged to the journal and exported to `status.json`.
3.  **Client-Aware Gate**: Hub foyer only triggers ignition if the handshake client is explicitly `intercom`.

## [FEAT-265] The Waking State Machine & Mandatory Blocking Status Timeout
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L908) — The Waking State Machine & Mandatory Blocking Status Timeout.
**Logic:** Formalizes the transition from `HIBERNATING` to `WAKING` to `OPERATIONAL` / `READY`. Mandates a `timeout` query parameter on `GET /status?timeout=N` (e.g. `?timeout=60`) to enforce blocking agentic synchrony and prevent non-blocking fast-polling thrashing. When the system is in an intermediate state (`WAKING`, `IGNITING`, `BOOTING`, `SYNCING`), `/status` blocks until physical silicon settles or the specified timeout expires (returning HTTP 400 if `timeout` is missing, HTTP 408 if timeout elapses).
**Mechanism:** `handle_status()` in `HomeLabAI/src/v5/foyer/router.py`, `assert_live_bytecode()` in `HomeLabAI/src/tests/conftest.py`, `getLabKey()` in `Portfolio_Dev/field_notes/intercom_v2.js`.

## [FEAT-266] Alarm Restoration & Tiered Visibility
**Status:** ACTIVE
**Code:** [src/v5/ignition/manager.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/ignition/manager.py#L491) — Alarm Restoration & Tiered Visibility.
**Logic:** Restores the background scheduled task loop (Nightly Dialogue, Nibbler) with managed log verbosity.
**Mechanism:** Re-enables `is_window` logic. Implements `WARNING` level "Nothing to do" heartbeats for nightly tasks, and suppresses "spam" from frequent nibble tasks unless executed. Respects `MAINTENANCE_LOCK`.

## [FEAT-267] Remote Control Discovery
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L415) — Remote Control Discovery.
**Logic:** Resolves 401 Unauthorized errors during Remote Lab Control actions.
**Mechanism:** Attendant publishes its current auth key (`vitals.style_key`) in `status.json`. UI polling loop extracts this key for subsequent REST calls. Attendant middleware hardened to accept CORS `OPTIONS` preflights (HTTP 200).

## [FEAT-283] Neural Buffer & Pre-Wake Prompt Replay
**Status:** COMPLETED (Sprint 56)
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L1552) — Neural Buffer & Pre-Wake Prompt Replay.
**Logic:** Caches pre-wake user prompts (e.g., initial cold-boot greetings like "hi") received while logical resident nodes are igniting (`not self.residents.booted`). Holds the intent in `_dispatch_buffered_intent` while broadcasting `SYNCING` state, and automatically replays the prompt into the 5-Stage Division of Labor pipeline as soon as physical silicon and logical nodes finish booting.
**Rationale:** Guarantees that first-turn prompts asked during cold-start are answered automatically without requiring user re-querying or dropping frames.
**Mechanism:** `queue_drainer()` in `HomeLabAI/src/v5/foyer/router.py`.

## [FEAT-284] Engine-Aware Foyer Gate
**Status:** ACTIVE
**Code:** [field_notes/intercom_v2.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/intercom_v2.js#L6) — Engine-Aware Foyer Gate.
**Logic:** Explicitly blocks user queries during the 'WAKING' state.

## [FEAT-285] High-Fidelity Priming Telemetry
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L553) — High-Fidelity Priming Telemetry.
**Logic:** Verbose logging of all Windows Brain priming decisions and results.

## [FEAT-286] Escalation Probe Protocol
**Status:** ACTIVE
**Code:** [HubProbe.py](https://github.com/kEnder242/Dev_Lab/blob/main/HubProbe.py#L5) — Escalation Probe Protocol.
**Logic:** Implements a 3-stage ignition sequence for remote and local engines:
1.  **Stage 1 (Ping):** Verifies physical network/port reachability.
2.  **Stage 2 (Tags):** Verifies API readiness and model manifest availability.
3.  **Stage 3 (Prime):** Performs a 1-token cognitive generation to force engine residency (The "Latch").
**Behavior:** Stages 1 & 2 are synchronous (Heartbeat); Stage 3 is asynchronous (Parallel Prime).

## [FEAT-287] Mutual Exclusion (Ignition Mutex)
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L618) — Mutual Exclusion (Ignition Mutex).
**Logic:** Enforces a strict one-in-one-out policy for state transitions using an \`asyncio.Lock\`.
**Rationale:** Prevents "Spark Collisions" where redundant ignition requests (e.g., RECOVERY + User Intent) would flood the Attendant and crash the Hub.
**Mechanism:** \`self.ignition_lock\` in \`lab_attendant_v4.py\` wrapping the entire ignition sequence.

## [FEAT-288] Hash-Based Port Authority
**Status:** ACTIVE
**Code:** [src/nodes/thought_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/thought_node.py#L8) — Hash-Based Port Authority.
**Logic:** Replaces the 'Nuclear Port Guard' (`fuser -k`) with strict PID file and process-name tracking.
**Rationale:** Solves the "Zombie Port" problem where dormant engines or `TIME_WAIT` sockets block new family members, while preventing the suicidal reaping of active client connections.
**Mechanism:** `cleanup_processes` in `manager.py` targets specific hashes.

## [FEAT-289] Atomic Induction (Alarm State Lock)
**Status:** ACTIVE
**Code:** [src/v5/ignition/manager.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/ignition/manager.py#L64) — Atomic Induction (Alarm State Lock).
**Logic:** Sets the daily lock date (last_induction_date) IMMEDIATELY upon entering the induction gate.
**Rationale:** Eliminates the "2AM Induction Storm" where the 60s loop would re-trigger the same nightly dialogue before the first one finished.
**Mechanism:** Ordering fix in \`scheduled_tasks_loop\` in \`acme_lab.py\`.

## [FEAT-302] Adaptive Cooldown Tracking (Recovery Backoff)
**Status:** ACTIVE
**Code:** [src/v5/ignition/manager.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/ignition/manager.py#L66) — Adaptive Cooldown Tracking (Recovery Backoff).
**Logic**: Prevents "Engine Thrashing" during persistent hardware or orchestration failures by implementing an exponential backoff for autonomous recovery.
**Mechanism**:
1.  **Counter**: `recovery_attempts` increments on every watchdog-triggered ignition.
2.  **Backoff**: `Cooldown = 5s + (Attempts * 120s)`.
3.  **Stability Latch**: The counter only resets if the Lab maintains `OPERATIONAL` status for at least 300s (5 minutes). This prevents resetting the backoff during short-lived "Flapping" states.
**Verification**: 5x5 Stability Gauntlet.

## [FEAT-318] Quiescence Telemetry (The Settle Window)
**Status:** ACTIVE
**Code:** [src/debug/five_by_five_gauntlet.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/five_by_five_gauntlet.py#L9) — Quiescence Telemetry (The Settle Window).
**Logic**: Exposes the remaining boot grace window to the dashboard and test harnesses for deterministic sequencing.
**Mechanism**: `/status` endpoint returns `quiescence_remaining` in seconds, derived from the internal `boot_grace_period` (decremented every 2s pulse).
**Rationale**: Eliminates "Wait-and-Guess" patterns in user interfaces and automated endurance tests.

## [FEAT-356] Foil-Aware Memory (Unified Session Ledger)
**Status:** ACTIVE (Modernization Planned Sprint 31)
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L179) — Foil-Aware Memory (Unified Session Ledger).
**Logic:** Eliminates single-turn amnesia by giving Pinky a persistent view of the Brain's strategic logic from previous turns. The short-term context buffer for debate.
**Mechanism:** Session-persistent `round_table_memory` (deque) in the `CognitiveHub` that survives turn clearances.
**Refactor Strategy:** Stabilize. Move from in-memory deque to persistent session file (`.round_table.json`).

## [FEAT-368] Vocal Handshake
**Status:** ACTIVE (Modernization Planned Sprint 31)
**Code:** [src/tests/test_deep_thought_vocal.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_deep_thought_vocal.py#L8) — Vocal Handshake.
**Logic:** Immediate persona feedback during engine ignition. If the engine is still warming, Pinky provides a hardcoded Semantic Handshake instead of crashing or providing reflex-only output.
**Mechanism:** Triggered within `cognitive_hub.py` and `acme_lab.py` during engine-down events or triage connection errors.
**Refactor Strategy:** Harden into a "Systemic Handshake" that triggers on all engine latency events, not just explicit connection errors.
 "Systemic Handshake" that triggers on all engine latency events, not just explicit connection errors.


## [FEAT-369] Turing JIT Path Resilience
**Status:** ACTIVE
**Code:** [src/bridge_burn_to_rag.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/bridge_burn_to_rag.py#L66) — Turing JIT Path Resilience.
**Logic**: Automates the restoration of fragmented CUDA libraries after driver upgrades.
**Mechanism**: Injects `LD_LIBRARY_PATH` dynamically into systemd and ignition scripts.

## [FEAT-370] Boot Storm Mitigation
**Status:** ACTIVE
**Code:** [src/debug/repro_vram_corruption.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/repro_vram_corruption.py#L43) — Boot Storm Mitigation.
**Logic**: Prevents redundant logical node tasks during high-frequency ignition cycles.
**Mechanism**: Uses `asyncio.Lock` and a 'booting' latch in the Resident Manager.

## [FEAT-371] Robust Token Extraction (Multi-Source)
**Status:** ACTIVE
**Code:** [src/debug/test_dispatch_logic.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_dispatch_logic.py#L16) — Robust Token Extraction (Multi-Source).
**Logic**: Ensures model responses are never muzzled by vLLM's internal parsing logic.
**Mechanism**: `_stream_vllm` now extracts tokens from both `content` and `tool_calls` function arguments.

## [FEAT-322] Authority Verification (Ownership Check)
**Status:** DEFEATURED (Sprint 31)
**Code:** *none found (documented only)*
**Logic**: Verification checks ensuring adopted PIDs belong strictly to user `jallred`.
**Mechanism**: Relied on in V4 to prevent multi-user process adoption collisions. Defeatured in V5 by enforcing single-user systemd sandbox constraints (`User=jallred`).

## [FEAT-323] Backoff Telemetry
**Status:** ACTIVE
**Code:** [src/v5/ignition/manager.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/ignition/manager.py#L66) — Backoff Telemetry.
**Logic**: Exposes `recovery_level` and `recovery_in_progress` status flags to the `/status` endpoint and UI during recovery actions.
**Mechanism**: Decoupled attributes mapped in `LabStatus` dataclass and populated by the `IgnitionManager` in V5.

## [FEAT-220.1] Physical Scavenging (Process Adoption)
**Status:** DEFEATURED (Sprint 31)
**Code:** [src/train/refine_persona.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/train/refine_persona.py#L3) — Physical Scavenging (Process Adoption).
**Logic**: Scans active ports/processes on boot and "adopts" existing foyer or engine processes into the ledger.
**Mechanism**: Omitted in V5 in favor of clean-slate namespaces via `ExecStartPre` namespace cleanup (`pkill -9`). Removes "ghost state" traps.

## [FEAT-374] Tiered Idle Verification Pattern
**Status:** ACTIVE
**Code:** [src/v5/ignition/manager.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/ignition/manager.py#L419) — Tiered Idle Verification Pattern.
**Logic**: Prevents premature hibernation during direct API usage of the vLLM engine by combining low-overhead TCP connection checks with precise internal engine metrics validation.
**Mechanism**:
1.  **Tier 1 (TCP Connection Check)**: Checks if there are active TCP connections on port 8088. If none, proceeds to hibernate.
2.  **Tier 2 (vLLM Metric Check)**: If connections exist, queries `http://localhost:8088/metrics` or `/health` to verify if the engine is actively executing or queueing requests (`vllm:num_requests_running > 0` or `vllm:num_requests_waiting > 0`). If idle, proceeds to hibernate. Otherwise, resets the idle timer.
3.  **Grace Window**: Prevents shutdown race conditions during the engine warmup phase by respecting a boot grace period.


## [FEAT-400] ROLE TOKEN (Multi‑LoRA Persona Switch)

**Status:** DESIGN
**Code:** [sync_chroma_dna.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/sync_chroma_dna.py#L74) — ROLE TOKEN (Multi‑LoRA Persona Switch).

**Logic:** A single special token (e.g., `<|PINKY|>`) is injected after the `PREVIOUS STAGE OUTPUT` and before the `USER PROMPT`. The hub interprets this token to switch the active LoRA adapter for the upcoming generation while preserving the KV‑cache built from the static prefix.

**Rationale:** Eliminates cache invalidation when swapping personalities, reduces latency, and enables a chat‑room‑like experience where different agents can “overhear” without resetting context.

**Mechanism:** A mapping table links each ROLE TOKEN to a LoRA adapter. The token is added to the tokenizer vocabulary if needed. During request processing the hub loads the specified LoRA before generating the final response.

**Refactor Strategy:** Update `loader.py` and `acme_lab.py` to recognize ROLE TOKENs and perform adapter switching. Add unit tests for cache integrity during token‑driven swaps.

## [FEAT-401] Semantic Annealing Pipeline

**Status:** DESIGN
**Code:** [src/debug/simulate_moe_pipeline.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/simulate_moe_pipeline.py#L4) — Semantic Annealing Pipeline.

**Logic:** Integrates background self-evaluation with online/offline human feedback. Ingested events and night dream cycles are verified by a background evaluator, while user chat corrections (online) or dashboard flags (offline) write persistent correction rules to resolve factual errors and feed the RAG correction loop.

**Rationale:** Decouples structural testing from qualitative validation, preventing fragile unit tests while providing forensic traceability. Employs semantic similarity checks (>0.85) to merge related insights, preventing database bloat once raw inputs are exhausted.

**Mechanism:** Evaluation worker `evaluate_rag.py` (triggered in `mass_scan.py`), validation output ledger `validation_ledger.jsonl`, user correction ledger `overrides.json` parsed via `cognitive_hub.py`, and rendering UI panels on `status.html`.

## [FEAT-402] Asymmetric Telemetry Probe (Failover Optimization)
**Status:** ACTIVE
**Code:** [HubProbe.py](https://github.com/kEnder242/Dev_Lab/blob/main/HubProbe.py#L5) — Asymmetric Telemetry Probe (Failover Optimization).
**Logic:** Differentiates between hard offline states (Connection Refused) and soft loading states (inference lag) to optimize the remote KENDER 4090 failover.
**Rationale:** Prevents premature failover during long-running tasks or loading peaks, while ensuring rapid re-connection when the primary host boots.
**Mechanism:** Strict 5-second check timeout, asymmetric cache (300s success, 15s failure), 180-second loading grace period, and dynamic interjections for turns exceeding 10 seconds of remote latency.

## [FEAT-403] Dream Pass Synthesis (Fine-Tuning Prep)
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L447) — Dream Pass Synthesis (Fine-Tuning Prep).
**Logic:** Structured dataset creation utilizing a specialized `[DREAM_PASS]` header on KENDER to synthesize raw, messy chat history into idealized instruction-response pairs for LoRA training.
**Rationale:** Standardizes weight training on high-signal logical constructs rather than noisy interactive chat.
**Mechanism:** Persona-locked generation prompts, Stage 2 regex-based output cleaning, and validation of dataset format prior to adapter training.

## [FEAT-404] Context Starvation Protocol & Abort Gate
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L559) — Context Starvation Protocol & Abort Gate.
**Logic:** Enforces a strict `[ERROR: CONTEXT_STARVED]` protocol when queries reference specific historical topics or GEM IDs while RAG context is empty and tools are unavailable. Traps the starvation token mid-stream in `_process_node_stream` to immediately cancel LLM generation, bypass downstream waterfall legs, and alert Foyer.
**Rationale:** Prevents small models (3B/7B) from hallucinating speculative facts, dates, or code structures when asked about unrecognized or unindexed historical projects. Without this abort gate, context-starved nodes generate plausible text that bleeds into subsequent waterfall reasoning legs and user output.
**Mechanism:** Dynamic injection of `CONTEXT_VALIDITY` in `loader.py` during tool-bound turns, token trapping in `cognitive_hub.py`, and mid-stream task cancellation.

## [FEAT-405] Gems-to-Notes Ground Truth Synthesis
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L1085) — Gems-to-Notes Ground Truth Synthesis.
**Logic:** Resolves vector search candidates from `long_term_wisdom` by opening target physical JSON note files (e.g. `2024_01.json`) and extracting the raw chronological text entry (summary, evidence, or synopsis) directly into the returned RAG context payload.
**Rationale:** Bridges vector embedding discovery anchors to actual physical note text. Without this ground truth bridge, RAG queries return only abstract document IDs or file paths, forcing LLMs to guess underlying historical validation details.
**Mechanism:** Physical file path resolution in `archive_node.py`, neighborhood expansion of adjacent entries, and structured `[ACQUISITION]` context payload formatting.

## [FEAT-406] Coherence Judge Evaluation Ledger & Retort
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1224) — Coherence Judge Evaluation Ledger & Retort.
**Logic:** Executes a post-generation critique loop where Pinky evaluates strategic reasoning for logic errors, slop, or contradictions using guided JSON decoding (`score`, `reasoning`, `slop_found`, `retort`). Captures `retort` in `turn_thought_trace["critique"]`, writes evaluations atomically to `.round_table_evals.json`, and dispatches the retort directly to the UI chat stream under "Pinky (Coherence Critic)".
**Rationale:** Establishes automated peer evaluation of strategic LLM output, surfacing logic gaps, logging historical quality metrics over time, and presenting immediate critique feedback to the user.
**Mechanism:** Guided decoding schema in `cognitive_hub.py` (`evaluate_grounding`), atomic file replace (`.tmp`), and `execute_dispatch` terminal summary broadcast.

## [FEAT-407] Tag-Delimited Grounding Isolation (<historical_record>)
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1077) — Tag-Delimited Grounding Isolation (<historical_record>).
**Logic:** Wraps RAG retrieval evidence within `<historical_record>` XML boundary tags during `HISTORICAL`, `FORENSIC`, and `TECHNICAL` turns, injecting a strict `GROUNDING_PROTOCOL` instruction restricting generation exclusively to tagged evidence.
**Rationale:** Protects against context leakage between historical query briefs and live operational parameters (such as current OS runtime, host CPU/GPU hardware, or active ports). Without XML boundary tags, small models mix past historical events with present-day runtime state.
**Mechanism:** Conditional string wrapping and positive grounding guidance injection in `cognitive_hub.py` (`_process_node_stream` at line 1077).

## [FEAT-408] Tool-Driven Waterfall Cascade
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L469) — Tool-Driven Waterfall Cascade.
**Logic:** Dynamically queries active resident MCP tools via `_get_node_tools` during multi-leg waterfall execution (`_run_brain_leg`), passing active tool definitions to remote reasoners instead of empty tool lists.
**Rationale:** Enables downstream reasoning models (Brain/Deep Thought) to execute active tools when handling complex queries. Without dynamic tool passing, remote nodes remain context-starved and cannot query internal memory or telemetry servers.
**Mechanism:** `_get_node_tools` introspection in `cognitive_hub.py`, tool list injection into `_process_node_stream`.

## [FEAT-409] WYWO Vibe Routing & Standup Synthesis
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L964) — WYWO Vibe Routing & Standup Synthesis.
**Logic:** Classifies casual recall and status-check queries into the `WYWO` (While You Were Out) vibe, automatically querying recent nightly dialogue records (`nightly_dialogue.json`) and subconscious dream wisdom from the vector archive to synthesize a high-density standup briefing.
**Rationale:** Provides structured, automated retrieval of overnight self-reflection and subconscious debate results when the user resumes interaction. Without this vibe classification, status queries route to standard casual banter without surfacing overnight progress.
**Mechanism:** Triage prompt rule 8 in `lab_node.py`, context building in `cognitive_hub.py` (`process_query`), and `[MODE]: STANDUP` behavioral guidance.

## [FEAT-410] Adaptive Two-Tier RAG Compass
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L990) — Adaptive Two-Tier RAG Compass.
**Logic:** Implements a two-tier resolution strategy for archive queries: Tier 1 matches internal entry `date` attributes where present; Tier 2 falls back to filename range bounds (`2016_2019.json`) for un-timestamped legacy notes. Dynamically expands candidate selection when target matches yield fewer than 2 entries.
**Rationale:** Eliminates context pollution from arbitrary +-1 year range hacks while preserving temporal boundaries for modern timestamped entries and safely handling early un-timestamped archives.
**Mechanism:** Year parsing and Gaussian temporal decay weighting in `archive_node.py` (`get_context`), candidate sorting via RRF score * temporal weight.

## [FEAT-411] Structured Append-Only Tool Log Archive
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L643) — Structured Append-Only Tool Log Archive.
**Logic:** Records tool executions to an append-only workspace file (`tool_log.md`) with timestamps, node identifiers, parameters, and clickable `file:///` links, streaming execution payloads via WebSockets to client UI cards.
**Rationale:** Provides complete auditability of tool invocations without polluting the active LLM chat context window or mutating workspace whiteboard state.
**Mechanism:** `append_to_tool_log` in `loader.py`, telemetry queue worker thread, and `window.renderToolLogEntry` in `intercom_v2.js`.

## [FEAT-412] Connection-Aware Idle Hibernation Deferral
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L1191) — Connection-Aware Idle Hibernation Deferral.
**Logic:** Polls active Foyer client WebSocket connections before initiating VRAM hibernation, doubling the default AFK timeout (to 600s) and extending idle grace periods (+300s) while active browser sessions remain open.
**Rationale:** Prevents jarring model unloading and cold-start latency spikes while an engineer is actively interacting with or viewing the web dashboard.
**Mechanism:** Client connection counter in `foyer/router.py` (`delayed_shutdown`), status check deferral in `acme_lab.py`.

## [FEAT-413] Decoupled Queue Drainer & Node Boot Mutex
**Status:** ACTIVE
**Code:** [src/tests/test_v5_stabilization.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_v5_stabilization.py#L70) — Decoupled Queue Drainer & Node Boot Mutex.
**Logic:** Separates request queue processing into an asynchronous background loop with node-level initialization locks, preventing race conditions during cold node boots and damping casual routing penalties.
**Rationale:** Solves queue stalls and socket deadlocks when multiple user or background requests arrive during node cold starts.
**Mechanism:** Async queue drainer task in `foyer/router.py`, initialization mutex per resident node.

## [FEAT-414] MoE+ Latency-Hiding Telemetry Stack & Preamble Fill
**Status:** ACTIVE
**Code:** [src/debug/bench_moe_plus.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/bench_moe_plus.py#L67) — MoE+ Latency-Hiding Telemetry Stack & Preamble Fill.
**Logic:** Overlaps intent triage, RAG retrieval, and workspace gathering with model warmup latency, streaming Pinky preamble tokens to fill the air while remote compute engines (KENDER 4090 / vLLM / Brain) ignite or load KV cache. Streams multi-stage latency gauges via Prometheus on port 8010.
**Rationale:** Prevents 3–10 seconds of dead silence during remote GPU model ignition or heavy reasoning steps, providing continuous feedback and microsecond-level telemetry to Prometheus/Grafana.
**Mechanism:** `benchmark_routing` in `bench_moe_plus.py`, Prometheus gauge metrics on port 8010, concurrent preamble streaming in `cognitive_hub.py`.

## [FEAT-415] Asynchronous Non-Blocking Engine Health Gate
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L313) — Asynchronous Non-Blocking Engine Health Gate.
**Logic:** Offloads synchronous HTTP engine health check probes during node initialization to the asyncio loop executor (`loop.run_in_executor`), preventing network latency or remote host hangs from blocking the main event loop.
**Rationale:** Prevents the main event loop from freezing when checking remote compute node health (e.g. KENDER over Tailscale/LAN). Without executor offloading, network timeouts block all local WebSocket and HTTP handling.
**Mechanism:** `loop.run_in_executor` HTTP check in `loader.py` (`ping_engine`), non-blocking health caching with 15s failure TTL.

## [FEAT-416] Single-Epoch Nightly Refinement Sweeper & Sparse Daytime Nibbler Timer
**Status:** ACTIVE
**Code:** [field_notes/nibble_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/nibble_v2.py#L438) — Sparse Daytime Oneshot Nibbler; [HomeLabAI/src/infra/nightly_forge.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/nightly_forge.py#L1) — Nightly Forge Conveyor Belt.
**Logic:** Executes note nibbling in sparse daytime oneshot batches via Linux `systemd` (`field-notes-nibbler.timer` firing every 30 min at `:00,:30`, quiet `02:00–05:59` per `[INS-051]`, invoking `nibble_v2.py` with native default `limit=2` and Foyer WS `:8765` preemption via `should_yield()`), permanently retiring the legacy `mass_scan.py` continuous scanning daemon per SPR-112.1 & SPR-116.21. The overnight forge preserves a 30-minute quiet thermal soak and memory settlement window (02:00–02:30 AM) with dual swap flushing (`flush_swap_residency` and `flush_host_swap`), leaving the 03:00–06:00 AM window clean for subconscious dreaming, wisdom refinement, and morning watchdog verification.
**Rationale:** Prevents background mass scanning from thrashing host memory or conflicting with overnight maintenance or interactive lab usage, letting Linux `systemd` timers own schedule boundaries cleanly without in-process daemon loops or locks.
**Mechanism:** `field-notes-nibbler.timer` + `field-notes-nibbler.service` (`Type=oneshot` → `field_notes/nibble_v2.py`), `field-notes-nightly.timer`, `field-notes-nightly.service`, and `flush_host_swap()`.

## [FEAT-417] Consolidated Universal Error Trap & Live System Console Stream (`#sys-console`)
**Status:** ACTIVE
**Code:** [field_notes/script.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/script.js#L30) — Consolidated Universal Error Trap & Live System Console Stream (`#sys-.
**Logic:** Consolidates site-wide JavaScript error trapping into `script.js` using `window.onerror` and `window.addEventListener('unhandledrejection')`. If a `#sys-console` element is present on the page (e.g. `status.html`, `files.html`), error payloads are automatically formatted with timestamps and file location and streamed in live terminal red (`#ff3b30`) directly to the console. On pages where UI space is constrained (e.g. `intercom.html`, `stories.html`), errors are logged cleanly without taking up DOM UI space.
**Rationale:** Eliminates hidden silent JavaScript failures across static site pages, surfacing live diagnostic tracebacks directly in the user interface.
**Mechanism:** `window.onerror` and `unhandledrejection` handlers in `field_notes/script.js`.

## [FEAT-418] The Symmetrical Interest Cascade (Lead Speaker + Interjection Threshold)
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1046) — The Symmetrical Interest Cascade (Lead Speaker + Interjection Threshol.
**Logic:** Establishes a symmetrical 2-variable formula for multi-agent interaction:
  1. `addressed_to` determines **Lead Speaker (Turn 1)**:
     - `"PINKY"` / `"NONE"` -> Pinky leads Turn 1.
     - `"BRAIN"` -> Brain leads Turn 1.
     - `"MICE"` -> Pinky & Brain both lead Turn 1.
  2. `current_interest > 0.5` determines **Partner Interjection (Turn 2)**:
     - If Pinky led Turn 1 and `current_interest > 0.5`, Brain interjects on Turn 2 with technical ground truth.
     - If Brain led Turn 1 and `current_interest > 0.5`, Pinky interjects on Turn 2 with an intuitive foil quip.
  3. Grounding Triage so casual greetings ("what's up", "hey", "hi") evaluate as `vibe: "CASUAL"`, `addressed_to: "PINKY"`, and `importance: 0.1`.
**Rationale:** Formulas decouple explicit speaker expectations (Lead Speaker) from ambient overhearing (Partner Interjection), eliminating awkward warm-up delays for casual quips while allowing emergent Round Table interjections whenever interest is high.
**Mechanism:** Lead/Partner turn loop in `cognitive_hub.py`, `triage_schema` with `addressed_to` enum (`NONE`, `PINKY`, `BRAIN`, `MICE`), and `current_interest` interjection threshold.

## [FEAT-428] Exponential Backoff & Cooldown State Engine
**Status:** ACTIVE
**Code:** [field_notes/nibble_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/nibble_v2.py#L91) — Exponential Backoff & Cooldown State Engine.
**Logic:** Implements a progressive 3-tier backoff engine for background archive processing (`scan_queue.py` & `nibble_v2.py`). When yielding due to memory pressure (`available_ram < 1.5 GB`), load average (`load_avg > 2.0`), or non-IDLE logical state, the worker transitions through progressive sleep delays (15s -> 60s -> 15m `COOLDOWN` window).
**Rationale:** Eliminates tight-loop log spam and sentinel polling hammering when host memory or load stays constrained for extended periods.
**Mechanism:** `consecutive_yields` counter and `COOLDOWN` state in `scan_queue.py` and `nibble_v2.py` (`should_yield`).

## [FEAT-429] Poison Chunk Quarantine Protocol
**Status:** ACTIVE
**Code:** [field_notes/scan_queue.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/scan_queue.py#L172) — Poison Chunk Quarantine Protocol.
**Logic:** Automatically quarantines archive note chunks that encounter repeated execution failures (3 consecutive context length, JSON parsing, or API errors). Flagged chunks are tagged as `QUARANTINED` in `chunk_state.json` and isolated from immediate queue sweeps.
**Rationale:** Prevents a single corrupted or oversize note file from trapping background workers in an infinite fail-retry loop that hammers host CPU and LLM inference endpoints.
**Mechanism:** Failure counter, `QUARANTINED` status tag in `chunk_state.json`, and automatic queue bypass in `scan_queue.py`.

## [FEAT-430] Foyer C-Arena Heap Trimming Sentinel
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L397) — Foyer C-Arena Heap Trimming Sentinel.
**Logic:** Executes periodic glibc heap trimming (`ctypes.CDLL('libc.so.6').malloc_trim(0)`) in Foyer's idle cleanup loop and request completion hooks (`router.py`).
**Rationale:** Prevents PyTorch tensor allocation fragmentation and CPython memory arena bloat from inflating `acme_foyer_v5` process RSS footprint over long uptimes.
**Mechanism:** `malloc_trim(0)` invocation in `delayed_shutdown` and post-request cleanup handlers in `foyer/router.py`.

## [FEAT-431] GigaToken Remote Synthesis Gate (Stretch Goal)
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L512) — GigaToken Remote Synthesis Gate (Stretch Goal).
**Logic:** Bypasses local context token clamping when routing deep historical research queries (`vibe: "DEEP_RESEARCH"`) to remote compute engines or external cloud endpoints (KENDER / Gemini / DeepSeek). Packages up to 32K–64K tokens of raw multi-year archive notes while maintaining 16K safety limits for local RTX 2080 Ti VRAM.
**Rationale:** Maximizes synthesis quality for multi-year retrospective queries on high-memory remote endpoints without triggering local VRAM OOM errors.
**Mechanism:** `is_remote_endpoint` check and context window scaler in `archive_node.py` and `cognitive_hub.py`.

## [FEAT-432] HyDE Local RAG Preprocessor (Backlog)
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L266) — HyDE Local RAG Preprocessor (Backlog).
**Logic:** Implements Hypothetical Document Embeddings ([arXiv:2212.10496](https://arxiv.org/abs/2212.10496)) using Pinky's live streaming preamble roleplay as the hypothesis generator. Pinky's spoken intuitive hypothesis ("Egad Brain, I bet Glibc C-arenas are caching PyTorch allocations!") streams to the UI as preamble text while being vectorized into ChromaDB to retrieve target BKMs with 95%+ precision.
**Rationale:** Dramatically increases vector retrieval precision for short interrogative queries against dense BKM technical notes without extra background LLM latency or cloud API keys.
**Mechanism:** Open hypothesis streaming in `cognitive_hub.py` and pre-search vectorization in `archive_node.py`.

## [FEAT-433] Asynchronous Sanity Critic Protocol
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L249) — Asynchronous Sanity Critic Protocol.
**Logic:** Fires a non-blocking background evaluator (`asyncio.create_task`) after initial turn response streaming completes. Evaluates response accuracy against historical BKMs, broadcasting a `sanity_check` WebSocket payload to render a live **"🛡️ Sanity Verified"** badge on Intercom chat cards.
**Rationale:** Provides rigorous factual verification and hallucination detection without adding latency to the user's initial streaming response.
**Mechanism:** Non-blocking async evaluator task in `cognitive_hub.py` and live badge renderer in `intercom_v2.js`.

## [FEAT-435] Evergreen Career Compass Memory Ledger
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L41) — Evergreen Career Compass Memory Ledger.
**Logic:** Establishes an authoritative 6-era memory ledger (`data/career_compass.json`) compiled from verified resume ground truth. Tier 1 Anchor Map (<300 tokens) is injected into `BicameralNode` system prompt bedrock (`loader.py`), while Tier 2 Keyword Mesh scales micro-details infinitely on disk and ChromaDB RAG.
**Rationale:** Grounds Pinky and Brain in 18 years of technical history (PCIe validation bring-up, Redfish, PECI, MCTP, Intel VISA signal trace) without inflating system prompt token context.
**Mechanism:** `data/career_compass.json` Tier 1 Anchor Map, `BicameralNode` prompt bedrock in `loader.py`, and `test_career_compass_bedrock.py` token ceiling assertion (<350 tokens).

## [FEAT-436] Unified Intent-HyDE Pre-Reflection Engine
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L758) — Unified Intent-HyDE Pre-Reflection Engine.
**Logic:** Refactors the triage loop in `cognitive_hub.py` to execute a single 150-token Pre-Reflection pass. Outputs Inferred Intent (*"I think the user is trying to say..."*), Triage Routing (`addressed_to`, `vibe`, `importance`), and HyDE Synthesis vector in a single pass. Includes a short-circuit early-exit for simple greetings (`"hi"`, `"hey"`) in <15 tokens (~50ms) as `PINKY CASUAL 0.1`.
**Rationale:** Eliminates redundant LLM passes, resolves intent/nuance for historical retrospective queries, and reduces casual greeting latency to under 50ms.
**Mechanism:** `prereflection_triage_result` JSON schema, greeting short-circuit check, and unified execution loop in `cognitive_hub.py`.

## [FEAT-437] 3-Tier HyDE Failover Cascade & Dynamic Feedback Loop
**Status:** COMPLETED (Commit `37a1f59`)
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L76) — 3-Tier HyDE Failover Cascade & Dynamic Feedback Loop.
**Logic:** Augments the 3-tier HyDE failover cascade for ChromaDB KB vector search (`archive_node.py` & `cognitive_hub.py`):
  1. `DEEP_THOUGHT_REMOTE` (Tier 1): High-precision HyDE vector synthesized on KENDER 4090 based on the 4-Domain HyDE Map Contract.
  2. `PINKY_LOCAL_VLLM` (Tier 2): Local vLLM Llama 3.2 3B AWQ backup HyDE generator when Kender is offline.
  3. `DIRECT_RAW_QUERY` / `NON_MATCH_BYPASS` (Tier 3): Zero-dependency raw query fallback floor.
  BKM-015 Compliance & Dynamic Loop: Zero hardcoded keyword arrays or pre-baked HyDE lists. Reads the dynamic keyword mesh directly from `data/career_compass.json` (populated by `mass_scan.py` FEAT-438), closing the feedback loop between the 18-year archive scanner and HyDE vector synthesis. If the judge/triage determines a query does not match the 4 KB domains (e.g. casual turn), HyDE synthesis evaluates to empty `""`, bypassing ChromaDB retrieval without forcing a hallucinated vector.
  Taxonomy: Distinguishes between **KB** (`artifact_vault`, `journal_kb`, `lab_journal` — distilled information and 18-year archive) and **DNA** (`behavioral_dna`, `feature_dna` — system building rules and SRE playbooks).
**Rationale:** Guarantees uninterrupted high-precision KB vector retrieval across remote/local nodes while upholding BKM-015 judge-driven clean exits for casual turns and dynamic prompt learning.
**Mechanism:** `resolve_hyde_vector` 3-tier cascade, `_load_hyde_synthesis_prompt` dynamic loader from `career_compass.json`, `hyde_vector_text` parameter in `archive_node.get_context`, and `test_feat437_resolve_hyde_vector.py`.

## [FEAT-438] Nightly Continuous Burn Map Synthesizer Integration
**Status:** COMPLETED
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L108) — Nightly Continuous Burn Map Synthesizer Integration.
**Logic:** Integrates `synthesize_career_mesh()` into the background scanner pipeline (`mass_scan.py`). Step 6 TLC scans raw note gems and `resume.txt` to continuously enrich `data/career_compass.json` Tier 2 Keyword Mesh without modifying Tier 1 Bedrock. Feeds directly into FEAT-437 HyDE prompt synthesis.
**Rationale:** Allows 18-year archive processing and newly discovered technical terms to scale infinitely on disk and vector RAG while keeping system prompt context strictly under 300 tokens.
**Mechanism:** `synthesize_career_mesh()` in `field_notes/mass_scan.py`, atomic write swap, and `test_tier_1_token_ceiling` validation.

## [FEAT-439] M5 Air MLX Offloading & Async Sanity Judge Protocol
**Status:** ACTIVE
**Code:** [src/nodes/mlx_judge_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/mlx_judge_node.py#L39) — M5 Air MLX Offloading & Async Sanity Judge Protocol.
**Logic:** Integrates Node 3 (M5 MacBook Air 32GB Unified Memory / Apple MLX Framework on port 8090) into the Round Table topology as an Asynchronous Sanity Judge & GigaToken Node. Evaluates full 256K context turn traces asynchronously in the background without delaying initial response streaming.
**Rationale:** Enables un-truncated 256K context evaluation on Apple MLX unified memory with a two-lane feedback loop (Factual -> ChromaDB `:8001`; Style -> `cli_voice_v1` LoRA dataset).
**Mechanism:** `src/nodes/mlx_judge_node.py`, `MLXAsyncJudge` driver, `[LAB-010]` infrastructure registration, and `test_mlx_judge_node.py`.

---

## [FEAT-440] Taxonomy Separation: Agent DNA vs. User Work History
**Status:** ACTIVE
**Code:** [src/tests/delegate.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/delegate.py#L144) — Taxonomy Separation: Agent DNA vs. User Work History.
**Logic:** Separates system/behavioral instructions (behavioral_dna, feature_dna) from historical user pedigree (career_ledger, artifact_vault, lab_journal) across ChromaDB collections.
**Rationale:** Prevents context bleeding between internal cognitive prompts and 18-year career work history.
**Mechanism:** 5 distinct ChromaDB collections on port 8001, populated via index_artifacts_to_rag.py and index_resume_to_rag.py.

## [FEAT-441] ChromaDB Multi-Collection Cosine Reranker
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1117) — ChromaDB Multi-Collection Cosine Reranker.
**Logic:** get_context() in archive_node.py queries all 5 ChromaDB collections in parallel via asyncio.gather and applies a unified cosine distance filter (<0.45 cutoff) and distance-based sorting.
**Rationale:** Delivers high-precision context retrieval with domain-badged metadata ([ARTIFACT], [CAREER], [BEHAVIORAL_DNA], [FEATURE_DNA], [LAB_JOURNAL]) across heterogeneous document stores.
**Mechanism:** Parallel async HTTP queries, distance sorting, domain badge formatting in archive_node.py.

---

## [FEAT-442] Query Pre-Flight Refinement (QPR) & HyDE Synergy
**Status:** PROPOSED (Sprint 44 Story 6)
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L11) — Query Pre-Flight Refinement (QPR) & HyDE Synergy.
**Logic:** Pre-retrieval query de-noising in `cognitive_hub.py` prior to ChromaDB vector search. Translates vague or noisy human queries into domain-specific indexing terms while preserving original query as fallback if top vector similarity < 0.70.
**Rationale:** Prevents semantic dilution and false-premise noise from degrading vector recall and HyDE hypothetical document generation.
**Mechanism:** `cognitive_hub.py` pre-retrieval hook, similarity threshold sentinel, and `test_qpr_hyde.py`.

---

## [FEAT-443] Premise-Aware RAG-EVAL (PAR-Eval) & Valid Refusal Scoring
**Status:** PROPOSED (Sprint 44 Story 7)
**Code:** [src/nodes/mlx_judge_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/mlx_judge_node.py#L42) — Premise-Aware RAG-EVAL (PAR-Eval) & Valid Refusal Scoring.
**Logic:** Upgrades `MLXAsyncJudge` with structured refusal payload `{ "refusal": true, "reason": "PREMISE_MISMATCH" }`. Enhances 5x5 benchmark harness (`uber_5x5.py`) to intercept validated refusals ("Jason did not perform GPU VRAM work at Intel") and score them as **5/5 PASS**.
**Rationale:** Replaces GIGO benchmark failures with true intelligence verification—validating that system pushes back on false premises instead of hallucinating.
**Mechanism:** `mlx_judge_node.py` refusal schema, `uber_5x5.py` score interceptor, and `test_par_eval_scoring.py`.

---

## [FEAT-444] Judicial Backpressure Ledger & Stream Integration
**Status:** PROPOSED (Sprint 44 Story 8)
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1024) — Judicial Backpressure Ledger & Stream Integration.
**Logic:** Streams M5 Judge evaluation findings and design critiques to `/field_notes/data/judge_backpressure.jsonl`. Renders `Amber [JUDGE]` badges on `status.html` interleaved timeline and compiles curated design ledger `JUDGE_FIELD_LEDGER.md`.
**Rationale:** Provides an automated backpressure feedback channel for system friction, bad queries, and script constraints without blocking live UI response streaming.
**Mechanism:** `judge_backpressure.jsonl` writer in `router.py`, `status.html` badge renderer, and `generate_judge_ledger.py`.

---

## [FEAT-447] Dynamic Cosine Distance Calibration & RAG Fallback Telemetry
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L636) — Dynamic Cosine Distance Calibration & RAG Fallback Telemetry.
**Logic:** Calibrates vector similarity cutoff threshold in `archive_node.get_context()` from static 0.45 to dynamic 0.55 (matched to `all-MiniLM-L6-v2` embeddings). Logs RAG collection hit rates, candidates found, HyDE fallback events, and distance thresholds to `status.json`.
**Rationale:** Prevents valid semantic matches from being dropped by overly tight 0.45 distance cutoffs while providing real-time vector engine health telemetry to the status center.
**Mechanism:** `DISTANCE_THRESHOLD = 0.55` and `_log_rag_telemetry()` in `archive_node.py`, atomic write to `status.json`.

---

## [FEAT-448] Tri-Field Gem Schema & Self-RAG Refinement
**Status:** ACTIVE
**Code:** [field_notes/refine_gem.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/refine_gem.py#L225) — Tri-Field Gem Schema & Self-RAG Refinement.
**Logic:** Upgrades the BKM gem extraction prompt and schema in `refine_gem.py` to extract `summary`, `trigger_context`, `technical_gem`, and `anchors` (3–6 exact technical acronyms). Grounded in Self-RAG ([arXiv:2310.11511](https://arxiv.org/abs/2310.11511)) and Query2Doc ([arXiv:2303.07678](https://arxiv.org/abs/2303.07678)).
**Rationale:** Structures historical knowledge into rich hypothetical problem scenarios and dense hardware tokens, enabling Pinky's Stage 2 HyDE expansion to prime vector search with >95% cosine precision.
**Mechanism:** `refine_gem.py` Tri-Field prompt, `distill_journal_ledger()` bridge in `mass_scan.py`, `test_forge_distillation_unit.py`.

---

## [FEAT-450] Maximal Marginal Relevance (MMR) Utility Re-Ranking
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L637) — Maximal Marginal Relevance (MMR) Utility Re-Ranking.
**Logic:** Implements utility-based diversity re-ranking over multi-collection ChromaDB candidates using Jaccard word-overlap penalties ($\lambda=0.7$). Grounded in Agentic-R ([arXiv:2601.11888](https://arxiv.org/abs/2601.11888)).
**Rationale:** Eliminates redundant semantic near-duplicates and promotes orthogonal technical nuggets (exact MSR registers, script arguments, command outputs) into top context slots.
**Mechanism:** `compute_mmr_ranking()` in `src/nodes/archive_node.py`, `test_agentic_r_retrieval.py`.

---

## [FEAT-451] Autonomous Grep-Gated RiR Search Pivot
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L679) — Autonomous Grep-Gated RiR Search Pivot.
**Logic:** Executes an autonomous search pivot using fast Ripgrep across `field_notes/data/` and raw archives when ChromaDB vector distance exceeds $0.50$ or returns zero results. Extracts hardware tokens and injects line-level evidence. Grounded in Agentic-R ([arXiv:2601.11888](https://arxiv.org/abs/2601.11888)).
**Rationale:** Prevents retrieval failure on rare hardware tokens or new register definitions where embeddings alone produce weak distance scores.
**Mechanism:** `execute_grep_search_pivot()` in `src/nodes/archive_node.py`, `test_agentic_r_retrieval.py`.

---

## [LAB-090] SSH OOM Immunity Sentinel
**Status:** COMPLETED (Sprint 50)
**Code:** *none found (documented only)*
**Logic:** Configures systemd service override for `sshd.service` with `OOMScoreAdjust=-1000`, `MemoryMin=256M`, and `CPUSchedulingPolicy=rr`.
**Rationale:** Guarantees that SSH and remote VSCode tunnel sessions are never killed or swap-frozen during extreme host RAM pressure.
**Mechanism:** `/etc/systemd/system/sshd.service.d/override.conf` or user systemd override unit.

---

## [LAB-091] Kernel SysRq Emergency Protocol
**Status:** COMPLETED (Sprint 50)
**Code:** *none found (documented only)*
**Logic:** Enables kernel-level SysRq magic key interface (`kernel.sysrq = 1`).
**Rationale:** Provides an out-of-band emergency mechanism to safely sync disks (`echo s > /proc/sysrq-trigger`) and trigger instant kernel reboot (`echo b`) during hard userland freezes.
**Mechanism:** `/etc/sysctl.d/99-sysrq.conf` sysctl configuration.

---

## [LAB-092] Proactive Memory Kicker (EarlyOOM Sentinel)
**Status:** COMPLETED (Sprint 50)
**Code:** *none found (documented only)*
**Logic:** Deploys `earlyoom` with 5% RAM and 10% Swap thresholds.
**Rationale:** Terminates runaway background Python memory consumers *before* host swap space thrashing locks the OS and I/O bus.
**Mechanism:** `earlyoom` system service configuration.

---

## [FEAT-425] Standalone WebSocket RSS Memory Profiler
**Status:** COMPLETED (Sprint 50)
**Code:** [src/forge/dream_voice_FAST.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/dream_voice_FAST.py#L32) — Standalone WebSocket RSS Memory Profiler.
**Logic:** Creates `psutil` profiling harness `HomeLabAI/src/infra/profile_ws_memory.py` measuring memory footprint during live WebSocket PCM audio streaming.
**Rationale:** Isolates exact RSS memory overhead added by WebSockets vs LLM KV-cache allocations.
**Mechanism:** `profile_ws_memory.py` harness with `status.json` reporting.

---

## [FEAT-426] Intercom Loopback & Origin Security Guard
**Status:** COMPLETED (Sprint 50)
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L887) — Intercom Loopback & Origin Security Guard.
**Logic:** Hardens `intercom_v2.js` and `lab-attendant` with explicit `127.0.0.1` loopback binding, origin header validation, and `X-Lab-Key` token checks.
**Rationale:** Prevents unauthorized cross-origin WebSocket connections while ensuring local development uses secure loopback IPC.
**Mechanism:** `intercom_v2.js` and `attendant.py` WebSocket handler.

---

## [FEAT-427] Audio PCM Stream Buffer Sentinel
**Status:** COMPLETED (Sprint 50)
**Code:** [field_notes/jellyfin_autotune.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/jellyfin_autotune.py#L4) — Audio PCM Stream Buffer Sentinel.
**Logic:** Implements a strict ring-buffer cap on Float32 $\rightarrow$ Int16 PCM audio downsampling in `intercom_v2.js`.
**Rationale:** Prevents unmanaged memory growth in browser heap and backend WebSockets during long speech turns.
**Mechanism:** `intercom_v2.js` PCM buffer clamp.

---

## [FEAT-550] Real-Time PCM Audio Stream Memory Benchmark
**Status:** COMPLETED (Sprint 50)
**Code:** [field_notes/nibble_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/nibble_v2.py#L91) — Real-Time PCM Audio Stream Memory Benchmark.
**Logic:** Creates `HomeLabAI/src/tests/test_live_audio_memory_benchmark.py` to stream simulated Float32 $\rightarrow$ Int16 PCM audio buffers to `lab-attendant` while profiling `psutil` RSS RAM and vLLM KV-cache utilization.
**Rationale:** Closes the gap between integration tests (which stub audio) and live `intercom.html` usage, verifying true memory footprint during real-time speech interaction.
**Mechanism:** `test_live_audio_memory_benchmark.py` harness and `status.json` telemetry logging.

---

## [LAB-093] Lab-Attendant Cgroup Memory Sentinel
**Status:** COMPLETED (Sprint 50)
**Code:** *none found (documented only)*
**Logic:** Configures `MemoryMax=4G` and `ManagedOOMPreference=kill` in `lab-attendant.service`.
**Rationale:** Ensures that if `lab-attendant` or audio stream buffers experience memory pressure, systemd isolates and terminates only `lab-attendant`, keeping host OS, SSH, and other services 100% online.
**Mechanism:** `lab-attendant.service` systemd unit configuration.

---

## [FEAT-551] Foyer Disconnect Memory Reclaim Sentinel
**Status:** COMPLETED (Sprint 50)
**Code:** [src/tests/test_live_audio_memory_benchmark.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_live_audio_memory_benchmark.py#L3) — Foyer Disconnect Memory Reclaim Sentinel.
**Logic:** Implements explicit `on_close()` cleanup handlers in `attendant.py` and `ear_node.py` triggering `gc.collect()` and audio buffer flushing upon WebSocket disconnect.
**Rationale:** Prevents memory accumulation and orphan audio buffer leaks across multiple browser reloads or tab closures.
**Mechanism:** `on_close()` handler in `attendant.py` and garbage collection sentinel.

---

## [FEAT-552] Automated Delegation Retrospective & Friction Audit Stage
**Status:** COMPLETED (Sprint 50)
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L397) — Automated Delegation Retrospective & Friction Audit Stage.
**Logic:** Creates `HomeLabAI/src/infra/delegate_retrospective.py` and wires `--retrospective` flag into `delegate.py`. Automatically parses `/tmp/delegate_story_*.log`, queries REST session metrics (`tokens`, `time`, `child_sessions`), compares prompt target paths vs `git diff` actuals to detect path search thrash, and synthesizes a Delegation Friction Ledger artifact for user review and sign-off.
**Rationale:** Eliminates manual friction accounting, automatically capturing prompt path mismatches and provider 503 fallbacks at the end of every heads-down execution segment.
**Mechanism:** `delegate_retrospective.py` parser, `delegate.py --retrospective` CLI integration, and `DELEGATION_RETROSPECTIVE.md` report synthesizer.

---

## [FEAT-553] EarlyOOM Telemetry & Neural Pager Hook
**Status:** COMPLETED (Sprint 50)
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L512) — EarlyOOM Telemetry & Neural Pager Hook.
**Logic:** Configures `earlyoom` with an executive notification hook (`earlyoom_pager_notifier.sh`) that writes structured `CRITICAL` telemetry events to `field_notes/data/pager_activity.json` whenever an OOM termination occurs.
**Rationale:** Captures the exact "WHY" behind every OOM kill (killed PID, process command, RAM/swap free percentages, and OOM score) for real-time visibility on `pager.html` and `status.html` without dropping SSH connections.
**Mechanism:** `earlyoom_pager_notifier.sh` script, `earlyoom` SystemD drop-in environment hook, and `pager_activity.json` event log.

---

## [LAB-100] CPU Max Scaling Frequency Cap (3.5 GHz)
**Status:** COMPLETED (Sprint 53)
**Code:** *none found (documented only)*
**Logic:** Caps max scaling frequency across all 8 CPU cores to 3.5 GHz via `/etc/systemd/system/cap-cpu-freq.service` and `/sys/devices/system/cpu/cpu*/cpufreq/scaling_max_freq`.
**Rationale:** Prevents peak 3.9 GHz thermal throttling events and hardware THERMTRIP trips.
**Mechanism:** `cap-cpu-freq.service` systemd unit and sysfs scaling parameters.

## [LAB-101] Kernel Panic Auto-Reset & Hung Task GRUB Configuration
**Status:** COMPLETED (Sprint 53)
**Code:** *none found (documented only)*
**Logic:** Configures `kernel.hung_task_panic=1 panic=10` in `/etc/default/grub` and compiles via `update-grub`.
**Rationale:** Converts silent hardware lockups into captured kernel panic tracebacks written to disk, auto-rebooting after 10s.
**Mechanism:** `/etc/default/grub` configuration and `sysctl` kernel parameters.

## [LAB-102] ZFS ARC Max Memory Cap (1.0 GiB)
**Status:** COMPLETED (Sprint 53)
**Code:** *none found (documented only)*
**Logic:** Sets `zfs_arc_max=1073741824` in `/etc/modprobe.d/zfs.conf` and live kernel parameter `/sys/module/zfs/parameters/zfs_arc_max`.
**Rationale:** Empirically verified via `arcstat` (98-100% metadata hit rate). Immediately reclaims **2.4 GiB physical DRAM** from disk cache (Available RAM increased from 3.5 GiB $\rightarrow$ 5.9 GiB) to guarantee allocation headroom for PyTorch, vLLM, and agent loops.
**Mechanism:** `/etc/modprobe.d/zfs.conf` options file and ZFS kernel module parameter.

## [LAB-103] Service Cgroup Memory Limits (`opencode-core` & `lab-attendant`)
**Status:** COMPLETED (Sprint 53)
**Code:** *none found (documented only)*
**Logic:** Configures drop-in systemd cgroup limits for `opencode-core.service` (`MemoryHigh=3.0G`, `MemoryMax=3.5G`) and `lab-attendant.service` (`MemoryHigh=1.5G`, `MemoryMax=2.0G`).
**Rationale:** Enforces strict memory budgets per service so an agent indexing burst or audio stream buffer spike cannot starve host DRAM or trigger host-wide thrashing.
**Mechanism:** Systemd drop-in configuration files `/etc/systemd/system/*.service.d/50-memory-limit.conf`.

## [LAB-104] OpenCode Scale-to-Zero Wake-on-Touch SystemD Gateway
**Status:** COMPLETED
**Code:** *none found (documented only)*
**Logic:** Configures `opencode.socket` (`0.0.0.0:4096`) and `opencode-proxy.service` with `TriggerLimitIntervalSec=0` and `--exit-idle-time=45m`.
**Rationale:** Allows OpenCode REST engine to scale down to zero when idle (0% CPU/DRAM), automatically waking up in 200ms when `delegate.py` or a browser touches port 4096.
**Mechanism:** `~/.config/systemd/user/opencode.socket`, `opencode-proxy.service`, and `delegate.py wake_web_ui()`.

---

## [FEAT-554] Pinky LoRA HyDE Inversion & Dynamic Domain Mapping
**Status:** COMPLETED (Sprint 54)
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L76) — Pinky LoRA HyDE Inversion & Dynamic Domain Mapping.
**Logic:** Inverts `resolve_hyde_vector()` so Pinky's local vLLM pass (holding fine-tuned `cli_voice_v1` LoRA weights) acts as Tier 1 HyDE generator, with Kender `deep_think` as Tier 2 fallback. Moves synthesis prompts and 4-domain terms into `HomeLabAI/src/data/hyde_domain_map.json` loaded dynamically at startup.
**Rationale:** Restores true division of labor: Pinky holds the 18-year archive weights needed for high-precision HyDE synthesis, while Deep Thought handles $t=0$ Preamble in `router.py`.
**Mechanism:** `resolve_hyde_vector()` in `cognitive_hub.py`, `hyde_domain_map.json`, and `test_feat437_resolve_hyde_vector.py`.

## [FEAT-457] FeatureTracker Alignment & Submodule Synchronization
**Status:** COMPLETED (Sprint 54)
**Code:** [src/nodes/lab_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/lab_node.py#L112) — FeatureTracker Alignment & Submodule Synchronization.
**Logic:** Synchronizes git submodule pointers between `Dev_Lab`, `Portfolio_Dev`, and `HomeLabAI`. Updates FeatureTracker DNA matrices across ChromaDB vector database (`feature_dna`).
**Rationale:** Maintains 100% git and vector database synchronization across the federated workspace.
**Mechanism:** `FeatureTracker.md`, `git submodule update`, and `sync_feature_dna.py` git hooks.

## [FEAT-458] Atlas Identity Guard & OpenAgent REST Persona Binding Contract
**Status:** COMPLETED (Sprint 54)
**Code:** [src/train/distill_training_data.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/train/distill_training_data.py#L27) — Atlas Identity Guard & OpenAgent REST Persona Binding Contract.
**Logic:** Requires `delegate.py` to pass `"agent": agent` in BOTH `POST /session` AND `POST /session/<id>/message` REST payloads using exact registered display names (`"Atlas - Plan Executor"`, `"Prometheus - Plan Builder"`). Implements `[IDENTITY ASSERTION & HARD-STOP GUARD]` to force non-Atlas models (e.g. Sisyphus) to emit `[HANDOVER REFLECTION]` and exit with 0 file edits.
**Rationale:** Prevents silent persona demotion and guarantees OpenAgent swarm orchestrator identity integrity.
**Mechanism:** `src/tests/delegate.py`, `~/.config/opencode/oh-my-openagent.json`, and `BKM-034` in `Protocols.md`.

## [FEAT-459] Deep Thought Unified Preamble & Dynamic LLM Greeting Fusion
**Status:** UPDATED (Sprint 56 / Superseded Sprint 103)
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1402) — Deep Thought Unified Preamble & Dynamic LLM Greeting Fusion.
> [!NOTE] SUPERSEDED (Sprint 103 / FEAT-645): The binary `"is_casual"` boolean in HyDE prompts is deprecated. In Sprint 103, HyDE synthesis declares `"search_required": boolean` to govern ChromaDB retrieval, while conversational tone and token budgets are modulated continuously by scalar interest (`[FEAT-523]`).

**Logic:** Fuses $t=0$ HyDE vector synthesis and casual greeting preambles into a single LLM-generated JSON pass from Deep Thought on KENDER (`_spawn_deep_thought_preamble`). Replaces Python regex domain keyword checks and static `casual_reflections` string arrays, fully restoring **BKM-015** compliance ("No hardcoded string lists"). If the query is casual, Deep Thought sets `"is_casual": true` and dynamically generates a 1-sentence analytical greeting; if technical, it outputs `"is_casual": false` alongside the 3-part Composite HyDE vector. Routes preambles to `channel: "insight"` for persona partitioning.
**Rationale:** Restores BKM-015 compliance, eliminates persona bleed, and provides dynamic LLM preamble responses without adding extra inference passes.
**Mechanism:** `_spawn_deep_thought_preamble` in `HomeLabAI/src/v5/foyer/router.py` & `_HYDE_SYNTHESIS_PROMPT` in `HomeLabAI/src/logic/cognitive_hub.py`.

## [FEAT-460] Build Trailer Render Process Cleanup Trap
**Status:** COMPLETED (Sprint 54)
**Code:** [src/lab_attendant.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/lab_attendant.py#L58) — Build Trailer Render Process Cleanup Trap.
**Logic:** Adds explicit subprocess cleanup (`pkill -f 'shot-scraper|chromium'`) to `deploy_to_airlock()` in `build_site.py`.
**Rationale:** Prevents Playwright/shot-scraper headless Chromium rendering instances from lingering in RAM after static site compilation.
**Mechanism:** `deploy_to_airlock()` in `Portfolio_Dev/field_notes/build_site.py`.

## [LAB-105] SystemD Cgroup Process Management & Hardened Restart Policy
**Status:** COMPLETED (Sprint 54)
**Code:** *none found (documented only)*
**Logic:** Configures `KillMode=control-group` and `TimeoutStopSec=5` in `lab-attendant.service`.
**Rationale:** Eliminates 30-second restart delays and ensures `systemctl restart lab-attendant.service` cleanly tears down 100% of child processes, vLLM servers, and background loopers in 5 seconds max without manual `kill -9` intervention.
**Mechanism:** `/etc/systemd/system/lab-attendant.service`.

## [FEAT-461] Optional Airlock Snapshot Previews
**Status:** COMPLETED (Sprint 54)
**Code:** [field_notes/build_site.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/build_site.py#L80) — Optional Airlock Snapshot Previews.
**Logic:** Adds `--snapshots` flag to `build_site.py` and wraps shot-scraper PNG rendering in `sync_protocols.sh` and `sync_research.sh` behind `ENABLE_SNAPSHOTS=1` check.
**Rationale:** Reduces default site build time from 15s to 0.8s by disabling Playwright headless browser rendering unless explicitly requested.
**Mechanism:** `build_site.py`, `www_deploy/sync_protocols.sh`, and `www_deploy/sync_research.sh`.

## [FEAT-462] Warming Anchor Hold-The-Line Retry Loop
**Status:** COMPLETED (Sprint 54)
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L418) — Warming Anchor Hold-The-Line Retry Loop.
**Logic:** Implements a 60-second blocking await loop inside `generate_response()` in `src/nodes/loader.py` when `ping_engine()` returns `WARMING`. Yields warming header notification once, polls `ping_engine()` every 3 seconds, and seamlessly streams the generated LLM response on the active WebSocket thread as soon as the engine signals readiness.
**Rationale:** Eliminates dead-end warming notices so prompts asked during cold-start are answered automatically without requiring user re-querying.
**Mechanism:** `generate_response()` in `HomeLabAI/src/nodes/loader.py`.

## [LAB-106] Pre-Flight SystemD Page Cache Reclamation
**Status:** COMPLETED (Sprint 54)
**Code:** *none found (documented only)*
**Logic:** Adds `ExecStartPre=-/usr/bin/sudo /usr/sbin/sysctl -w vm.drop_caches=3` to `lab-attendant.service`.
**Rationale:** Automatically reclaims 7-10 GB of dirty file page caches created by build tools before PyTorch and vLLM allocate safetensors checkpoint shards in host RAM.
**Mechanism:** `/etc/systemd/system/lab-attendant.service`.

## [LAB-107] Kernel Virtual Memory Pressure & EarlyOOM Protection Daemon
**Status:** COMPLETED (Sprint 54)
**Code:** *none found (documented only)*
**Logic:** Configures `vm.vfs_cache_pressure=150` in `/etc/sysctl.d/99-lab-memory.conf` and earlyoom daemon parameters (`-m 10 -s 5 --prefer '(chrome|steam)' --avoid '(acme_foyer_v5|vllm)'`).
**Rationale:** Forces Linux kernel to release stale directory caches before swapping memory, and configures EarlyOOM to sacrifice non-critical GUI apps if RAM drops below 10%, protecting core AI nodes from kernel I/O freezes.
**Mechanism:** `/etc/sysctl.d/99-lab-memory.conf` and `/etc/default/earlyoom`.

## [FEAT-463] Same-Origin Tunnel Remote Control Routing & Telemetry
**Status:** COMPLETED (Sprint 56)
**Code:** [src/debug/bench_moe_plus.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/bench_moe_plus.py#L1) — Same-Origin Tunnel Remote Control Routing & Telemetry.
**Logic:** Routes all Foyer WebSocket (`/attendant/ws`, `/attendant/hub`), Remote Control (`/attendant/{wake,sleep,lock,shutdown,reload_residents}`), telemetry/log (`/attendant/{status,version,health,logs,sys_metrics,telemetry_kpi,benchmarks_kpi}`), and feedback (`/attendant/feedback`) endpoints through same-origin relative URLs (`${window.location.origin}/attendant/...` and `wss://${window.location.host}/attendant/ws`) when accessed via Zero Trust (`notes.jason-lab.dev`), and `http://127.0.0.1:8765/...` when local. Maps `path: /attendant/` -> `http://localhost:8765` in `/etc/cloudflared/config.yml` and registers native `/attendant/` route handlers in `router.py`. Logs explicit `[ERROR DIAGNOSTIC]` origin/target/key telemetry on fetch exceptions.
**Rationale:** Same-origin requests ride the active Cloudflare Access session cookie and bypass cross-domain CORS preflight checks (`OPTIONS`) and browser Mixed-Content security blocks, eliminating 100% of browser `NetworkError` and HTTP 502/302 redirects while enabling retirement of legacy unauthenticated `acme.jason-lab.dev` and `pager.jason-lab.dev` subdomains.
**Mechanism:** `Portfolio_Dev/field_notes/status.html`, `Portfolio_Dev/field_notes/intercom_v2.js`, `setup_routes()` in `HomeLabAI/src/v5/foyer/router.py`, and `/etc/cloudflared/config.yml`.

## [FEAT-464] Live Vitals Telemetry Grid Modernization
**Status:** COMPLETED (Sprint 56)
**Code:** [field_notes/status.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/status.html#L1) — Live Vitals Telemetry Grid Modernization.
**Logic:** Removes obsolete 0.0% VRAM and System RAM cards from `status.html`, renames `Silicon Mode` to `Bicameral State` (`OPERATIONAL`, `HIBERNATING`, `WARMING`), defaults `Active Model` to `Llama-3.2-3B-AWQ`, and sets default `Web Intercom` status to `HIBERNATING`.
**Rationale:** Aligns vitals grid with V5 architecture state machine and removes redundant telemetry cards.
**Mechanism:** `Portfolio_Dev/field_notes/status.html`.

## [FEAT-466] Crosstalk Bar Orchestrator Error Telemetry
**Status:** COMPLETED (Sprint 56)
**Code:** [src/debug/bench_moe_plus.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/bench_moe_plus.py#L1) — Crosstalk Bar Orchestrator Error Telemetry.
**Logic:** Catches unhandled Python exceptions in `_spawn_deep_thought_preamble()` and `run_division_of_labor()` in `router.py`, and immediately broadcasts a `type: crosstalk` WebSocket error frame to the UI.
**Rationale:** Eliminates silent UI stalls by rendering backend stage/orchestrator exceptions directly in the Crosstalk Bar log container in real-time.
**Mechanism:** `_spawn_deep_thought_preamble()` and `run_division_of_labor()` in `HomeLabAI/src/v5/foyer/router.py`.
**Mechanism:** `Portfolio_Dev/FeatureTracker.md`.

## [FEAT-465] FEAT/LAB Code Mapping & Link-Drift Gate
**Status:** COMPLETED (Sprint 55)
**Code:** [field_notes/features_build.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/features_build.py#L1) — FEAT/LAB Code Mapping & Link-Drift Gate.
**Logic:** Located the code home of every FEAT/LAB entry in the Feature Tracker, added **`Code:`** git-link fields, tagged untagged ACTIVE/DESIGN features at their primary code locations, published a machine-readable feature map, and installed a link-drift verification hard gate into the site build.
**Rationale:** Eliminates untracked features and broken code references by making every feature's implementation location explicit, verifiable, and build-gated.
**Mechanism:** `field_notes/features_build.py`, `field_notes/verify_feature_links.py`, `field_notes/build_site.py`, `FeatureTracker.md` **`Code:`** fields, and `field_notes/FEATURE_CODE_MAP.md`.

## [FEAT-337] Resident Liveness Health Polling Loop
**Status:** DEFEATURED (Superseded by Hibernation Matrix to Prevent Idle Wake Thrashing)
**Code:** [src/debug/test_warm_wake.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_warm_wake.py#L9) — Resident Liveness Health Polling Loop.
**Logic:** Periodic 30–60s active polling (`list_tools`) to probe resident nodes. Defeatured because continuous active background polling actively prevented GPU/VRAM idle sleep and broke the Hibernation Matrix.
**Mechanism:** Replaced by on-demand error boundaries and state machine transitions.

## [FEAT-342] Ignition Reprobe & Zombie Process Scythe
**Status:** DEFEATURED (Superseded by Clean Systemd Daemon Lifecycle to Prevent Suicide Loops)
**Code:** [src/tests/test_rude_gauntlet.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_rude_gauntlet.py#L7) — Ignition Reprobe & Zombie Process Scythe.
**Logic:** Aggressive pre-ignition port killing and socket probing (`_synchronize_and_probe`). Defeatured because aggressive socket scything was the primary root cause of V4 suicide restart storms.
**Mechanism:** Replaced by native SystemD user units and socket-activated clean process lifecycle.

## [FEAT-339] Full-Chain Deep Smoke Diagnostics
**Status:** TODO (Integration Diagnostic Test Harness)
**Code:** [src/debug/test_foyer_resilience.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_foyer_resilience.py#L7) — Full-Chain Deep Smoke Diagnostics.
**Logic:** End-to-end integration diagnostic probe (`_run_deep_smoke`) that validates the entire multi-node cascade and memory footprint on demand.
**Mechanism:** Diagnostic test harness utility executed during test suites or manual lab health verification, decoupled from the live query hot-path.

## [FEAT-017] Stable Lab Bootstrapper
**Status:** ACTIVE
**Code:** [start_lab.sh](https://github.com/kEnder242/Dev_Lab/blob/main/start_lab.sh#L3) — Stable Lab Bootstrapper.
**Logic:** --- Acme Lab: Unified Bootstrapper v1.0 --- [FEAT-017] Stable Lab Bootstrapper ATTENDANT_URL="http://localhost:9999 echo "--- 🚀 INITIATING ACME LAB BOOT SEQUENCE ---
**Mechanism:** `start_lab.sh` at line 3.

## [FEAT-067.2] Attendant-Aware Ignition for Dreaming.
**Status:** ACTIVE
**Code:** [src/dream_cycle.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/dream_cycle.py#L35) — Attendant-Aware Ignition for Dreaming..
**Logic:** async def ensure_engine_ready(): [FEAT-067.2] Attendant-Aware Ignition for Dreaming. try: 1. Check Status
**Mechanism:** `src/dream_cycle.py` at line 35.

## [FEAT-072.1] Component Subsystem (FEAT-072.1)
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1734) — Component Subsystem (FEAT-072.1).
**Logic:** brain_source": "The Brain", channel": "insight", final": True })
**Mechanism:** `src/logic/cognitive_hub.py` at line 1734.

## [FEAT-074] Workbench: Instructs the UI to open a specific file in the editor.
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L417) — Workbench: Instructs the UI to open a specific file in the editor..
**Logic:** @mcp.tool() async def select_file(filename: str) -> str: [FEAT-074] Workbench: Instructs the UI to open a specific file in the editor. return json.dumps({"type": "select_file", "filename": filename})
**Mechanism:** `src/nodes/archive_node.py` at line 417.

## [FEAT-127.1] Recursive Refinement: Upgrade Tier 2 artifacts to Tier 1.
**Status:** ACTIVE
**Code:** [src/dream_cycle.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/dream_cycle.py#L127) — Recursive Refinement: Upgrade Tier 2 artifacts to Tier 1..
**Logic:** logging.info("✅ Dream Cycle Finished. The Lab has evolved.") async def run_refinement_dream(self): [FEAT-127.1] Recursive Refinement: Upgrade Tier 2 artifacts to Tier 1. logging.info("💎 Initiating Deep Refinement of t...
**Mechanism:** `src/dream_cycle.py` at line 127.

## [FEAT-147] Adaptive Residency (Dynamic load/unload).
**Status:** ACTIVE
**Code:** [src/equipment/sensory_manager.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/equipment/sensory_manager.py#L14) — Adaptive Residency (Dynamic load/unload)..
**Logic:** Encapsulates binary PCM processing and NeMo residency. Ready for [FEAT-147] Adaptive Residency (Dynamic load/unload).  def __init__(self, broadcast_callback):
**Mechanism:** `src/equipment/sensory_manager.py` at line 14.

## [FEAT-153] Collaborative Handshake Test:
**Status:** ACTIVE
**Code:** [src/test_round_table.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/test_round_table.py#L10) — Collaborative Handshake Test:.
**Logic:**  [FEAT-153] Collaborative Handshake Test: 1. Sends a strategic query. 2. Verifies the Hub coordinates Pinky and Brain.
**Mechanism:** `src/test_round_table.py` at line 10.

## [FEAT-160.1] Training Scaffolding: Unsloth Expert Forge
**Status:** ACTIVE
**Code:** [src/train/train_expert.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/train/train_expert.py#L7) — Training Scaffolding: Unsloth Expert Forge.
**Logic:** [FEAT-160.1] Training Scaffolding: Unsloth Expert Forge This script is intended for use on the 2080 Ti (local) AFTER mass_scan is complete. Configuration MODEL_NAME = "unsloth/llama-3.2-3b-instruct-bnb-4bit
**Mechanism:** `src/train/train_expert.py` at line 7.

## [FEAT-167.3] Pedigree Discovery: Scan archive for hidden CV synergy.
**Status:** ACTIVE
**Code:** [src/recruiter.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/recruiter.py#L269) — Pedigree Discovery: Scan archive for hidden CV synergy..
**Logic:** async def run_synergy_scan(self): [FEAT-167.3] Pedigree Discovery: Scan archive for hidden CV synergy. if not self.brain or not self.signatures: return
**Mechanism:** `src/recruiter.py` at line 269.

## [FEAT-175] BKM Sentinel Keywords
**Status:** ACTIVE
**Code:** [field_notes/scan_librarian.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/scan_librarian.py#L160) — BKM Sentinel Keywords.
**Logic:** Team Anchors Heuristic TEAM_TAGS = {"PIAV": "2019-2024", "PAE": "2016-2019", "MVE": "2016", "DSD": "2011-2016", "EPSD": "2005-2007"} [FEAT-175] BKM Sentinel Keywords BKM_KEYWORDS = ["root cause", "silicon failure", "v...
**Mechanism:** `field_notes/scan_librarian.py` at line 160.

## [FEAT-176] Deep-Connect Mode Detection
**Status:** ACTIVE
**Code:** [field_notes/nibble_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/nibble_v2.py) — Deep-Connect Mode Detection.
**Logic:** [FEAT-176] Deep-Connect Mode Detection is_deep_connect = task.get("mode") == "DEEP_CONNECT" bucket_file = os.path.join(DATA_DIR, f"{task['bucket'].replace('-', '_')}.json") existing_data = []
**Mechanism:** `field_notes/nibble_v2.py`

## [FEAT-177] DNA Uplink: Harvest for Expert Forge
**Status:** ACTIVE
**Code:** [field_notes/nibble_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/nibble_v2.py) — DNA Uplink: Harvest for Expert Forge.
**Logic:** [FEAT-177] DNA Uplink: Harvest for Expert Forge if is_deep_connect: try: os.makedirs(EXPERTISE_DIR, exist_ok=True)
**Mechanism:** `field_notes/nibble_v2.py`

## [FEAT-179] Targeted scan for the Hallway Protocol.
**Status:** ACTIVE
**Code:** [field_notes/mass_scan.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/mass_scan.py#L175) — Targeted scan for the Hallway Protocol..
**Logic:** def hallway_protocol(keyword): [FEAT-179] Targeted scan for the Hallway Protocol. logging.info(f"=== HALLWAY PROTOCOL: Targeted Search for '{keyword}' ===") 1. Grep for matching files in raw_notes
**Mechanism:** `field_notes/mass_scan.py` at line 175.

## [FEAT-192] Verifies and optionally forces engine readiness via a generation probe.
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L1328) — Verifies and optionally forces engine readiness via a generation probe..
**Logic:** @mcp.tool() async def ping_engine(force: bool = False) -> str: [FEAT-192] Verifies and optionally forces engine readiness via a generation probe. success, msg = await node.ping_engine(force=force)
**Mechanism:** `src/nodes/archive_node.py` at line 1328.

## [FEAT-206] self._probe_ttl_failure = 15   # 15 Seconds [FEAT-206]
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L128) — self._probe_ttl_failure = 15   # 15 Seconds [FEAT-206].
**Logic:** self._engine_cache = None self._last_probe = 0 self._probe_ttl_success = 300  # 5 Minutes [FEAT-206] self._probe_ttl_failure = 15   # 15 Seconds [FEAT-206]
**Mechanism:** `src/nodes/loader.py` at line 128.

## [FEAT-212] Direct REST Priming + Hub WebSocket Probing.
**Status:** ACTIVE
**Code:** [src/debug/prime_remote_brain.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/prime_remote_brain.py#L6) — Direct REST Priming + Hub WebSocket Probing..
**Logic:** Architect Prime & Probe (B+A) [FEAT-212] Direct REST Priming + Hub WebSocket Probing. This script proves model residency on the 4090 and audits the Hub's triage turns. 
**Mechanism:** `src/debug/prime_remote_brain.py` at line 6.

## [FEAT-215] Automated Verification of the 01:00 AM - 04:00 AM sequence.
**Status:** ACTIVE
**Code:** [src/debug/lifecycle_gauntlet.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/lifecycle_gauntlet.py#L6) — Automated Verification of the 01:00 AM - 04:00 AM sequence..
**Logic:** Lifecycle Gauntlet (Shakedown Protocol v3.0) [FEAT-215] Automated Verification of the 01:00 AM - 04:00 AM sequence. [FEAT-217] Sequenced Batch Forge Verification (3 souls in 1 pass). 
**Mechanism:** `src/debug/lifecycle_gauntlet.py` at line 6.

## [FEAT-217] Sequenced Batch Forge - bypass MCP catch-22
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L764) — Sequenced Batch Forge - bypass MCP catch-22.
**Logic:** elif task == "forge": [FEAT-217] Sequenced Batch Forge - bypass MCP catch-22 async def _run_batch_forge(): try:
**Mechanism:** `src/v5/foyer/router.py` at line 764.

## [FEAT-227] The Grounding Gate (V5)
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L2121) — The Grounding Gate (V5).
**Logic:** Restores character balance by prompting Pinky to critique or conversationally summarize Deep Thought's technical output directly into the Chat pane.
**Mechanism:** `src/logic/cognitive_hub.py` at line 2121 (`evaluate_grounding`).

## [FEAT-232] Feedback Harvester
**Status:** ACTIVE
**Code:** [src/forge/harvest_feedback.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/harvest_feedback.py#L4) — Feedback Harvester.
**Logic:** [FEAT-232] Feedback Harvester Scrapes server.log for user feedback packets and formats them for curriculum induction. FORGE_DIR = os.path.dirname(os.path.abspath(__file__)) SRC_DIR = os.path.dirname(FORGE_DIR)
**Mechanism:** `src/forge/harvest_feedback.py` at line 4.

## [FEAT-233.2] Internal Token Buffer
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L165) — Internal Token Buffer.
**Logic:** self.trigger_morning_briefing_cb = trigger_morning_briefing self.last_prime_callback = last_prime_callback self.waterfall_queue = waterfall_queue # [FEAT-233.2] Internal Token Buffer self.hibernate_callback = hibernat...
**Mechanism:** `src/logic/cognitive_hub.py` at line 165.

## [FEAT-233.5] Internal Waterfall Proxy: Handshakes the node and yields tokens.
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L470) — Internal Waterfall Proxy: Handshakes the node and yields tokens..
**Logic:** return await task [FEAT-408] Tool-Driven Waterfall Cascade async def _process_node_stream(self, node_id, query, context, source_name, tools=None, behavioral_guidance="", shutdown_event=None, interest_threshold=0.0, te...
**Mechanism:** `src/logic/cognitive_hub.py` at line 470.

## [FEAT-233.7] Real-time token ingestion from decoupled nodes.
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L1204) — Real-time token ingestion from decoupled nodes..
**Logic:** async def handle_stream_ingest(self, request): [FEAT-233.7] Real-time token ingestion from decoupled nodes. try: data = await request.json()
**Mechanism:** `src/v5/foyer/router.py` at line 1204.

## [FEAT-233.8] Internal Pipe vs. Edge Pop Invariant (Decoupled Waterfall)
**Status:** ACTIVE
**Parent:** `[FEAT-233]`, `[BKM-102]`, `[BKM-095]`
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L5260), [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L3748)
**Logic:** Establishes that BKM-095 Single Delivery Authority Pop is strictly an Edge WebSocket Egress Invariant for conversational channels (`chat`, `pinky`, `voice`). Inter-node backend streaming between accelerator nodes operates freely via async generators and queues, eliminating monolithic string accumulation.
**Mechanism:** `src/v5/foyer/router.py:5260` and `src/logic/cognitive_hub.py:3748,4108`.

## [FEAT-240.2] The Relay Pattern: Standard-compliant 'Thinking' turn.
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L151) — The Relay Pattern: Standard-compliant 'Thinking' turn..
**Logic:** async def think(query: str, context: str = "", tools: list = None, behavioral_guidance: str = "", internal: bool = False, temperature: float = 0.0, repetition_penalty: float = 1.1, use_lora: bool = True, response_form...
**Mechanism:** `src/nodes/loader.py` at line 151.

## [FEAT-251.4] Simple smoke test to verify Brain/Shadow response via Hub.
**Status:** ACTIVE
**Code:** [src/debug/test_brain_smoke.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_brain_smoke.py#L12) — Simple smoke test to verify Brain/Shadow response via Hub..
**Logic:** async def test_brain_smoke(): [FEAT-251.4] Simple smoke test to verify Brain/Shadow response via Hub. print("--- [TEST] Brain Cognitive Smoke Test ---") try:
**Mechanism:** `src/debug/test_brain_smoke.py` at line 12.

## [FEAT-254.2] Metadata Displacement: Context shifts from system to user
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L462) — Metadata Displacement: Context shifts from system to user.
**Logic:** system_prompt = system_override or self.system_prompt [FEAT-254.2] Metadata Displacement: Context shifts from system to user This prevents 3B models from confusing system data with their core identity. user_context = 
**Mechanism:** `src/nodes/loader.py` at line 462.

## [FEAT-255.1] Dynamic Registry: Sync engine type with status.json
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L290) — Dynamic Registry: Sync engine type with status.json.
**Logic:** return True, "Cached [FEAT-255.1] Dynamic Registry: Sync engine type with status.json resolved_ip = self._resolve_primary_host() if self.primary_host == "localhost":
**Mechanism:** `src/nodes/loader.py` at line 290.

## [FEAT-255.3] Handshake Resilience: Tolerate ZMQ/Transfer/Connection errors during boot
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L396) — Handshake Resilience: Tolerate ZMQ/Transfer/Connection errors during boot.
**Logic:** return True, f"Online: {target} ({engine_type}) except Exception as e: [FEAT-255.3] Handshake Resilience: Tolerate ZMQ/Transfer/Connection errors during boot err_msg = str(e).lower()
**Mechanism:** `src/nodes/loader.py` at line 396.

## [FEAT-255.4] Reactive Discovery: Flush session and cache on error
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L408) — Reactive Discovery: Flush session and cache on error.
**Logic:** self._handshake_backoff = 2 # Reset on fatal error [FEAT-255.4] Reactive Discovery: Flush session and cache on error self._engine_cache = None self._last_probe = 0
**Mechanism:** `src/nodes/loader.py` at line 408.

## [FEAT-255.6] Exponential Backoff: Give the larynx time to clear its throat
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L399) — Exponential Backoff: Give the larynx time to clear its throat.
**Logic:** err_msg = str(e).lower() if any(k in err_msg for k in ["transfer", "reset", "disconnected", "incomplete", "refused", "eof", "connect call failed", "cannot connect", "clientconnectorerror"]): [FEAT-255.6] Exponential B...
**Mechanism:** `src/nodes/loader.py` at line 399.

## [FEAT-255.7] Dynamic Resolution with [FEAT-265] Discovery.
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L262) — Dynamic Resolution with [FEAT-265] Discovery..
**Logic:** def _resolve_primary_host(self): [FEAT-255.7] Dynamic Resolution with [FEAT-265] Discovery. if self.primary_host in ["localhost", "127.0.0.1", "z87-Linux"]: target = "127.0.0.1
**Mechanism:** `src/nodes/loader.py` at line 262.

## [FEAT-259.1] Global Sensory Sentinel.
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L1464) — Global Sensory Sentinel..
**Logic:** async def ear_poller_loop(self): [FEAT-259.1] Global Sensory Sentinel. while True: try:
**Mechanism:** `src/v5/foyer/router.py` at line 1464.

## [FEAT-265.15] Unified Boot: Trigger Ear and logical nodes concurrently based on state transitions
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L823) — Unified Boot: Trigger Ear and logical nodes concurrently based on state transitions.
**Logic:** [FEAT-265.15] Unified Boot: Trigger Ear and logical nodes concurrently based on state transitions if self.status.state in ["HIBERNATING", "OFFLINE"]: if self.residents.booted: logger.info(f"[FOYER] Lab state is {self....
**Mechanism:** `src/v5/foyer/router.py` at line 823.

## [FEAT-265.20] Boot Patience: Wait for Hub Foyer to open
**Status:** ACTIVE
**Code:** [src/debug/test_hibernation_cycle.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_hibernation_cycle.py#L86) — Boot Patience: Wait for Hub Foyer to open.
**Logic:** print("[*] STEP 3: Triggering Architect Wake via Intent...") [FEAT-265.20] Boot Patience: Wait for Hub Foyer to open foyer_up = False for _ in range(12): # 60s max wait for foyer
**Mechanism:** `src/debug/test_hibernation_cycle.py` at line 86.

## [FEAT-265.28] Physical Settle: Wait for VOCAL baseline before starting cycle
**Status:** ACTIVE
**Code:** [src/debug/test_hibernation_cycle.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_hibernation_cycle.py#L38) — Physical Settle: Wait for VOCAL baseline before starting cycle.
**Logic:** [FEAT-265.28] Physical Settle: Wait for VOCAL baseline before starting cycle print("[*] STEP 0: Verifying Vocal Baseline...") for _ in range(24): # 120s max try:
**Mechanism:** `src/debug/test_hibernation_cycle.py` at line 38.

## [FEAT-265.8] Ignition sequence.
**Status:** ACTIVE
**Code:** [src/v5/ignition/manager.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/ignition/manager.py#L130) — Ignition sequence..
**Logic:** async def start_lab(self, reason="INTENT"): [FEAT-265.8] Ignition sequence. if self.status.state in ["WAKING", "OPERATIONAL"]: return True
**Mechanism:** `src/v5/ignition/manager.py` at line 130.

## [FEAT-266.9] Memo Layer: Retrieves pre-synthesized observations.
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L473) — Memo Layer: Retrieves pre-synthesized observations..
**Logic:** @mcp.tool() async def get_observational_memo(topic: str = None, year: str = None) -> str:  [FEAT-266.9] Memo Layer: Retrieves pre-synthesized observations.
**Mechanism:** `src/nodes/archive_node.py` at line 473.

## [FEAT-270] Track consecutive failures
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L192) — Track consecutive failures.
**Logic:** self.consecutive_parse_failures = 0 self.lora_enabled = True self.triage_failures = 0 # [FEAT-270] Track consecutive failures [FEAT-181] Semantic Integration
**Mechanism:** `src/logic/cognitive_hub.py` at line 192.

## [FEAT-286.2] Strict Latching: Only one active background prime
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L560) — Strict Latching: Only one active background prime.
**Logic:** [FEAT-286.2] Strict Latching: Only one active background prime if getattr(self, "_priming_in_progress", False): logger.debug("[HEALTH] Heavy Prime Bypassed: Task already in progress.") return
**Mechanism:** `src/v5/foyer/router.py` at line 560.

## [FEAT-295] Tooling Parity: Mock think instead of think
**Status:** ACTIVE
**Code:** [src/tests/test_hub_intent.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_hub_intent.py#L10) — Tooling Parity: Mock think instead of think.
**Logic:** pinky.call_tool = AsyncMock() [FEAT-295] Tooling Parity: Mock think instead of think pinky.list_tools = AsyncMock() pinky.list_tools.return_value = MagicMock(tools=[MagicMock(name="think")])
**Mechanism:** `src/tests/test_hub_intent.py` at line 10.

## [FEAT-296] Fast-Forward: Load and potentially reverse the queue
**Status:** ACTIVE
**Code:** [src/forge/dream_voice.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/dream_voice.py#L97) — Fast-Forward: Load and potentially reverse the queue.
**Logic:** [FEAT-296] Fast-Forward: Load and potentially reverse the queue with open(REFINED_PROMPTS, "r") as f_in: all_lines = f_in.readlines() if order == "reverse":
**Mechanism:** `src/forge/dream_voice.py` at line 97.

## [FEAT-304] Protocol Hardening: Ensure logs do not corrupt the MCP JSON-RPC pipe
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L14) — Protocol Hardening: Ensure logs do not corrupt the MCP JSON-RPC pipe.
**Logic:** [FEAT-304] Protocol Hardening: Ensure logs do not corrupt the MCP JSON-RPC pipe reclaim_logger(role="ARCHIVE") logger = logging.getLogger(__name__) try:
**Mechanism:** `src/nodes/archive_node.py` at line 14.

## [FEAT-307] Sanitary Filter: Redirect turn-level noise to stderr
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L173) — Sanitary Filter: Redirect turn-level noise to stderr.
**Logic:** stream_source = self.name if not internal else None [FEAT-307] Sanitary Filter: Redirect turn-level noise to stderr This is critical to prevent logs from breaking the stdio MCP transport. import sys
**Mechanism:** `src/nodes/loader.py` at line 173.

## [FEAT-308] Component Subsystem (FEAT-308)
**Status:** ACTIVE
**Code:** [src/debug/test_vllm_crash_recovery.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_vllm_crash_recovery.py#L12) — Component Subsystem (FEAT-308).
**Logic:** async def test_vllm_crash_recovery(): print("[#] Starting vLLM Crash Recovery Verification [FEAT-308]") 1. Capture Initial State try:
**Mechanism:** `src/debug/test_vllm_crash_recovery.py` at line 12.

## [FEAT-309.3] Serve specific log trace files or the main log.
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L894) — Serve specific log trace files or the main log..
**Logic:**  [FEAT-309.3] Serve specific log trace files or the main log.  try:
**Mechanism:** `src/v5/foyer/router.py` at line 894.

## [FEAT-310] Physical Truth Scavenging: Reap any high-memory orphans (>1GB)
**Status:** ACTIVE
**Code:** [apply_fixes.py](https://github.com/kEnder242/Dev_Lab/blob/main/apply_fixes.py#L15) — Physical Truth Scavenging: Reap any high-memory orphans (>1GB).
**Logic:** old = "        # 2. Stale Identity Purge \[Task 22\] new = """        # [FEAT-310] Physical Truth Scavenging: Reap any high-memory orphans (>1GB) to ensure silicon room for the engine load. Adheres to [BKM-031]. try:
**Mechanism:** `apply_fixes.py` at line 15.

## [FEAT-320] Adaptive Priority: If a model is already running on remote Ollama, use it.
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L219) — Adaptive Priority: If a model is already running on remote Ollama, use it..
**Logic:** def _resolve_best_model(self, available_models, engine_type, running_model=None): [FEAT-080] Dynamic selection based on host capability. [FEAT-320] Adaptive Priority: If a model is already running on remote Ollama, us...
**Mechanism:** `src/nodes/loader.py` at line 219.

## [FEAT-321] Neural Queue Fidelity Test
**Status:** ACTIVE
**Code:** [src/debug/test_queue_fidelity.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/test_queue_fidelity.py#L9) — Neural Queue Fidelity Test.
**Logic:** [FEAT-321] Neural Queue Fidelity Test LAB_DIR = "/home/jallred/Dev_Lab/HomeLabAI ATTENDANT_URL = "http://127.0.0.1:8765 STATUS_URL = "http://localhost:9001/intercom.html
**Mechanism:** `src/debug/test_queue_fidelity.py` at line 9.

## [FEAT-326] Socket Persistence: 300s heartbeat for cold-wake resilience
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L1069) — Socket Persistence: 300s heartbeat for cold-wake resilience.
**Logic:** async def handle_websocket(self, ws_request): [FEAT-326] Socket Persistence: 300s heartbeat for cold-wake resilience [FEAT-426] Origin Security Guard: browsers cannot set custom WS headers, so the authoritative check ...
**Mechanism:** `src/v5/foyer/router.py` at line 1069.

## [FEAT-330] Auto-wake logic
**Status:** ACTIVE
**Code:** [src/debug/dynamic_prompt_lab.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/debug/dynamic_prompt_lab.py#L25) — Auto-wake logic.
**Logic:** def run_test(config): [FEAT-330] Auto-wake logic try: attendant_status = requests.get(f"http://localhost:8765/status?key={config.get('key', '92e785ba')}", timeout=2).json()
**Mechanism:** `src/debug/dynamic_prompt_lab.py` at line 25.

## [FEAT-344] Sovereignty Gate: Suppress probes during raw silicon boot / hibernation.
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L481) — Sovereignty Gate: Suppress probes during raw silicon boot / hibernation..
**Logic:** [FEAT-265.31/FEAT-028] State-Aware Deep Thought probe: ping->API + Heavy Prime (GPU Wake). [FEAT-344] Sovereignty Gate: Suppress probes during raw silicon boot / hibernation. state = getattr(self.status, "state", "UNK...
**Mechanism:** `src/v5/foyer/router.py` at line 481.

## [FEAT-347] Nuclear JSON Extractor: Multi-block match for 3B resilience
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L393) — Nuclear JSON Extractor: Multi-block match for 3B resilience.
**Logic:** return None [FEAT-347] Nuclear JSON Extractor: Multi-block match for 3B resilience This handles cases where models output multiple blocks or trailing garbage. json_blocks = re.findall(r'(\{.*?\})', text, re.DOTALL)
**Mechanism:** `src/logic/cognitive_hub.py` at line 393.

## [FEAT-350] Gibberish Guard: Stable Baseline
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L189) — Gibberish Guard: Stable Baseline.
**Logic:** self.request_lock = asyncio.Lock() [FEAT-350] Gibberish Guard: Stable Baseline self.consecutive_parse_failures = 0 self.lora_enabled = True
**Mechanism:** `src/logic/cognitive_hub.py` at line 189.

## [FEAT-355] VISIBLE CONSENSUS: Use <thought> tags to debate with Pinky or Deep Thought.\n
**Status:** ACTIVE
**Code:** [src/nodes/brain_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/brain_node.py#L12) — VISIBLE CONSENSUS: Use <thought> tags to debate with Pinky or Deep Thought.\n.
**Logic:** 1. INTUITIVE REFINEMENT: Focus on grounding Pinky's enthusiasm with technical truth.\n 2. FOIL TO SOVEREIGNTY: Provide the first-pass thought trace for Deep Thought to critique.\n 3. [FEAT-355] VISIBLE CONSENSUS: Use ...
**Mechanism:** `src/nodes/brain_node.py` at line 12.

## [FEAT-361] 100% Transparency: No masking of inter-node whispers.
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L352) — 100% Transparency: No masking of inter-node whispers..
**Logic:** [NEW] Push to waterfall queue for real-time delivery to telemetry channels [FEAT-361] 100% Transparency: No masking of inter-node whispers. if hasattr(self, 'waterfall_queue') and self.waterfall_queue: await self.waterfall_queue.put(data)
**Mechanism:** `src/logic/cognitive_hub.py` at line 352.
**UX Invariants & Delivery Transparency:**
1. **Zero UX Streaming Guardrail**: Streaming, token typewriter effects, or partial-chunk typing into user-facing conversational bubbles (`channel="pinky"` / `channel="chat"`) is categorically banned.
2. **Transparency Invariant**: 100% transparency means no emissions are silently dropped. All steps, thoughts, and diagnostics must be visible to the user.
3. **No Duplicate Emissions Invariant**: Text and payload emissions are considered fulfilled if they are passed up to the user through pretty paths (Left Console diagnostic cards for JSON/telemetry; Right Console dialogue bubbles for spoken prose).

## [FEAT-365] Characterful reflexes and persistence heartbeats.
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L1451) — Characterful reflexes and persistence heartbeats..
**Logic:** async def reflex_loop(self): [FEAT-365] Characterful reflexes and persistence heartbeats. tics = ["Narf!", "Poit!", "Zort!", "Checking circuits...", "Egad!", "Trotro!"] while True:
**Mechanism:** `src/v5/foyer/router.py` at line 1451.

## [FEAT-367] Hardened UI Truth: Waits for physical log entries before asserting DOM.
**Status:** ACTIVE
**Code:** [src/tests/test_visibility_truth.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_visibility_truth.py#L8) — Hardened UI Truth: Waits for physical log entries before asserting DOM..
**Logic:**  [FEAT-367] Hardened UI Truth: Waits for physical log entries before asserting DOM. Ensures 100% voice restoration and no 'easy pass' on reflexes. 
**Mechanism:** `src/tests/test_visibility_truth.py` at line 8.

## [FEAT-434] career_compass_path = os.path.expanduser("~/Dev_Lab/Portfolio_Dev/field_notes/data/career_compass.json")
**Status:** ACTIVE
**Code:** [src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L93) — career_compass_path = os.path.expanduser("~/Dev_Lab/Portfolio_Dev/field_notes/data/career_compass.json").
**Logic:** logging.warning(f"[{self.name}] Liger application failed: {e}") Load Career Compass Tier 1 Anchor Map Bedrock [FEAT-434] career_compass_path = os.path.expanduser("~/Dev_Lab/Portfolio_Dev/field_notes/data/career_compas...
**Mechanism:** `src/nodes/loader.py` at line 93.

## [FEAT-445] Memory Architecture & Stability Unit Test Suite.
**Status:** ACTIVE
**Code:** [src/tests/test_memory_architecture.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_memory_architecture.py#L2) — Memory Architecture & Stability Unit Test Suite..
**Logic:**  [FEAT-445] Memory Architecture & Stability Unit Test Suite. Verifies: 1. journal_ledger spoken-only dialogue filtering & 24h retention contract.
**Mechanism:** `src/tests/test_memory_architecture.py` at line 2.

## [LAB-010] Lazy import — M5 Air may not be available at startup.
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L35) — Lazy import — M5 Air may not be available at startup..
**Logic:** [LAB-010] Lazy import — M5 Air may not be available at startup. try: from nodes.mlx_judge_node import MLXAsyncJudge as _MLXAsyncJudge _mlx_judge = _MLXAsyncJudge()
**Mechanism:** `src/v5/foyer/router.py` at line 35.

## [LAB-088] Component Subsystem (LAB-088)
**Status:** ACTIVE
**Code:** [src/equipment/sensory_manager.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/equipment/sensory_manager.py#L51) — Component Subsystem (LAB-088).
**Logic:** EarNode taking a break to free up VRAM when system is low on RAM or in Swarm/Heads-Down mode. Preserves CUDA context for quick rearming. [LAB-088]  if not self.ear:
**Mechanism:** `src/equipment/sensory_manager.py` at line 51.

## [LAB-095] TTL Sweeper: Clean orphaned pending_chunks keys inactive > 30 seconds
**Status:** ACTIVE
**Code:** [src/v5/foyer/maintenance_sweeper.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/maintenance_sweeper.py#L60) — TTL Sweeper: Clean orphaned pending_chunks keys.
**Logic:** Safely pops stale entries from `pending_chunks` and `chunk_timestamps` without KeyError.
**Mechanism:** `MaintenanceSweeper.prune_ttl_buffer()` in `src/v5/foyer/maintenance_sweeper.py` at line 60.

## [LAB-096] Heap Scavenger: Periodic garbage collection every 60s
**Status:** ACTIVE
**Code:** [src/v5/foyer/maintenance_sweeper.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/maintenance_sweeper.py#L48) — Heap Scavenger: Periodic garbage collection.
**Logic:** Executes `gc.collect()` periodically and logs collected unreachable objects.
**Mechanism:** `MaintenanceSweeper.run_heap_scavenger()` in `src/v5/foyer/maintenance_sweeper.py` at line 48.

## [LAB-099] Thermal Guard: Monitor CPU package thermal zones (thermal_zone0 / thermal_zone3)
**Status:** ACTIVE
**Code:** [src/v5/foyer/maintenance_sweeper.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/maintenance_sweeper.py#L16) — Thermal Guard: Monitor CPU package thermal zones.
**Logic:** Reads sysfs thermal zones, detects when CPU exceeds 78°C threshold, and triggers 15s cooldown sleep.
**Mechanism:** `MaintenanceSweeper.check_cpu_thermal_throttle()` in `src/v5/foyer/maintenance_sweeper.py` at line 16.

## [LAB-109] Silicon Power Capping & Hardware Surge Protection
**Status:** DESIGN
**Code:** [src/infra/nightly_forge.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/nightly_forge.py#L30) — Silicon Power Capping.
**Logic:** Enforce 165W power limit on RTX 2080 Ti to eliminate di/dt transient voltage drops that trip host PSU.
**Mechanism:** `nvidia-smi -pl 165` hardware limit check during pre-flight in `nightly_forge.py`.

## [FEAT-452] [CONSOLIDATED] Unsloth Gradient Smoothing & Hardware Pacing
**Status:** CONSOLIDATED (Consolidated into FEAT-160)
**Code:** [src/forge/train_expert.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/train_expert.py#L36) — Hardware Pacing & Smoothing.
**Logic:** Hardware pacing, inter-step CUDA cache purging, and telemetry logic consolidated directly into [FEAT-160].

## [FEAT-453] Post-Maintenance Autonomous Morning Re-ignition
**Status:** DESIGN
**Code:** [src/infra/nightly_forge.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/nightly_forge.py#L180) — Post-Maintenance Re-ignition.
**Logic:** Guarantees Foyer and vLLM are automatically re-ignited to OPERATIONAL post 05:40 AM dreaming cycle.
**Mechanism:** `re_ignite_vllm()` called unconditionally at conclusion of nightly forge orchestration.

## [FEAT-454] Universal Epistemic Evaluation Battery & Collapsible RAG Grounding Accordion
**Status:** ACTIVE
**Code:** [src/curator/scan_curator.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/curator/scan_curator.py#L25), [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L2994), [field_notes/intercom_v2.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/intercom_v2.js#L937)
**Logic:** Dual epistemic evaluation and evidence presentation architecture:
1. **Deterministic 5-Question Evaluation Battery**: Replaces subjective 1-5 integer scoring with 5 deterministic boolean checks (exact identifiers, reproduction recipe, cause-and-effect isolation, actionable BKM, zero fluff). Verified via `src/tests/test_binary_evaluator_unit.py`.
2. **Unified DNA Grounding Accordion (Pinky Side)**: Expanded from legacy isolated RAG stubs to encompass the full DNA corpus fed to Brain (Knowledge Gems, Protocols `BKM`, Features `FEAT`, Philosophy `PHL`, Discoveries `DISC`, Inspiration `INS`, and Loops `LOOP`). When Pinky finishes the Stage 2 HyDE scout phase, the resulting vector search query terms and retrieved DNA gems are rendered interactively on Pinky's side (Left Console / `channel="lab"`) as a collapsible `<details class="rag-eval-card">` accordion with `+` click expanders, raw archive excerpts, similarity tiers, and doc references (`[Ref: doc_id]`).
**Mechanism:** `evaluate_gem_quality()` calculates deterministic Rank = min(5, 1 + sum(bool)). `CognitiveHub._fetch_rag_context` broadcasts discrete `type: "rag_eval"` packets; `intercom_v2.js` mounts interactive `<details class="rag-eval-card">` DOM nodes on the Left Console under Pinky's step banner.

## [FEAT-455] AST Context Compiler for Agent Context Compaction
**Status:** ACTIVE
**Code:** [src/compiler/context_compiler.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/compiler/context_compiler.py#L30) — AST Context Compiler.
**Logic:** Compiles Python codebases into structured AST symbol graphs and cross-module dependency trees, stripping implementation bodies to achieve >50% token compaction.
**Mechanism:** `ContextCompiler` using stdlib `ast` in `src/compiler/context_compiler.py`. Verified via `src/tests/test_context_compiler.py`.

## [FEAT-456] Language-First Co-Pilot Feedback Loop (The Fourth Wall / BKM-035)
**Status:** ACTIVE
**Code:** [src/logic/feedback_interceptor.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/feedback_interceptor.py#L22) — Feedback Interceptor.
**Logic:** Intercepts conversational corrections semantically, auto-populates `validation_ledger.jsonl` with FAIL records and user ground-truth, and returns in-character refinement follow-ups.
**Mechanism:** `FeedbackInterceptor` wired into `CognitiveHub.process_query()`. Verified via `src/tests/test_feedback_interceptor.py`.

## [FEAT-555] Single-Layer Speculative Context Pre-fetching
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1081) — Speculative Context Pre-fetching.
**Logic:** Pre-fetches RAG context in background during Turn 1 streaming; consumes instantly if interest >0.5 or cleanly preempts without GPU penalty.
**Mechanism:** Async background task in `_process_turn()` and consumption in `_run_brain_leg()`. Verified via `src/tests/test_interest_speculative_prefetch.py`.

## [FEAT-556] Conversational WYWO & Floating Validation Oracle
**Status:** ACTIVE
**Code:** [src/logic/floating_oracle.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/floating_oracle.py#L42) — Floating Validation Oracle.
**Logic:** Assembles ambient validation scars, mass-scan milestones, and subconscious dreams into a floating candidate pool for organic, temperature-steered conversation turns.
**Mechanism:** `FloatingOracle` wired into `CognitiveHub._process_turn()`. Verified via `src/tests/test_floating_oracle.py`.

## [LAB-110] Permanent Daytime Node Residency
**Status:** ACTIVE
**Code:** [config/infrastructure.json](https://github.com/kEnder242/HomeLabAI/blob/main/config/infrastructure.json#L2) — Permanent Daytime Node Residency.
**Logic:** Disables daytime idle timeouts (idle_eviction_enabled: false) to keep resident nodes and AWQ models permanently warm in memory, reserving VRAM flush exclusively for 2:00 AM maintenance.
**Mechanism:** Configuration in `infrastructure.json` honored by Foyer router.

## [FEAT-467] Gated On-Demand RAG & Zero Context Default
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L800) — Gated On-Demand RAG & Zero Context Default.
**Logic:** Implements the "Zero Context > Default Context" rule via gated on-demand retrieval. RAG defaults to zero context (no speculative retrieval) unless explicit anchors, named components, or historical tags are called out. Automatically scrubs literal angle brackets (`<...>`) and few-shot template placeholders before vector search.
**Rationale:** Prevents models from hallucinating 2018 Intel Federal PAE history when answering general conversational questions while preserving surgical search when explicitly requested.
**Mechanism:** `CognitiveHub._process_turn()`, `ArchiveNode.get_context()`, `triage_engine`, and `test_sprint61_integration.py`.

## [FEAT-468] Multi-Agent Speaker Demarcation & Echo-Chamber Shield
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L700) — Multi-Agent Speaker Demarcation.
**Logic:** Tags conversation history turns with structured multi-agent speaker roles (`[USER: Jason]`, `[ASSISTANT: Brain]`, `[ASSISTANT: Pinky]`). Gates Triage intent extraction to process exclusively the latest `[USER]` turn, while preserving self-awareness of what Pinky and Brain stated in previous turns.
**Rationale:** Eliminates echo-chamber feedback loops where the system mistakes Pinky's previous turn (*"vital signs"*) for the user's intent without sacrificing conversational memory.
**Mechanism:** `CognitiveHub._process_turn()`, `triage_engine`, and `test_sprint61_integration.py`.

## [FEAT-469] Epistemic Meta-Grounding: Feature DNA & Lab Infrastructure Lexicon
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L783) — Epistemic Meta-Grounding.
**Logic:** Grafts Acme Lab's internal live catalog (`feature_dna` and `lab_infrastructure`) into the RAG routing priority when `vibe="META"` or `domain="lab_internal"` is detected. Explicitly excludes `behavioral_dna` (which is reserved for AGY orchestrator development) and suppresses `career_ledger` during system operations.
**Rationale:** Allows Pinky and Brain to discuss live software modules (`AudioPipeline`, `MaintenanceSweeper`, `OverrideParser`) as active lab operators without roleplaying development commit hooks.
**Mechanism:** `ArchiveNode.get_context()`, `lab_dna_router`, and `test_sprint61_integration.py`.

## [FEAT-470] Cartoon Roleplay Critic & Actionable Technical Summary
**Status:** ACTIVE
**Code:** [src/nodes/pinky_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/pinky_node.py#L1) — Cartoon Roleplay Critic & Summary.
**Logic:** Replaces robotic boilerplate praise (`"A well-crafted response..."`) with a dual-output critic phase: 1) a witty, satirical Pinky cartoon quip reacting to Brain's complexity, and 2) a concise 1-sentence technical summary agreement. Demarcates raw evaluation JSON to `CROSSTALK` while streaming the quip/summary to `CHAT`.
**Rationale:** Restores authentic Pinky & The Brain cartoon dynamics while delivering high-value conversational takeaways.
**Mechanism:** `PinkyNode` critic prompt, `pinky_critic_persona.py`, `CognitiveHub.evaluate_grounding()`, and `test_sprint61_integration.py`.

## [FEAT-471] Dynamic Speaker Registry & Prefix Sanitization Gate
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L700) — Dynamic Speaker Registry & Sanitizer.
**Logic:** Compiles a dynamic runtime regex pattern from registered active personas (`Pinky`, `Brain`, `Deep Thought`, `Archive`, `Lab`, `User`, `Jason`, `Assistant`, `System`, `Me`) to strip nested and dirty leading speaker/role prefixes from generated LLM outputs before WebSocket broadcast.
**Rationale:** Eliminates hardcoded regex maintenance debt and prevents UI name stacking thrash (`Pinky: [ASSISTANT: Pinky]...`) while scaling automatically as new agent personas are added to the lab.
**Mechanism:** `SpeakerRegistry` in `src/logic/triage_engine.py` and `test_sprint61_integration.py`.

## [FEAT-472] Dynamic Route Incubation & Solidification Pipeline
**Status:** DESIGN (Sprint 62)
**Code:** [src/logic/triage_engine.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/triage_engine.py#L1) — Dynamic Route Incubation & Solidification.
**Logic:** Three-tier declarative routing system featuring immutable core policy (`config/triage_policy.json`), mouse-owned supplementary playground (`config/triage_supplement.json`), and a lifecycle promotion mechanism for mouse-discovered triage routes based on live evaluation provenance.
**Rationale:** Allows resident models to dynamically map and incubate candidate routes in a sandbox without risking mutation or corruption of production routing rules.
**Mechanism:** `TriageEngine`, `triage_policy.json`, `triage_supplement.json`, and `test_route_incubation.py`.

## [LAB-111] Removable USB FOB Kernel BDI Isolation & Auto-Mount Protection
**Status:** ACTIVE
**Code:** [docs/Protocols.md](https://github.com/kEnder242/HomeLabAI/blob/main/docs/Protocols.md#BKM-045) — Removable USB FOB Kernel BDI Isolation.
**Logic:** Neutralizes kernel I/O deadlocks and D-state thread stalls (`hung_task_panic=1`) caused by persistent USB flash drives (e.g., ASUS BIOS Flashback FOB). Employs a four-layer defense: 1) `noauto` in `/etc/fstab` keeping offline recovery flash drives physically plugged into rear ports but unmounted at rest during OS runtime, 2) Udev `UDISKS_IGNORE="1"` rule (`99-bios-flashback-ignore.rules`) preventing desktop auto-mounts, 3) Kernel Backing Device Info (BDI) throttling on physical USB disks (`ENV{DEVTYPE}=="disk"`, `max_ratio=1`, `strict_limit=1` via `90-usb-bdi-throttle.rules`) capping dirty writeback cache to 1% of RAM, and 4) `updatedb.conf` / locate path exclusions.
**Rationale:** Unexplained unclean reboots and `hung_task_panic=1` watchdogs correlated to FAT32 filesystem sync stalls on `/dev/sdf1` during background system writes and vector commits.
**Mechanism:** `/etc/fstab` (`noauto`), Udev rules `90-usb-bdi-throttle.rules`, `99-bios-flashback-ignore.rules`, `/etc/updatedb.conf`, and `docs/Protocols.md` (BKM-045).

## [FEAT-473] Speculative Triage Relay with Kender Priority Window & Winner-Console Routing
**Status:** ACTIVE
**Code:** [src/logic/speculative_triage.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/speculative_triage.py#L1) — Speculative Triage Relay.
**Logic:** Asynchronous race relay dispatching primary triage to Remote Kender with a 2x warm latency head-start (~1000ms). If Kender is cold or lagging, triggers speculative local vLLM runner. The first runner returning valid triage JSON wins and cancels the trailing runner. Routes triage output to Brain Insight Console (Right) if Kender wins, or Pinky Console (Left) if vLLM wins.
**Rationale:** Eliminates cold-wake latency stalls on remote Ollama while retaining deep reasoning and providing visual telemetry in the UI of which engine triaged the turn.
**Mechanism:** `SpeculativeTriageRelay`, `CognitiveHub.process_query()`, `src/tests/test_speculative_triage.py`.

## [FEAT-474] Grounded Triage Policy & Semantic Intent Verification
**Status:** ACTIVE
**Code:** [config/triage_policy.json](https://github.com/kEnder242/HomeLabAI/blob/main/config/triage_policy.json#L1) — Grounded Triage Policy.
**Logic:** Enforces canonical definitions for conversational vibes: restores `WYWO` to "While You Were Out" Standup Briefing and grounds `CASUAL` with explicit greeting classifications (`"how are things?"`, `"hello"`) to `importance: 0.1` and `rag: null`. Replaces tautological tests with genuine semantic assertions.
**Rationale:** Prevents metaphorical drift and hallucinated vector lookups on standard conversational pleasantries.
**Mechanism:** `config/triage_policy.json`, `src/logic/triage_engine.py`, `src/tests/test_triage_engine.py`.

## [FEAT-475] Zero-Context Distance Gating & HyDE Force-Flag Removal
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L1000) — Zero-Context Distance Gating.
**Logic:** Removes mandatory `required: ["hyde_vector_text"]` constraint from JSON schemas. In `ArchiveNode.get_context()`, matches exceeding `max_distance` threshold or returning empty collections faithfully return `{"found": false, "context": ""}`. Downstream prompt assembly enforces Zero Context mode over hallucinated historical notes.
**Rationale:** Prevents false-positive vector matches on non-technical turns from polluting resident context.
**Mechanism:** `archive_node.py`, `cognitive_hub.py`, `src/tests/test_zero_context_rag.py`.

## [FEAT-476] Intercom Session Horizon (SID) Wiring & Test Ghost Isolation
**Status:** ACTIVE
**Code:** [field_notes/intercom_v2.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/intercom_v2.js#L440) — Intercom Session Horizon (SID) Wiring.
**Logic:** Binds `currentSocketId` directly to `data.session_token` upon `/status` and WebSocket handshake. Tracks `session_horizon_ts` in Foyer router to isolate active interactive user turns from past CLI test/evaluation logs.
**Rationale:** Eliminates `[SID: Unknown]` in the UI and guarantees real-time message stream isolation across server sessions.
**Mechanism:** `intercom_v2.js`, `src/v5/foyer/router.py`, `src/tests/test_session_horizon.py`.

## [FEAT-477] Retrospective Delegation Audit & Deviation Ledger
**Status:** ACTIVE
**Code:** [docs/audits/SPRINT_60_62_DELEGATION_AUDIT.md](https://github.com/kEnder242/HomeLabAI/blob/main/docs/audits/SPRINT_60_62_DELEGATION_AUDIT.md#L1) — Delegation Audit Ledger.
**Logic:** Forensic analysis documenting semantic drift, hallucinated test coverage, forced schema flags, and dead code across subagent delegations in Sprints 60–63.
**Rationale:** Provides actionable root-cause analysis and remediation anchors to harden future delegation dispatches.
**Mechanism:** `HomeLabAI/docs/audits/SPRINT_60_62_DELEGATION_AUDIT.md`.




## [FEAT-478] Canonical Triage Schema Unification & Engine HyDE Scrubbing
**Status:** ACTIVE
**Code:** [src/logic/triage_engine.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/triage_engine.py#L307) — Canonical Triage Schema.
**Logic:** Removes mandatory `required: ["hyde_vector_text"]` from `_TRIAGE_SCHEMA` in `triage_engine.py:L350`. Harmonizes domain enum to include `lab_internal` and synchronizes properties (`situation`, `hints`) across engine and hub schemas.
**Rationale:** Eliminates dual-schema divergence and prevents guided JSON decoding from structurally forcing spurious HyDE embeddings on CASUAL/SUPERVISORY turns.
**Mechanism:** `triage_engine.py`, `cognitive_hub.py`, `src/tests/test_triage_engine.py`.

## [FEAT-479] CriticResult Dataclass Realignment & Coherence Telemetry Channel Isolation
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1282) — Coherence Critique Realignment.
**Logic:** Aligns attribute consumption in `evaluate_grounding()` with `CriticResult` dataclass fields, resolving runtime `AttributeError`. Changes diagnostic telemetry `brain_source` to `"System (Critic Telemetry)"` to prevent leakage into user chat console.
**Rationale:** Restores broken coherence critique pipeline at runtime and prevents internal diagnostic scorecards from rendering in user chat.
**Mechanism:** `pinky_critic_persona.py`, `cognitive_hub.py`, `src/tests/test_pinky_critic_persona.py`.

## [FEAT-480] Intercom Diagnostic Regex Scoping & Chat Delivery Passthrough
**Status:** ACTIVE
**Code:** [field_notes/intercom_v2.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/intercom_v2.js#L671) — Diagnostic Regex Scope Guard.
**Logic:** Scopes `DIAGNOSTIC_PREFIX_RE` evaluation strictly to `type: "crosstalk"` messages or adds persona source bypass, preventing persona responses starting with bracketed keywords (e.g. `[SYSTEM]`, `[STAGE]`) from being diverted to `#crosstalk-bar`.
**Rationale:** Prevents silent UI suppression of legitimate persona chat messages.
**Mechanism:** `field_notes/intercom_v2.js`, `field_notes/intercom.html`.

## [FEAT-481] Traversal Dispatcher Dead-Code Pruning & Allowlist Reconciliation
**Status:** ACTIVE
**Code:** [src/logic/traversal_dispatcher.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/traversal_dispatcher.py#L27) — Traversal Dispatcher Pruning.
**Logic:** Prunes 142 lines of unreachable dead modes (`DREAM_CACHE`, `COMPOSITE_HYDE`, `TEMPORAL_FILTER`, `COMPONENT_LOOKUP`) and reconciles `TraversalMode` enum strictly with the 3 declarative modes (`TOPIC_FIRST`, `TIME_FIRST`, `STREAM_REPLAY`).
**Rationale:** Eliminates dead code and enforces BKM-015 simplicity.
**Mechanism:** `traversal_dispatcher.py`, `src/tests/test_traversal_dispatcher.py`.

## [FEAT-482] Declarative Policy & Schema Enum Synchronization (Vibes & Domains)
**Status:** ACTIVE
**Code:** [config/triage_policy.json](https://github.com/kEnder242/HomeLabAI/blob/main/config/triage_policy.json#L4) — Policy & Schema Enum Sync.
**Logic:** Synchronizes schema enums and declarative policy rules 1:1. Adds `SUPERVISORY` to schema enums, removes dead `DEEP_RESEARCH`, registers `ANALYTICAL` in policy, and adds `dream_stream` to domain enums.
**Rationale:** Eliminates 3-way enum drift and prevents unrouted fallback states.
**Mechanism:** `config/triage_policy.json`, `triage_engine.py`, `cognitive_hub.py`, `triage_policy_loader.py`.

## [FEAT-483] Grounded Validation Anchor Test Suite (VAL-01–VAL-10)
**Status:** ACTIVE
**Code:** [src/tests/test_grounded_anchors.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_grounded_anchors.py#L1) — Grounded Validation Anchor Tests.
**Logic:** Parameterized end-to-end unit test suite validating all 10 real-world anchors from `config/validation_anchors.json` against triage classification and Zero-Context HyDE synthesis without tautological mocks.
**Rationale:** Replaces synthetic self-asserting tests with genuine validation coverage.
**Mechanism:** `config/validation_anchors.json`, `src/tests/test_grounded_anchors.py`.

## [FEAT-120] Context Transparency Clickable Reference Links
**Status:** ACTIVE
**Code:** [field_notes/intercom_v2.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/intercom_v2.js#L202) — Context Transparency Links.
**Logic:** Prepends clickable file reference links into the chat stream when artifacts or RAG documents are cited by reasoning nodes.
**Rationale:** Gives instant UI traceability to source documents without manual search.
**Mechanism:** `field_notes/intercom_v2.js`.

## [FEAT-224] Persona UI Hemispheric Partitioning
**Status:** ACTIVE
**Code:** [field_notes/intercom_v2.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/intercom_v2.js#L276) — Persona Hemispheric Alignment.
**Logic:** Partitions message bubbles in Web Intercom: Strategic Sovereign (Brain) and Intuition (Shadow) render on the right hemisphere; Pinky and system logs render on the left.
**Rationale:** Provides clear visual distinction between analytical reasoning turns and sensory triage turns.
**Mechanism:** `field_notes/intercom_v2.js`, `field_notes/intercom.html`.

## [FEAT-265.6] Functional Gateway State Discrimination
**Status:** ACTIVE
**Code:** [field_notes/intercom_v2.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/intercom_v2.js#L528) — Gateway State Discrimination.
**Logic:** Differentiates between Attendant process liveness (`UP`) and LLM engine readiness (`VOCAL`), preventing premature audio streaming while weights are loading.
**Rationale:** Eliminates buffer dropouts during engine spin-up.
**Mechanism:** `field_notes/intercom_v2.js`.

## [FEAT-314] State-Aware Resilient WebSocket Reconnection
**Status:** ACTIVE
**Code:** [field_notes/intercom_v2.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/intercom_v2.js#L718) — State-Aware Reconnect.
**Logic:** Polls the Lab Attendant status API before retrying WebSocket reconnection, preventing retry storm thrash when the host is hibernating.
**Rationale:** Reduces client-side CPU consumption and network chatter during host idle windows.
**Mechanism:** `field_notes/intercom_v2.js`.

## [VIBE-007] Manifest Year Archeology Fallback
**Status:** ACTIVE
**Code:** [field_notes/scan_queue.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/scan_queue.py#L75) — Manifest Year Fallback.
**Logic:** Uses archive manifest year metadata as an absolute timestamp fallback when parsing raw unstructured historical notes lacking explicit ISO headers.
**Rationale:** Prevents chronological misplacement in the 18-year timeline.
**Mechanism:** `field_notes/scan_queue.py`.

## [VIBE-008] Focal / Coaching Escape Tripwire & Sentinel
**Status:** ACTIVE (Modernized Sprint 112 / Story 112.170)
**Code:** [field_notes/nibble_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/nibble_v2.py#L355) — Post-LLM Coaching Tripwire.
**Logic:** Intercepts managerial coaching and appraisal escapes in model output, records incidents to `sanitization_escape_ledger.jsonl` under [LOOP-006], and quarantines offending events.
**Rationale:** Replaces brittle pre-LLM string guillotines with non-destructive prompt boundaries and post-generation audit tripwires per [BKM-015].
**Mechanism:** `field_notes/nibble_v2.py` & `focal_draft_mapping.json`.

## [VIBE-012] Hemispheric Independence Vector Partitioning
**Status:** ACTIVE
**Code:** [sync_chroma_dna.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/sync_chroma_dna.py#L76) — Hemispheric Vector Partitioning.
**Logic:** Partitions ChromaDB vector collections into independent cognitive domains (`feature_dna`, `protocols`, `research`), preventing cross-domain embedding pollution.
**Rationale:** Maintains high retrieval precision across distinct memory stores.
**Mechanism:** `Portfolio_Dev/sync_chroma_dna.py`.

## [FEAT-484] Declarative Policy Springboard (Dynamic Interest Fusion)
**Status:** ACTIVE
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L964) — Declarative Springboard Interest Fusion.
**Logic:** Fuses LLM dynamic turn scoring with declarative `importance_floor` and `interest_boost` parameters from `config/triage_policy.json`, guaranteeing full dual-node synthesis for historical and technical domains without losing dynamic nuance.
**Rationale:** Eliminates brittle conversational vetoes on briefly phrased historical queries while retaining full model flexibility.
**Mechanism:** `HomeLabAI/src/logic/triage_policy_loader.py` & `HomeLabAI/src/logic/cognitive_hub.py`.

## [FEAT-485] Epistemological Archival Reasoning (Temporal Scarcity Diagnostic)
**Status:** ACTIVE
**Code:** [src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L1262) — Temporal Scarcity Diagnostic & Archival Evidence Envelope.
**Logic:** When year-filtering yields zero candidate matches for an entity but entries exist across other eras, ArchiveNode emits an `[ARCHIVAL_EVIDENCE]` envelope documenting the temporal distribution. Downstream models synthesize this scarcity to deduce definitive negative presence in the target year rather than hedging or asking for clarification.
**Rationale:** Transforms retrieval absence into grounded epistemological proof of non-existence during specific historical periods.
**Mechanism:** `HomeLabAI/src/nodes/archive_node.py` & `HomeLabAI/src/logic/cognitive_hub.py`.

## [FEAT-486] Triage-as-Primer Live Vocality Check & Kender Fast Socket Gate
**Status:** ACTIVE
**Code:** [src/logic/speculative_triage.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/speculative_triage.py#L24) — Triage-as-Primer & Fast Socket Gate.
**Logic:** Wires a 200ms TCP socket reachability probe at the front gate of Speculative Triage and Foyer Router. If Remote Kender is unreachable, instantly skips the 2.5s head-start and falls back to local vLLM with zero delay. Eliminates redundant background dumb pings by using the live triage prompt as the living vocality verification.
**Rationale:** Prevents 60-second connection timeout hangs and eliminates multi-second speculative delays during remote node outages.
**Mechanism:** `HomeLabAI/src/logic/speculative_triage.py`, `HomeLabAI/src/v5/foyer/router.py`, `src/tests/test_kender_fast_gate.py`.

## [FEAT-487] Semantic Meta-Triage Feedback Interceptor (BKM-035)
**Status:** ACTIVE
**Code:** [src/logic/triage_engine.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/triage_engine.py#L80) — Semantic Feedback Interceptor.
**Logic:** Replaces brittle regex pattern matching with BKM-015 compliant model-driven semantic triage. Classifies supervisory feedback, bug reports, tone adjustments, and Fourth-Wall critiques to `vibe: "META"`, `domain: "feedback"`, `addressed_to: "SYSTEM"`, immediately intercepting turns into `validation_ledger.jsonl` with zero RAG or multi-node debate overhead.
**Rationale:** Captures 100% of natural co-pilot supervisory critiques while eliminating conversational drift and false-positive vector searches.
**Mechanism:** `HomeLabAI/config/triage_policy.json`, `HomeLabAI/src/logic/triage_engine.py`, `HomeLabAI/src/logic/cognitive_hub.py`, `src/tests/test_feedback_semantic_triage.py`.

## [FEAT-488] Role-Slot System Instruction Isolation & Anti-Bleed Stream Sanitizer
**Status:** ACTIVE
**Code:** [src/nodes/brain_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/brain_node.py#L29) — Role-Slot Instruction Isolation.
**Logic:** Enforces strict OpenAI chat completion role segregation, placing behavioral rules and grounding protocols exclusively into the `system` role slot rather than concatenated user prompt text. Adds a streaming output sanitizer to drop stray operational markers before UI broadcast.
**Rationale:** Eliminates prompt echoes and header duplication in small parameter base models (Llama-3.2-3B).
**Mechanism:** `HomeLabAI/src/nodes/brain_node.py`, `HomeLabAI/src/logic/cognitive_hub.py`, `src/tests/test_prompt_isolation_guardrail.py`.

## [FEAT-489] Two-Mice Sequential Streaming Handover & Deliberation Circuit
**Status:** ACTIVE (Augmented Sprint 103)
**Code:** [src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L2950) — Two-Mice Sequential Handover.
> [!NOTE] AUGMENTED (Sprint 103 / FEAT-645): Evolved into **Macro Stage 3: Two-Mice Deliberation Circuit** comprising 4 discrete micro-stages:
> - **Stage 3.1: Brain Gatekeeper (Right Console):** Filters out distractor fluff, forwards cohesive bedrock RAG verbatim, and appends high-leverage `💡 Curator Note: [ID] connects with [ID]` annotations.
> - **Stage 3.2: Deep Thought Strategy (Center Console):** Sovereign architectural synthesis with `FEAT-523` interest token budget.
> - **Stage 3.3: Pinky Voice Delivery (Left Console / TTS):** Conversational in-character TL;DR streamed directly to user.
> - **Stage 3.4: Pinky Grounding Critic (Left Console) [FEAT-227 / FEAT-470]:** Evaluates strategic response against bedrock RAG evidence, emitting 4-key scorecard (`score`, `reasoning`, `slop_found`, `retort`).

**Logic:** Orchestrates high-interest turns into a sequential deliberation funnel under Macro Stage 3. Eliminates monolithic prompt confusion by decoupling extraction, synthesis, delivery, and audit into isolated micro-stages.
**Rationale:** Replaces uncoordinated parallel essays with a true self-aware dialogue between the lab's analytical and conversational resident nodes, backed by live coherence verification.
**Mechanism:** `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/nodes/pinky_critic_persona.py`, `src/tests/test_two_mice_handover.py`, `src/tests/test_multi_stage_replay_pipeline.py`.

## [FEAT-490] Fast Resident Node Hot-Reload (vLLM VRAM Preservation)
**Status:** ACTIVE
**Code:** [src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L628) — Fast Resident Hot-Reload.
**Logic:** Implements a lightweight REST endpoint (`POST /reload_residents` / `POST /attendant/reload_residents`) on the Foyer Router that recycles resident MCP node processes (`ResidentManager.shutdown()` + `boot_all()`) in `<1s` while keeping vLLM permanently bound on port 8088.
**Rationale:** Enables instantaneous updates to Python logic, cognitive prompts, and MCP node definitions without triggering 60-second vLLM re-initialization or dropping model weights from GPU VRAM.
**Mechanism:** `HomeLabAI/src/v5/foyer/router.py`, `HomeLabAI/src/v5/common/residents.py`.

## [FEAT-491] Single Source of Truth: Centralized Forge Configuration
**Status:** ACTIVE
**Code:** [config/infrastructure.json](https://github.com/kEnder242/HomeLabAI/blob/main/config/infrastructure.json#L44) — Master Forge Configuration Block.
**Logic:** Centralizes all Unsloth LoRA fine-tuning hyperparameters (`default_steps = 150`, `pacing_delay_sec = 5.0`, `vram_eviction_threshold_mb = 1500`, `adapter_base_dir`) into the root `infrastructure.json` configuration ledger.
**Rationale:** Eliminates scattered, out-of-sync hardcoded training arguments across `train_expert.py`, `router.py`, and `nightly_forge.py`.
**Mechanism:** `HomeLabAI/config/infrastructure.json`, `HomeLabAI/src/forge/train_expert.py`, `HomeLabAI/src/v5/foyer/router.py`, `HomeLabAI/src/infra/nightly_forge.py`.

## [SCAR-035] CUDA Allocator & UVM Kernel Deadlock (expandable_segments vs empty_cache)
**Context:** During high-load training iterations on Turing SM 7.5 (RTX 2080 Ti) and PCIe 3.0, setting `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` while invoking `torch.cuda.empty_cache()` inside a rapid step loop caused the NVIDIA kernel driver (`nvidia.ko` / UVM manager) to deadlock on global `mmap_lock` semaphores.
**Impact:** GPU threads hung in uninterruptible `D` state, DCGM/Prometheus/Grafana telemetry froze at 05:48, and the system hard-locked until manual hardware reboot.
**Remedy:** Strictly eliminate `torch.cuda.empty_cache()` inside the optimization step loop. Revert `expandable_segments` in systemd units. Standardize on `max_seq_length = 1024` with PyTorch's native caching allocator.

## [BKM-047] Nightly Forge Autonomous Lifecycle & Failure Abort Law
**Context:** Automated maintenance pipelines (`field-notes-nightly.service`) must protect host DRAM and GPU VRAM when chaining heavy sequential phases (LoRA Fine-Tuning $\rightarrow$ Mass Scan $\rightarrow$ Subconscious Dreaming).
**Operational Mandates:**
1. **Pre-Flight VRAM Eviction Hard-Gate:** Always poll NVML/`nvidia-smi` for up to 30s. If physical VRAM is $\ge 1500\text{MB}$, abort training immediately.
2. **Atomic Maintenance Lock:** Write `run/maintenance.lock` before quiescing, and reject `/wake` ignition requests with `HTTP 423 Locked`.
3. **Failure-Abort Gate:** If LoRA training fails or returns non-zero, immediately abort the sweep and re-ignite the lab to operational state. Never fall through into uncoordinated daytime Mass Scans.
4. **Cgroup Memory Caps:** User systemd units must strictly enforce `MemoryHigh=5.5G` and `MemoryMax=6.5G` with `ManagedOOMMemoryPressure=kill`.

## [FEAT-492] Multi-Layer OS Kernel Watchdog & Forge Stability Hardening
**Status:** ACTIVE
**Code:** [/etc/sysctl.d/99-homelab-watchdog.conf](file:///etc/sysctl.d/99-homelab-watchdog.conf), [src/forge/train_expert.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/forge/train_expert.py#L190) — Kernel Auto-Recovery & SFT Isolation.
**Logic:** Establishes a 4-tier anti-hang architecture:
1. **Kernel Auto-Reboot:** `kernel.panic = 10`, `kernel.panic_on_oops = 1`, `kernel.hung_task_timeout_secs = 120`, and `kernel.hung_task_panic = 1` guarantee that any uninterruptible driver deadlock or oops automatically triggers a reboot in 10 seconds rather than freezing indefinitely.
2. **Native PyTorch Checkpointing:** `use_gradient_checkpointing = True` eliminates custom Triton JIT kernel compilation on Turing SM 7.5.
3. **Single-Process DataLoader:** `dataset_num_proc = 1`, `dataloader_num_workers = 0`, and `dataloader_pin_memory = False` eliminate multiprocessing IPC and pinned memory contention with the physical Xorg display server.
4. **Process Priority & Cgroup Tuning:** `field-notes-nightly.service` runs at `Nice=10` and `IOSchedulingClass=best-effort` to ensure GUI and kernel input subsystems retain priority.
**Rationale:** Prevents hard system lockups where NumLock freezes while ping remains responsive, ensuring the host is always self-healing.
**Mechanism:** `/etc/sysctl.d/99-homelab-watchdog.conf`, `HomeLabAI/src/forge/train_expert.py`, `HomeLabAI/config/systemd/field-notes-nightly.service`.

## [SCAR-036] Xorg Display vs. Unsloth Triton CUDA Context Mutex Contention
**Context:** When running Unsloth fine-tuning on a single GPU (RTX 2080 Ti) that simultaneously drives the physical Xorg desktop, display compositor, and streaming servers (Moonlight/Sunshine), Unsloth's custom Triton gradient checkpointing JIT kernels contest display buffer allocation locks.
**Impact:** At 02:02 on Aug 30, the system entered an unrecoverable D-state deadlock. ICMP ping continued responding via kernel softirq, but the Xorg event loop stalled, freezing NumLock LED toggles and requiring a physical power cycle.
**Remedy:** Switch gradient checkpointing from `"unsloth"` to standard PyTorch (`True`), isolate dataloader multiprocessing (`dataset_num_proc = 1`), and configure kernel hung task panic (`hung_task_panic = 1`, `kernel.panic = 10`) for automated crash recovery.

## [BKM-048] Host Silicon Stability Protocol (20% Performance Trade-Off for 100% Uptime)
**Philosophy:** In home lab federated environments where the compute node also serves as a display server and streaming host, always sacrifice 20% training throughput in exchange for guaranteed stability and non-blocking execution.
**Operational Rules:**
1. **Never use Triton dynamic JIT hooks** inside processes sharing the active Xorg display adapter.
2. **Always clamp dataloaders to single-process** (`num_workers = 0`, `pin_memory = False`) to prevent memory space collisions.
3. **Always enforce kernel hung task watchdog** (`hung_task_panic = 1`) to guarantee unattended recovery within 120 seconds.

## [BKM-049] The Delegation Execution Rulebook
**Parent Anchors:** `[VIBE-009]`, `[BKM-069]`, `[BKM-071]`, `[PHL-009]`, `[FEAT-522]`  
**Philosophy:** Multi-node federated delegation is governed by strict execution tiers and single-shot execution harnesses (`VIBE-009`). Systems achieve resilience by adhering to the Tri-Loop boundaries, owner tag invariants, safe patch mandates, and live progress inspection gates.
**Operational Rules:**
1. **The 3-Loop Diagnostic Mandate:** Enforce up to 3 diagnostic rounds on local silicon before escalating to cloud swarm or primary takeover.
2. **Story Owner Tag Invariant:** Stories tagged `[SWARM:*]` strictly forbid primary agent direct code mutations without exhausted delegation attempts.
3. **Safe-Patch Mandate:** Subagents must use `clara-dna_safe_patch` (or atomic patchers) for existing codebase files.
4. **Sovereign Topology Invariant:** Root dispatch routes to Atlas on KENDER 4090; leaf worker routes to Sisyphus-Junior (or Hephaestus) on M5 Air via `task(category="quick")`.
5. **Inspection Gate Law:** 5-minute watchdog is an inspection gate to probe token flow and abort stalled/zombie sessions.
6. **Diagnostic Routing:** Refer to `[BKM-071]` for failure diagnosis, circular trap prevention, and playbook indexing.

## [BKM-071] Delegation Playbook Index
**Parent Anchors:** `[FEAT-522]`, `[BKM-049]`, `[BKM-069]`, `[VIBE-009]`  
**Philosophy:** Ambient hook recall must remain ultra-lean, navigational, and invariant (`BKM-071`). The Delegation Playbook Index provides single-line routing pointers to the OpenAgent Handover Playbook, avoiding prompt bloat while grounding the agent in version control ground truth.
**Operational Rules:**
1. **Index Only Modus Operandi:** Strictly maintained as a lean single-line routing pointer into `OPENAGENT_HANDOVER_PLAYBOOK.md`.
2. **Synchronization Mandate:** Whenever the playbook is updated or refined, Section 0 and BKM-071 must be synchronized.
3. **Version Control Ground Truth:** §8 of the index mandates `git log`/`git diff` audits before modifying any delegation configuration.

## [BKM-081] The Sprint Append Ledger Protocol (The "Sprint Log")
**Status:** ACTIVE
**Colloquial Aliases:** "Sprint Log", "The Sprint Log", "Update the Sprint Log", "Log to the Sprint", "Save as a Sprint Log", "Sprint Append"
**Logic:** Whenever the operator or any agent says "sprint log", "log to the sprint", or "update the sprint log", it strictly and exclusively means appending a running chronological execution narrative and milestone verification trace directly to the bottom of the active sprint plan (`Portfolio_Dev/docs/sprints/active/SPRINT_PLAN_SPR_*.md`). Absolutely forbids creating separate, detached `SPRINT_LOG_*.md` satellite files.
**Rationale:** Prevents context fragmentation and cross-session amnesia by ensuring that planning specifications and chronological execution history reside in a single unified on-disk artifact.
**Mechanism:** `HomeLabAI/docs/Protocols.md` (BKM-081), `Portfolio_Dev/docs/sprints/active/SPRINT_PLAN_SPR_*.md`.

## [FEAT-493] Centralized Swarm Model Alias Registry
**Sprint:** SPR-66.0
**Status:** ACTIVE
**Logic:** Decouples autonomous swarm agent personas (`champion_reasoner`, `champion_coder`, `fast_worker`) from transient upstream model checkpoint names by defining a centralized alias block in `HomeLabAI/config/infrastructure.json`.
**Rationale:** Eliminates brittle, multi-file reconfigurations when updating resident models on Apple Silicon or KENDER.
**Mechanism:** `HomeLabAI/config/infrastructure.json`, `HomeLabAI/src/tests/delegate.py`.

## [FEAT-494] [CONSOLIDATED] benchmarks.html 3-Tab Federated Silicon Workbench (Model Telemetry)
**Sprint:** SPR-66.0 / SPR-102.0 / SPR-107.0
**Status:** CONSOLIDATED (Hypothetical ROI calculator DEFEATURED; superseded by [FEAT-525] and [FEAT-552] Empirical Telemetry; Sidebar navigation aligned to 'Model Telemetry' in SPR-107.0)
**Logic:** Upgrades `benchmarks.html` from a single-node snapshot into a streamlined 3-tab workbench grounded entirely in authenticated physical data stores. In Sprint 107.0, sidebar navigation on `notes.jason-lab.dev` was formally renamed from "Model Benchmarks" to **"Model Telemetry"** to reflect the retirement of synthetic benchmark sweeps (`FEAT-495`) in favor of continuous passive execution telemetry (`FEAT-496`, `FEAT-525`).
- **Tab 1 (Live Round Table Elapsed Time):** Physical deliberation checkpoints backed by `Portfolio_Dev/field_notes/data/round_table_deltas.json` (`[FEAT-525]`).
- **Tab 2 (Model Throughput):** Real-time generation throughput and workload events backed by `Portfolio_Dev/field_notes/data/live_usage_stream.jsonl` (`[FEAT-496]`).
- **Tab 3 (Sprint Delegation Gains):** Swarm delegation volume and financial sovereign savings backed by `Portfolio_Dev/field_notes/data/delegation_runs.json` and `HomeLabAI/data/delegation_ledger.jsonl` (`[FEAT-552]`).
**Rationale:** Eliminates misleading hypothetical estimations in favor of authenticated empirical telemetry from live homelab workloads.
**Mechanism:** `Portfolio_Dev/field_notes/benchmarks.html`, `Portfolio_Dev/field_notes/mission-control.js`, `Portfolio_Dev/field_notes/benchmarks.js`, `Portfolio_Dev/field_notes/data/round_table_deltas.json`, `Portfolio_Dev/field_notes/data/live_usage_stream.jsonl`, `Portfolio_Dev/field_notes/data/delegation_runs.json`.

## [FEAT-495] Dynamic Auto-Discovery Benchmark Engine & Service De-escalation
**Sprint:** SPR-66.0 / SPR-102.0
**Status:** RETIRED / DECOUPLED (Synthetic nightly sweep decoupled in Sprint 102 Story 102.20; superseded by [FEAT-496] Continuous Passive Telemetry)
**Logic:** Originally dynamically queried model endpoints to discover resident models. In Sprint 102 (`Story 102.20`), synthetic nightly benchmark sweeps in `nightly_forge.py` were retired in favor of continuous passive telemetry harvested from real multi-seat production workloads (`[FEAT-496]`), eliminating synthetic token burn and needless endpoint wakes.
**Rationale:** Real production dispatches provide higher-fidelity hardware calibration than synthetic probe pings.
**Mechanism:** `Portfolio_Dev/field_notes/bench_models.py`, `HomeLabAI/src/infra/nightly_forge.py`.

## [FEAT-496] Passive Real-Time Swarm Telemetry Stream
**Sprint:** SPR-66.0 / SPR-102.0
**Status:** ACTIVE
**Logic:** Automatically logs real-world task execution metrics (seat, model, duration, token volume, throughput) to `Portfolio_Dev/field_notes/data/live_usage_stream.jsonl` upon every `delegate.py` completion, rendering a live workload activity waterfall and scatter plot on `benchmarks.html`. Full 83+ authentic record history displayed in reverse chronological order with sticky table headers.
**Rationale:** Provides "free benchmarking" and real-time operational visibility into active hardware utilization under real production workloads.
**Mechanism:** `HomeLabAI/src/tests/delegate.py`, `Portfolio_Dev/field_notes/data/live_usage_stream.jsonl`, `Portfolio_Dev/field_notes/benchmarks.html`, `Portfolio_Dev/field_notes/benchmarks.js`.

## [FEAT-497] Federated Silicon Multi-Node Live Certification
**Sprint:** SPR-66.0
**Status:** ACTIVE
**Logic:** End-to-end integration certification across all 4 federated tiers (M5 Air at 16.07 tok/s, KENDER 4090 at 121.3 tok/s, Linux z87, and Cloud Swarm) validating live shakedown execution, passive telemetry logging, and dashboard rendering.
**Rationale:** Enforces the "LIVE IS GOD" mandate ensuring production silicon health.
**Mechanism:** `HomeLabAI/src/tests/delegate.py`, `Portfolio_Dev/SPRINT_PLAN_SPR_66_0.md`.

## [FEAT-498] Cumulative Sovereign Token Ledger & Realized ROI Accumulator
**Sprint:** SPR-66.0
**Status:** ACTIVE
**Logic:** Establishes a unified lifetime sovereign token counter and financial ROI ledger in `Portfolio_Dev/field_notes/data/cumulative_tokens.json`. Automatically tapped by `delegate.py`, `router.py` (Web Intercom & Mice Debate turns), and `nightly_forge.py` (archive scans). Accumulates total sovereign tokens generated, local electricity cost at $0.15/kWh, and realized dollar savings vs. commercial cloud APIs ($3.00/MTok Claude 3.5 Sonnet).
**Rationale:** Transitions the benchmarks dashboard from hypothetical volume estimations to an authentic, real-time "My Realized ROI" counter reflecting actual homelab value delivery.
**Mechanism:** `HomeLabAI/src/infra/cumulative_telemetry.py`, `HomeLabAI/src/v5/foyer/router.py`, `HomeLabAI/src/tests/delegate.py`, `Portfolio_Dev/field_notes/benchmarks.html`.

## [FEAT-499] Role-Hardware Abstraction & Sovereign Configuration Decoupling
**Sprint:** SPR-67.0
**Status:** ACTIVE
**Logic:** Decouples persona and cognitive role identifiers (`DEEP_THOUGHT`) from physical hardware seat names (`M5_AIR`, `KENDER`, `localhost`). Updates `config/infrastructure.json` to assign Deep Thought's primary target to `M5_AIR` (24GB Unified Memory / 32k context) with `KENDER` (RTX 4090) fallback, freeing the 4090 for high-throughput coding tasks.
**Rationale:** Eliminates hardcoded hardware assumptions and allows flexible role reallocation across heterogeneous silicon.
**Mechanism:** `HomeLabAI/config/infrastructure.json`, `HomeLabAI/src/nodes/thought_node.py`.

## [FEAT-500] Dynamic Deep Thought Multi-Seat Prober & Dual-Check Gate
**Sprint:** SPR-67.0
**Status:** ACTIVE
**Logic:** Implements a dynamic, ping-first and stick prober in `speculative_triage.py`. Probes Apple M5 Air (`:8000` OpenAI REST) first. If responsive, locks to M5 Air; if sleeping or unreachable, falls back to Kender (`:11434` Ollama), and finally to local vLLM (`:8088`), maintaining full backward compatibility and zero-delay local fallback.
**Rationale:** Guarantees zero downtime and resilient multi-seat speculative triage across heterogeneous APIs (oMLX OpenAI vs Ollama).
**Mechanism:** `HomeLabAI/src/logic/speculative_triage.py`, `HomeLabAI/src/nodes/loader.py`, `HomeLabAI/src/v5/foyer/router.py`.

## [FEAT-501] M5 Air Sovereign Deep Thought 5x5 Silicon Certification
**Sprint:** SPR-67.0
**Status:** ACTIVE
**Logic:** Comprehensive 5x5 multi-turn live fire test validating deep CoT reasoning (`Qwen3.8-27B-4bit` on M5 Air at 16.0 tok/s, 18W power envelope) with dual-console routing and stage ledger synchronization.
**Rationale:** Enforces the "LIVE IS GOD" mandate certifying production silicon health.
**Mechanism:** `HomeLabAI/src/debug/test_live_fire_5x5_m5.py`, `Portfolio_Dev/SPRINT_PLAN_SPR_67_0.md`.

## [FEAT-517] Hibernation Master Switch
**Sprint:** SPR-70.0
**Status:** ACTIVE
**Logic:** Master configuration switch in `config/infrastructure.json` under `"hibernation": {"enabled": false}`. In `manager.py:_watchdog_loop`, completely bypasses `stop_lab(reason="AFK_TIMEOUT")` when `enabled == false`. In `router.py`, suppresses disconnect-aware delayed shutdown timers.
**Rationale:** Preserves models permanently in VRAM for interactive developer workflows without unexpected hibernation.
**Mechanism:** `HomeLabAI/config/infrastructure.json`, `HomeLabAI/src/v5/ignition/manager.py`, `HomeLabAI/src/v5/foyer/router.py`.

## [FEAT-518] Double Kickstart Warmup Race Condition Remediation
**Sprint:** SPR-70.0
**Status:** ACTIVE
**Logic:** In `cognitive_hub.py:bridge_signal_clean`, excludes engine warming notifications (`"warming"`, `"warming its anchors"`) from non-JSON prose fallback triage synthesis. In `speculative_triage.py:_is_valid_triage`, rejects any triage dict containing warming residue.
**Rationale:** Eliminates the flaw where cold engines yielding transient warming strings were accepted as completed triage results, dropping the first user message.
**Mechanism:** `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/logic/speculative_triage.py`, `HomeLabAI/src/tests/test_double_kickstart_remediation.py`.

## [FEAT-519] Triage Context Squeeze & Token Cap
**Sprint:** SPR-70.0
**Status:** ACTIVE
**Logic:** Suppresses `round_table_memory` injection during triage dispatch in `cognitive_hub.py:_process_node_stream`. Enforces explicit `max_tokens: 128` on triage thinking calls.
**Rationale:** Prevents multi-turn conversational history (7k+ tokens) from inflating triage prompts and tripping vLLM's 8,192 token limit (`400 Bad Request`).
**Mechanism:** `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/nodes/loader.py`, `HomeLabAI/src/tests/test_triage_context_squeeze.py`.

## [FEAT-520] Triage Routing Forced Playwright Test Harness
**Sprint:** SPR-70.0
**Status:** ACTIVE
**Logic:** Deterministic unit and headless Chromium Playwright test suite validating Pinky vs. Brain routing. Asserts DOM element rendering (`.msg-source.pinky`, `.msg-source.brain`) on `intercom.html`.
**Rationale:** Provides regression prevention and verifies end-to-end speaker identity in the UI.
**Mechanism:** `HomeLabAI/src/tests/test_triage_routing_forced.py`.

## [FEAT-521] 5x5 Dead Air Time & Liveliness Benchmark Report
**Sprint:** SPR-70.0
**Status:** ACTIVE
**Logic:** Precision DOM telemetry ledger tracking every intermediate token and tic in `test_perf_5x5_timed.py`. Computes `dead_air_with_crosstalk`, `dead_air_without_crosstalk`, and `crosstalk_heavy_lifting_pct`.
**Rationale:** Quantifies the psychological latency reduction provided by intermediate system crosstalk during multi-model inference.
**Mechanism:** `HomeLabAI/src/debug/test_perf_5x5_timed.py`, `Portfolio_Dev/field_notes/DEAD_AIR_LIVELINESS_REPORT.md`.

## [FEAT-523] Continuous Interest Multiplier Pacing
**Sprint:** SPR-70.0 / SPR-102.0 / SPR-105.0
**Status:** ACTIVE
**Logic:** Redefines conversational token budgeting from a discrete binary ternary step function into a continuous mathematical scalar multiplier: `max(0, int(current_interest * max_token_ceiling))`. In Sprint 105.0 post-stabilization, excised legacy arbitrary per-node base floors (`300` for Thought, `80` for Brain, `60` for Pinky) in `calculate_pacing_ceiling()` that previously prevented fuel from ever tapering to zero. Interest is restored as the sole universal currency shaping turn headroom across all sovereign personas; when interest remains flat, each persona receives the identical headroom ceiling.
**Rationale:** Preserves conversational dynamism across the interest spectrum, eliminates the jarring runaway verbosity cliff when interest slightly crosses discrete thresholds, and guarantees that turns naturally conclude without residual unearned token floors.
**Mechanism:** `HomeLabAI/config/infrastructure.json`, `HomeLabAI/src/logic/cognitive_hub.py` (`calculate_pacing_ceiling()`, `format_pacing_line()`), `HomeLabAI/src/tests/test_cognitive_hub_pacing.py`.


## [FEAT-524] LIVE IS GOD Invariant Bytecode Gate
**Sprint:** SPR-70.0
**Status:** ACTIVE
**Logic:** Pytest autouse fixture in `conftest.py` comparing `local_commit` (git HEAD) against `served_commit` on `http://127.0.0.1:8765/status`. Hard-aborts any live test if the served lab is running stale bytecode.
**Rationale:** Strictly enforces the invariant "LIVE IS GOD", guaranteeing tests never pass falsely against outdated daemon processes.
**Mechanism:** `HomeLabAI/src/tests/conftest.py`.

## [FEAT-525] Round Table Delta-T Telemetry & Blackboard Drawer UI
**Sprint:** SPR-70.0 / SPR-102.0 / SPR-103.0
**Status:** ACTIVE
**Code:** [field_notes/benchmarks.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/benchmarks.js#L380) — Round Table Delta-T Telemetry & Blackboard Drawer UI.
> [!NOTE] RECONNECTED (Sprint 103 / FEAT-645): Reconnected to active Deep Thought execution in the Tri-Node Handover Relay ($d_{\text{thought}} > 0$). Restores persistent benchmark recording to `round_table_deltas.json` across all brain-led multi-actor deliberations.

**Logic:** Physical silicon stopwatch telemetry engine tracking the 5 sequential deliberation stages (Triage $\rightarrow$ Pinky $\rightarrow$ Brain $\rightarrow$ Deep Thought / Oracle $\rightarrow$ Pinky Judgment / Summary). Telemetry recording is strictly and exclusively bounded to Full Round Table turns ($d_{\text{brain}} > 0$ and $d_{\text{thought}} > 0$), bypassing single-actor casual dialogue turns to maintain pure multi-actor benchmark fidelity. Rendered in `benchmarks.html` via cumulative canvas waterfall charts and expandable Blackboard Ledger cards. In Sprint 102, re-engineered turn sequencing to guarantee persistent monotonic integer indexing (`len(records) + 1`) across hub restarts, captured the operator's prompt into `round_table_deltas.json`, and rendered the prompt directly inside styled drawer cards.
**Rationale:** Eliminates synthetic multipliers and conversational noise, delivering authentic physical benchmarks of multi-actor deliberation dynamics.
**Mechanism:** `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/memory/blackboard_ledger.py`, `Portfolio_Dev/field_notes/benchmarks.html`, `Portfolio_Dev/field_notes/benchmarks.js`, `Portfolio_Dev/field_notes/data/round_table_deltas.json`.

## [FEAT-537] Universal Common Hash Key & Attendant-Native Rolling Reset Engine
**Sprint:** SPR-71.0 / SPR-81.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py) — Universal Common Hash Key & Attendant-Native Rolling Reset Engine.
**Logic:** Enforces bidirectional commit hash matching across all WebSocket handshakes while breaking circular build commit loops. Post-commit hooks in `HomeLabAI` and `Portfolio_Dev` evaluate modified files against risk tiers, writing a 30-minute rolling quiet-window countdown to `field_notes/data/pending_reset.json`. Foyer Router (`router.py`) internally evaluates `pending_reset.json` inside its 60-second maintenance loop (`scheduled_tasks_loop`). When `now >= timer_expiry_ts` and `pending_action != "NONE"`:
1. `SOFT_RELOAD` (node/resident logic changes): Hot-reloads resident subprocesses in-memory via `ResidentManager.boot_all()`, preserving vLLM GPU caches and HTTP/WS socket listeners.
2. `DEEP_RESET` (core router/infra/config changes): Gracefully drains connections, flushes state, and executes an in-place process re-execution (`os.execv`) under `lab-attendant.service`.
Foyer Router also pre-checks `X-Client-Commit` header (rejects with HTTP 409 Conflict) and WebSocket handshake frame `client_commit` (rejects with WS 1008 Close) when dirty or stale.
**Rationale:** Closes the "Uptime Preservation Trap" permanently without circular commit churn or detached watchdog scripts. Eliminates zombie dirty states by embedding the rolling reset evaluator directly inside the 24/7 resident Attendant service.
**Mechanism:** `HomeLabAI/src/v5/foyer/router.py`, `HomeLabAI/src/infra/git_reset_hook.py`, `Portfolio_Dev/field_notes/intercom_v2.js`, `Portfolio_Dev/field_notes/build_site.py`, `Portfolio_Dev/field_notes/data/pending_reset.json`, `Portfolio_Dev/field_notes/data/git_anchor.json`.

## [FEAT-538] Ephemeral Triage Filter & Session De-Duplication
**Sprint:** SPR-71.0
**Status:** ACTIVE
**Logic:** Excludes ephemeral JSON triage routing frames from `sessionStorage` in `intercom_v2.js`. Browser history restoration (`loadHistory()`) strictly preserves human dialogue and insights while preventing stale, stacked triage boxes across page reloads and reconnects.
**Rationale:** Prevents UI clutter and false perception of duplicate triage execution upon browser reconnections.
**Mechanism:** `Portfolio_Dev/field_notes/intercom_v2.js`.

## [FEAT-539] Auto-Regressive Context Isolation & Domain Taxonomy
**Sprint:** SPR-71.0 / Superseded Sprint 103
**Status:** ACTIVE (Partially Superseded)
> [!NOTE] PARTIALLY SUPERSEDED (Sprint 102/103 / FEAT-523): The 150-token hardcoded clamp for `vibe == 'CASUAL'` and `importance < 0.3` is excised in Sprint 103. Token budgeting across all turns is modulated smoothly by continuous scalar interest (`FEAT-523`) via `infrastructure.json:interest_pacing` ($\operatorname{clamp}(\operatorname{int}(\text{interest} \times 150), 32, 1500)$).

**Logic:** Dynamically bounds `ContextScope.TURN` and modulates token budget via continuous interest pacing. Sanitizes `round_table_memory` against unclosed JSON blocks, excessive whitespace, and bounds session memory to the last 10 turns. Refines domain taxonomy to cleanly distinguish between `work_history` (18-year Intel/silicon career archive) and `acme_lab_history` (internal Acme Lab system events & DNA).
**Rationale:** Eliminates auto-regressive context pollution and looping spam on simple greeting turns without prompt lecturing.
**Mechanism:** `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/memory/blackboard_ledger.py`.

## [FEAT-540] Multi-Collection CLaRa-DNA Vector Pre-Triage
**Sprint:** SPR-72.0
**Status:** ACTIVE
**Logic:** Sub-20ms CPU vector similarity probe across ChromaDB port 8001 collections (`behavioral_dna`, `feature_dna`, `long_term_wisdom`, `career_ledger`, `blackboard_ledger_dna`) preceding LLM routing. Uses top-1 cosine distance to pre-seed behavioral guidance with candidate topic anchors or detect casual open dialogue without regex heuristics.
**Rationale:** Restores strict BKM-015 compliance by eliminating all hardcoded regexes and keyword overrides.
**Mechanism:** `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/tests/test_vector_pre_triage.py`.

## [FEAT-541] Two-Stage Zero-Duplicate RAG Cache
**Sprint:** SPR-72.0
**Status:** ACTIVE
**Logic:** In-memory SHA256-keyed session retrieval cache (`self._rag_cache`) in `CognitiveHub`. Stores pre-triage document chunks and envelopes, granting downstream Round Table deliberation stages instant 0ms retrieval without redundant vector database queries.
**Rationale:** Eliminates 40–80ms of dead air and redundant compute during multi-actor turns.
**Mechanism:** `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/tests/test_rag_cache.py`.

## [FEAT-542] 6-Archetype Semantic Triage Matrix
**Sprint:** SPR-72.0
**Status:** ACTIVE
**Logic:** Prompt-engineered native classification matrix for the Unified 3B model covering `CASUAL`, `WYWO`, `HISTORICAL`, `OPERATIONAL`, `FORENSIC`, and `META` archetypes. Certified against live silicon without regex fallbacks.
**Rationale:** Ensures pure model-driven vibe and domain classification adhering to BKM-015.
**Mechanism:** `HomeLabAI/src/logic/triage_engine.py`, `HomeLabAI/src/tests/test_live_vibe_matrix.py`.

## [FEAT-543] CognitiveHub Hot-Reload & Dynamic Resident Sync
**Sprint:** SPR-72.0
**Status:** ACTIVE
**Logic:** REST endpoint `POST /reload_residents` dynamically reloads `logic.cognitive_hub` and `logic.triage_engine` via `importlib.reload()`, re-instantiating `CognitiveHub` live in < 100ms without restarting the daemon service.
**Rationale:** Enables instantaneous prompt engineering and routing iteration without 40s silicon quiescence downtime.
**Mechanism:** `HomeLabAI/src/v5/foyer/router.py`.

## [FEAT-544] Continuous Scalar Rubric & Triage Axis Decoupling
**Sprint:** SPR-73.0
**Status:** ACTIVE
**Logic:** Decouples `vibe`, `domain`, `addressed_to`, and scalars (`casual`, `intrigue`, `importance`) into orthogonal axes. Replaces single-point exemplar clamping with 3-tier continuous scoring rubrics (Low $\le 0.3$, Mid $0.4–0.7$, High $\ge 0.8$) to support nuanced scalar output.
**Rationale:** Prevents the 3B model from snapping to binary extremes (`0.9` or `0.1`) during conversational engineering dialogue.
**Mechanism:** `HomeLabAI/src/nodes/lab_node.py`, `HomeLabAI/src/logic/cognitive_hub.py`.

## [FEAT-545] CLaRa-DNA & Blackboard Vector Pre-Triage Expansion
**Sprint:** SPR-73.0
**Status:** ACTIVE
**Logic:** Expands `vector_pre_triage.py` to query `behavioral_dna` (BKM protocols), `feature_dna`, `long_term_wisdom`, `career_ledger`, and `short_term_stream`/`lab_journal` (conversation history) before LLM routing.
**Rationale:** Closes the "BKM is META" gap and eliminates false casual suppression hints on prior-turn and meta-architectural references.
**Mechanism:** `HomeLabAI/src/logic/vector_pre_triage.py`.

## [FEAT-546] Discourse-Aware Semantic Meta Intent Grounding
**Sprint:** SPR-73.0
**Status:** ACTIVE
**Logic:** Grounding of implicit supervisory feedback, prompt tuning, scalar adjustments, and previous-turn references into `vibe: META`, `domain: feedback`/`lab_internal` without requiring literal `"feedback:"` prefixes.
**Rationale:** Aligns triage with natural engineer dialogue and prevents feedback from falling into conversational banter.
**Mechanism:** `HomeLabAI/src/nodes/lab_node.py`, `HomeLabAI/src/logic/cognitive_hub.py`.

## [FEAT-547] Brain Anti-Recursion Stop Tokens & Clamping
**Sprint:** SPR-73.0
**Status:** ACTIVE
**Logic:** Enforces explicit stop token boundaries (`\n---\n\n**Visible Consensus**`, `\n\n**Visible Consensus**:`, `\nHuman:`) in `nodes/loader.py` and token budget clamping.
**Rationale:** Eliminates runaway 25+ recursive `<thought>` loops in Brain archive generation.
**Mechanism:** `HomeLabAI/src/nodes/loader.py`.

## [FEAT-557] Sprint Documentation Grooming & Dedicated Sprint DNA ChromaDB Collection
**Sprint:** SPR-76.0
**Status:** ACTIVE
**Logic:** Grooms, standardizes, and indexes historical and active sprint documents (`SPRINT_PLAN_*.md`, `SPRINT_REPORT_*.md`, retrospectives) into a dedicated ChromaDB collection (`sprint_dna` on port 8001).
**Rationale:** Prevents context window bloat when researching historical sprint decisions and story evolution. Decouples sprint narrative history and phase intent from raw codebase architecture (`feature_dna`) and invariant operational rules (`behavioral_dna`), enabling sub-millisecond semantic retrieval via `clara-dna` MCP tools and ambient hooks.
**Mechanism:** `HomeLabAI/src/curator/sync_sprint_dna.py`, ChromaDB collection `sprint_dna`, and `clara-dna` MCP server routing.

## [FEAT-567] Orchestrator Memory Guard & AST Import Linter (Zero-Torch Enforcement)
**Sprint:** SPR-77.0
**Status:** ACTIVE
**Logic:** Automated AST pre-commit check and test assertion suite verifying that orchestrator Python scripts and local test fixtures do not import `torch`, `torchvision`, or `sentence_transformers`. Enforces offloading of dense vector embedding tasks to remote silicon (M5 Air port 8000 / vLLM port 8088) or precomputed cache fixtures.
**Rationale:** Prevents catastrophic out-of-memory (OOM) host crashes and Xorg desktop resets caused by loading multi-gigabyte PyTorch C-arenas inside the 16GB z87 orchestrator runtime.
**Mechanism:** `HomeLabAI/config/hooks/check_zero_torch.py`, `HomeLabAI/docs/Protocols.md#BKM-054`, and pytest memory guard fixture.

## [FEAT-568] In-Place Single-Card Surgical Save & Fast-Path ChromaDB Sync
**Sprint:** SPR-77.0
**Status:** ACTIVE
**Logic:** Replaces bulk full-array page saves in Wisdom Studio with discrete per-card unlocking and atomic single-document ChromaDB upserts (`/wisdom/save_card`). Surgical JSON entry replacement coupled with direct ChromaDB `collection.upsert(ids=[card_id], ...)` on port 8001.
**Rationale:** Reduces vector synchronization latency to <15ms, prevents accidental clobbering across unedited cards, and eliminates memory-intensive batch vector re-indexing.
**Mechanism:** `Portfolio_Dev/field_notes/wisdom.html`, `HomeLabAI/src/v5/foyer/router.py` (`handle_wisdom_save_card`).

## [FEAT-569] Reactive Semantic Bucket Selector & Dynamic Theme Assignment
**Sprint:** SPR-77.0
**Status:** ACTIVE
**Logic:** In-place `<select>` dropdown binding individual wisdom items directly to the 5 canonical buckets in `buckets.json`. Dynamically updates the card's accent border, metadata `bucket_id`, theme tags, and vector metadata in real time.
**Rationale:** Eliminates manual text-based bucket configuration and ensures taxonomy compliance across the JITC cognitive pipeline.
**Mechanism:** `Portfolio_Dev/field_notes/wisdom.html`, `Portfolio_Dev/field_notes/data/buckets.json`.

## [FEAT-570] Point-in-Time Silicon Benchmark Calibration & Service De-escalation
**Sprint:** SPR-77.0
**Status:** ACTIVE
**Logic:** Retires `bench-models-exporter.service` and returns `bench_models.py` to pure single-run execution mode (`--once`). Calibrates federated hardware tiers strictly on-demand or during scheduled nightly forge maintenance (`src/infra/nightly_forge.py` Step 9). Continuous telemetry remains 100% passive via `FEAT-496` and `FEAT-525`.
**Rationale:** Eliminates phantom inference traffic, background GPU prompt generation, process restart loops, and socket churn on port 8011, ensuring zero unprompted server load.
**Mechanism:** `Portfolio_Dev/field_notes/bench_models.py`, `HomeLabAI/src/infra/nightly_forge.py`.

## [FEAT-581] Paper Dataset Architecture & Discrete Storage
**Sprint:** SPR-78.0
**Status:** PROPOSED
**Code:** [Portfolio_Dev/papers/manifest.json](https://github.com/kEnder242/Portfolio_Dev/blob/main/papers/manifest.json) — Discrete Paper Dataset Storage.
**Logic:** Establishes discrete JSON document storage under `Portfolio_Dev/papers/` indexed by `manifest.json`. Papers own structural hierarchy (Sections and Paragraphs with UUIDs) and prose ("cached word collections"), decoupling compositional essays from atomic DNA vector stores.
**Rationale:** Eliminates concurrent write collisions between human operators and autonomous agents while providing clean git diff tracking for evolving manuscripts.
**Mechanism:** `Portfolio_Dev/papers/manifest.json`, `Portfolio_Dev/papers/paper_jitc_intuition.json`, and Foyer REST API `/paper/*`.

## [FEAT-582] Cross-Collection DNA Citation Engine
**Sprint:** SPR-78.0
**Status:** PROPOSED
**Code:** [Portfolio_Dev/scripts/build_writer.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/scripts/build_writer.py) — Cross-Collection DNA Citation Engine.
**Logic:** Resolves lightweight citation pointer arrays (`["PHL-002", "FEAT-104", "ARXIV:2305.12345"]`) across multiple DNA stores (`philosophy_dna`, `feature_dna`, `discovery`, `sprint_dna`, and `RESEARCH_SYNTHESIS.md`) into human-readable epigraph quotes, code anchor links, and arXiv-compliant LaTeX `\cite{...}` entries.
**Rationale:** Implements the "Pointers, Not Copies" invariant, allowing manuscripts to dynamically reference evolving lab DNA without content duplication.
**Mechanism:** `Portfolio_Dev/scripts/build_writer.py`, `Portfolio_Dev/field_notes/data/dna_manifest.json`, and `references.bib` generator.

## [FEAT-583] Thought Organizer UI: Organization Tree & Review Inspector
**Sprint:** SPR-78.0
**Status:** PROPOSED
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — Thought Organizer UI: Organization Tree & Review Inspector.
**Logic:** Provides a multi-paper thought organizing interface in `writer.html`. Features a structural Organization Tree View allowing visual slotting and drag-and-drop of DNA citation chips between Section/Paragraph containers, coupled with an in-place single-card Review Inspector side panel displaying origin quotes, synthesis text, and anchors using the `wisdom.html` layout.
**Rationale:** Decouples structural thought organization from word-level synthesis, allowing rapid outlining and deep inspection of source material without visual clutter.
**Mechanism:** `Portfolio_Dev/field_notes/writer.html`, `SortableJS` drag-and-drop handler, and inspector DOM controller.

## [FEAT-584] Synthesis Reflow & 3-Tier Revision Carousel
**Sprint:** SPR-78.0
**Status:** PROPOSED
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — Synthesis Reflow & 3-Tier Revision Carousel.
**Logic:** Hydrates the structural thought tree into continuous prose in the Synthesis View. Moving citation chips marks paragraph containers `dirty`, activating an actionable `[⚡ Revise / Re-synthesize]` flow powered by the sovereign engine. Paragraphs maintain a 3-tier revision array navigable via `< >` carousel arrows inside the inspector panel.
**Rationale:** Enables surgical, cascade LLM wordsmithing that adapts to altered structural bone associations without disrupting adjacent unedited paragraphs.
**Mechanism:** `writer.html` synthesis renderer, Foyer REST `/paper/synthesize` endpoint, and paragraph revision history state.

## [FEAT-585] Multi-Tier Paper JSON Schema & Invariant Validator
**Sprint:** SPR-79.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/scripts/validate_paper_schema.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/scripts/validate_paper_schema.py) — Multi-Tier Paper JSON Schema & Invariant Validator.
**Logic:** Enforces schema invariants for hierarchical manuscript datasets (`papers/*.json`). Supports multi-tier `bone_collections` and `citations` attached at Paper Root, Section Nodes, and Paragraph Containers. Validates UUID uniqueness, citation syntax across registered DNA domains (`PHL`, `BKM`, `FEAT`, `DISC`, `ARXIV`, `GEM`, `WIS`, `LAB`), and ensures authentic author prose integrity.
**Rationale:** Provides machine-verifiable data structures allowing sovereign agents to inspect and propose structured modifications through automated schema gates without data corruption.
**Mechanism:** `Portfolio_Dev/scripts/validate_paper_schema.py`, Foyer REST `/paper/validate`, and `HomeLabAI/src/v5/foyer/router.py`.

## [FEAT-586] Multi-Tier Contextual Action Bar & Prose-DNA Alignment Toolbox
**Sprint:** SPR-79.0
**Status:** PROPOSED
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — Multi-Tier Contextual Action Bar & Prose-DNA Alignment Toolbox.
**Logic:** Context-sensitive expandable action bar attached across all structural levels (`Paper Root`, `Section Node`, and `Paragraph Container`). Clicking any structural node expands a localized header exposing:
1. `[✨ Review / Consistency Check]`: Evaluates prose against attached bone collections/citations. Any citation lacking grounding in the prose is flagged as inconsistent or a prune candidate; ungrounded citations flag the node as `dirty`.
2. `[🔍 Search References / JITC Discovery]`: Analyzes written prose at that structural tier and queries vector memory (ChromaDB `philosophy_dna`, `feature_dna`, `discovery`, `sprint_dna`, and `RESEARCH_SYNTHESIS.md`) to bubble up unattached citations/bones that belong there according to the current prose.
3. Expandable toolbar of level-specific actions (e.g., tier-level synthesis, prune unreferenced bones, bulk attach recommended citations).
**Rationale:** Bridges the human wordsmithing workflow with sovereign vector memory, allowing the human author to perform targeted consistency audits and proactive reference discovery at any structural granularity without losing sovereign control.
**Mechanism:** `Portfolio_Dev/field_notes/writer.html`, Foyer REST `/paper/review_consistency`, `/paper/discover_citations`, and AST node header controllers.

## [FEAT-587] Unified Hybrid Action Gutter & Reversion Engine
**Sprint:** SPR-80.0
**Status:** PROPOSED
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — Unified Hybrid Action Gutter & Reversion Engine.
**Logic:** Implements a distraction-free wordsmithing interface in `writer.html`'s Writing View. Replaces static clutter buttons with a floating, semi-translucent action pill (`.hover-action-pill`) that smoothly fades in on cursor hover (`:hover`) across title blocks, section headers, and paragraph containers. Provides seamless click targets for citation epigraphs and structural badges. Integrates a Two-Tier Discard Engine: (1) Paragraph-level discard (`[↩️ Discard Changes]`) that clears dirty flags, empties pending citations, and reverts prose drafts to baseline, and (2) Global paper rollback (`[↩️ Revert to Disk]`) that re-fetches pristine JSON datasets from Foyer.
**Rationale:** Preserves the Sovereign Human Author principle by providing an immersive, clean manuscript canvas while keeping high-velocity consistency checks, discovery queries, and safe rollback actions just a hover or click away.
**Mechanism:** `Portfolio_Dev/field_notes/writer.html`, CSS hover transitions, review drawer rollback controller, and Foyer `/paper/load` integration.

## [FEAT-588] Context-Aware Water-Level DNA Palette & Micro-Surface Controller
**Sprint:** SPR-80.0
**Status:** PROPOSED
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — Context-Aware Water-Level DNA Palette & Micro-Surface Controller.
**Logic:** Dynamically binds the right-hand DNA Palette to whichever AST structural node (Paper Root, Section, or Paragraph) is active/focused in the Tree Outliner or Writing View. Structures the Palette into a Dual-Zone "Water Level" layout:
1. Above the Waterline: Currently attached citations and bone collections with single-click `[✖]` submerge/detach actions.
2. The Waterline: Interactive divider displaying real-time attached vs. suggested counts.
3. Below the Waterline: Real-time suggestions ranked by semantic relevance to the active node's prose (querying ChromaDB Port 8001 / Foyer `/paper/discover_citations`) plus filtered search results, with single-click `[+]` surface/attach actions and micro-drag support across the waterline.
**Rationale:** Eliminates cross-screen drag-and-drop fatigue and viewport scrolling friction, allowing the author to rapidly curate, attach, and prune citations with millisecond single-click speed.
**Mechanism:** `Portfolio_Dev/field_notes/writer.html`, `STATE.activeContext` binding, and ChromaDB vector query pipeline.

## [FEAT-589] Public Paper Publishing Pipeline & Read-Only Showcase
**Sprint:** SPR-81.0
**Status:** DEFERRED (PROPOSED)
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — Public Paper Publishing Pipeline & Read-Only Showcase.
**Logic:** Adds a `[📢 Publish Paper]` action in `writer.html`. Freezes an immutable snapshot of the active paper dataset (`www_deploy/data/papers/PAPER-001_<revision>.json`), bakes in all referenced citation origin quotes and narratives (decoupling the public reader from local ChromaDB/CLaRa-DNA residency), and compiles a standalone read-only publication viewer at `www_deploy/papers.html`. Supports multiple revision histories per manuscript with diff navigation.
**Rationale:** Preserves the sovereign human author workflow while providing an airlocked public dissemination channel. Citations are 100% baked into the snapshot bundle so external public visitors have complete grounding without querying internal ChromaDB (Port 8001). The pipeline is strictly a one-way street (read-only publication with zero re-import dependency), eliminating citation loss and drift.
**Mechanism:** `Portfolio_Dev/scripts/publish_paper.py`, `www_deploy/papers.html`, and Foyer `/paper/publish` endpoint.

## [FEAT-590] Sovereign Prose-First Layout & Unified Hover Toolbox
**Sprint:** SPR-81.0
**Status:** PROPOSED
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — Sovereign Prose-First Layout & Unified Hover Toolbox.
**Logic:** Refines the wordsmithing manuscript experience in `writer.html`:
1. Sets default workspace view to `🌊 Writing View` on initial load.
2. Inverts paragraph DOM sequence to position human author prose on top, with supporting citation epigraphs and anchors positioned underneath as footnotes.
3. Unifies floating gutter pills and inline banner buttons into a consolidated `.toolbox-hover-pill` (`[✍️ Wordsmith]`, `[🔍 Discover]`, `[↩️ Discard]`).
4. Wires single-click auto-open for the Wordsmithing Drawer (`#wordsmithing-drawer`), pre-loading consistency analysis, paragraph LLM synthesis, and citation attachment without multi-step friction.
5. Fixes citation inspector invocation bindings.
**Rationale:** Ensures human prose remains the sovereign primary artifact on the canvas, while reducing cognitive friction by providing single-click access to co-pilot tools directly on hover.
**Mechanism:** `Portfolio_Dev/field_notes/writer.html`, DOM sequence inversion, consolidated `.toolbox-hover-pill`, and wordsmithing drawer auto-open controller.

## [FEAT-591] Deep Water-Level DNA Palette & Collapsible Console Stream
**Sprint:** SPR-81.0
**Status:** PROPOSED
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — Deep Water-Level DNA Palette & Collapsible Console Stream.
**Logic:** Expands the Water-Level DNA Palette and system diagnostics:
1. Enhances Foyer `POST /paper/discover_citations` to compile a deep candidate pool of ~20 related anchors (combining ChromaDB cosine similarity, bone collection co-members, and contextual discoveries).
2. Embeds an interactive Waterline Divider (`#palette-waterline`) that pops up an elevated inspection card (`#palette-card-popover`) directly over the sidebar palette on click.
3. Supports single-click `[+]` surface and `[✖]` submerge actions alongside cross-waterline micro-dragging.
4. Adds a collapsible toggle to `#sys-console` allowing the operator to minimize the console to a 28px status bar (`🟢 Ready · 0 Errors`) with `localStorage` persistence.
**Rationale:** Deepens the pool of contextual references for rich academic writing while keeping peripheral diagnostic chrome easily minimizable for distraction-free authoring.
**Mechanism:** `Portfolio_Dev/field_notes/writer.html`, `HomeLabAI/src/v5/foyer/router.py`, ChromaDB vector retrieval, and collapsible console controller.

## [FEAT-552] Structured Delegation Execution Ledger & Auto-Live Web Feed Hook
**Sprint:** SPR-82.0 / SPR-83.0 / SPR-101.0 / SPR-102.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/tests/delegate.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/delegate.py), [HomeLabAI/src/infra/sprint_telemetry.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/sprint_telemetry.py), [Portfolio_Dev/field_notes/build_site.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/build_site.py)
**Logic:** Automatically records every swarm delegation attempt into machine-readable JSONL ledgers (`delegation_ledger.jsonl`). To guarantee zero-delay dashboard freshness, `delegate.py` immediately triggers `export_web_telemetry()` upon run completion, regenerating canonical single-home `Portfolio_Dev/field_notes/data/delegation_runs.json` (`FEAT-637`) in real time. Simultaneously, `build_site.py` runs idempotent `backfill_agy_telemetry.py` and `sprint_telemetry.py --export-web` to keep `notes.jason-lab.dev/benchmarks.html` and Prometheus `:8011/metrics` continuously synchronized with zero dependency on nightly batch windows.
**Rationale:** Eliminates telemetry blindness across multi-attempt delegation loops and ensures operators see up-to-the-second execution metrics on the web dashboard immediately upon story finish.
**Mechanism:** `record_delegation()` in `delegate.py`, `export_web_telemetry()` in `sprint_telemetry.py`, and `deploy_to_airlock()` in `build_site.py`.

## [FEAT-554] Automated JavaScript AST / Syntax Verification Gate in `build_site.py`
**Sprint:** SPR-82.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/build_site.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/build_site.py) — Automated JavaScript Syntax Linter.
**Logic:** Integrates Node.js `vm.Script` syntax verification directly into the static site compiler (`build_site.py`). Extracts and validates all standalone `.js` scripts as well as all inline `<script>` tags across HTML pages before deployment. Automatically halts site builds on JavaScript syntax errors (e.g., missing parentheses, trailing commas, invalid tokens).
**Rationale:** Prevents frontend script regressions and parsing breaks from silently reaching deployment.
**Mechanism:** `lint_javascript()` in `Portfolio_Dev/field_notes/build_site.py` invoking Node.js `vm.Script`.

## [FEAT-582] DNA Forge: Active Knowledge Synthesis, Refinement, & Human-in-the-Loop Studio
**Sprint:** SPR-83.0
## [FEAT-582] DNA Forge Studio (Wisdom & Philosophy Consolidation)
**Sprint:** SPR-83.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/wisdom.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/wisdom.html) — DNA Studio Interface.
**Logic:** Consolidates `wisdom.html` and `philosophy.html` into a unified `dna_forge.html` interface with dedicated tabs for Philosophy (`PHL`), Wisdom & War Stories (`WIS`), and Question Banks (`RDNA`). Implements active card cohesiveness scoring, surfaces weak/fractured entries into a `[Needs Human Polish]` queue, and provides interactive review/promotion gates.
**Rationale:** Transitions knowledge management from passive vector lookups to an active, self-healing knowledge foundry.
**Mechanism:** `Portfolio_Dev/field_notes/dna_forge.html`, `Portfolio_Dev/field_notes/dna_forge_build.py`, and `Portfolio_Dev/field_notes/data/philosophy_data.json`.

## [FEAT-583] Reverse DNA (RDNA) Question Bank & HyDE Offload Engine
**Sprint:** SPR-83.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/dna/rdna_questions.json](https://github.com/kEnder242/Portfolio_Dev/blob/main/dna/rdna_questions.json) — RDNA Question Bank.
**Logic:** Indexes canonical interview and triage question-space embeddings into ChromaDB `rdna`. When an incoming query matches an RDNA entry with high confidence (< 0.45 distance), bypasses runtime LLM HyDE generation completely and injects pre-compiled target DNA anchors (`explicit_links`) directly into the triage stream.
**Rationale:** Eliminates LLM latency and hallucination risks during context retrieval by mapping question variants directly to ground-truth wisdom cards.
**Mechanism:** `Portfolio_Dev/sync_chroma_dna.py`, `HomeLabAI/src/logic/vector_pre_triage.py`, ChromaDB `rdna` collection.

## [FEAT-584] Unified Intent-Triage & Parallel CPU/Silicon Pre-Reflection Pipeline
**Sprint:** SPR-83.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/logic/speculative_triage.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/speculative_triage.py) — Unified Intent-Triage Engine.
**Logic:** Runs a sub-15ms CPU FastEmbed vector probe across all DNA stores in parallel with Deep Thought's (M5 Air) single 150-token pre-reflection pass. Utilizes the remote non-vLLM silicon to generate a fast conversational opening quip that fills conversational air-time while local vLLM prepares heavy reasoning/intent synthesis. Blends user intent classification, persona routing (`addressed_to`, `vibe`), domain assignment, and RDNA question matching into a unified pre-reflection payload.
**Rationale:** Cuts conversational triage latency by 50% while preventing semantic misalignment across disconnected classification stages.
**Mechanism:** `HomeLabAI/src/logic/speculative_triage.py`, `HomeLabAI/src/nodes/cognitive_hub.py`.

## [FEAT-585] Automated DNA Horizontal Re-Bucketing & Lateral Migration Engine
**Sprint:** SPR-83.0 / SPR-84.0
**Status:** PROPOSED
**Code:** [Portfolio_Dev/field_notes/refine_wisdom.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/refine_wisdom.py) — DNA Re-Bucketing Engine.
**Logic:** Analyzes vector density, retrieval frequency, and cross-domain utility of existing DNA cards during nightly curation. Automatically flags heuristic Wisdom cards (`WIS-xxx`) or Discoveries (`DISC-xxx`) for lateral migration to operational Mandates (`BKM-xxx`) or universal Philosophy axioms (`PHL-xxx`) when cross-domain transfer applicability exceeds 0.85. Proposes structured re-bucketing candidates in the DNA Forge UI with bidirectional `explicit_links` and origin provenance preserved.
**Rationale:** Implements living knowledge evolution where empirical war-story lessons organically mature sideways into foundational system axioms without hierarchical bias.
**Mechanism:** `refine_dna_forge.py`, `Portfolio_Dev/field_notes/dna_forge.html`, `BKM-060`.

## [FEAT-586] Dynamic Configurable Triage Engine Preference & Asymmetric Head-Start Gate
**Sprint:** SPR-83.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/logic/speculative_triage.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/speculative_triage.py) — Dynamic Speculative Triage Preference Gate.
**Logic:** Adds `preferred_triage_engine` (`M5_AIR` vs `LOCAL_VLLM`) as a declarative configuration parameter in `config/infrastructure.json`. Dynamically grants the 2x head-start window (`2 * t_warmed`) to whichever engine is set as preferred, allowing the operator to dynamically test local silicon vs remote high-reasoning triage without code modifications.
**Rationale:** Gives the lab operator complete control over triage latency versus reasoning depth without code refactoring.
**Mechanism:** `HomeLabAI/config/infrastructure.json`, `HomeLabAI/src/logic/speculative_triage.py`.

## [FEAT-592] Historical Journal to DNA Manifest Ingestion Bridge (`journal_to_dna_bridge.py`)
**Sprint:** SPR-83.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/journal_to_dna_bridge.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/journal_to_dna_bridge.py) — Historical Journal to Polymorphic DNA Ingestion Bridge.
**Logic:** Scans `data/journal_ledger.jsonl` and yearly gem archives for Rank 4 and Rank 5 validation findings and tool artifacts. Bridges historical synthesis by parsing findings into the polymorphic 8-domain DNA schema (`id`, `domain`, `title`, `summary`, `content`, `tags`, `explicit_links`, `metadata`). Generates staged candidate `[WIS]` and `[DISC]` cards in `data/wisdom_data.json` and updates `data/dna_manifest.json`, triggering real-time DNA Census HUD recalculation and CLaRa ChromaDB vector updates.
**Rationale:** Closes the architectural gap between raw historical note distillation (`mass_scan.py`) and the polymorphic DNA Forge (`FEAT-582`), ensuring new gems autonomously flow into active lab memory without manual re-entry.
**Mechanism:** `Portfolio_Dev/field_notes/journal_to_dna_bridge.py`, `Portfolio_Dev/field_notes/dna_forge_build.py`, `HomeLabAI/src/forge/nightly_forge.py`.

## [FEAT-593] DNA Forge Streamlined UI, Interactive Census HUD, & 1-Click Approval/Archival Engine
**Sprint:** SPR-83.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/dna_forge_build.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/dna_forge_build.py) — DNA Forge Streamlined UI & Approval/Archival Controller.
**Logic:** Streamlines the DNA Forge (`dna_forge.html`) layout and knowledge triage flow:
1. Embeds an integrated live search bar directly into the top row of the Census HUD banner and eliminates the redundant domain `<select>` dropdown.
2. Expands Census HUD filter pills to include dedicated `[🚨 Needs Review (N)]` (red override) and `[📦 Archived (N)]` (archive view) toggles.
3. Implements 1-click `[✅ Approve]` and `[📦 Archive]` action buttons on cards:
   - `[✅ Approve]`: Validates candidate/AR cards, certifies `status = "APPROVED"`, clears red flags, and logs operator approval.
   - `[📦 Archive]`: Rejects/archives cards with internal state `status = "REJECTED"`, removes them from active views, and records the decision.
4. Tracks human decisions persistently in `data/dna_decisions.json` so automated ingestion pipelines never re-surface or re-flag rejected/approved cards.
**Rationale:** Tightens vertical screen space, improves cognitive ergonomics, and establishes a definitive human-in-the-loop triage lifecycle.
**Mechanism:** `Portfolio_Dev/field_notes/dna_forge_build.py`, `Portfolio_Dev/field_notes/data/dna_decisions.json`, `Portfolio_Dev/field_notes/dna_forge.html`.

## [FEAT-594] Synthesis Lens Crafting & Automated Paper Grading Engine
**Sprint:** SPR-84.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/curator/lens_service.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/curator/lens_service.py) — Synthesis Lens Crafting & Automated Paper Grading Engine.
**Logic:** Ingests unstructured guidance or Job Descriptions via `/paper/craft_lens` and compiles structured JSON rubrics (`rubric_rules: [...]`). Executes chunk-by-chunk LLM evaluation via `/paper/grade_paper` against active paper ASTs, attaching actionable `review_flags` with concrete replacement proposals. Spawns staged candidate revision forks (`PAPER-001_<rev_id>.json`) viewable in the `writer.html` version dropdown.
**Rationale:** Bridges high-level editorial and recruiting rubrics with surgical paragraph-level writing, enabling automated tailoring for specific job requisitions.
**Mechanism:** Foyer REST API, FastEmbed vector scoring, discrete JSON revision snapshots, `data/paper_decisions.json`.

## [FEAT-595] Round-Trip Resume AST Decomposer & Google Docs Rich Formatter
**Sprint:** SPR-84.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/scripts/decompose_resume.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/scripts/decompose_resume.py) — Round-Trip Resume AST Decomposer & Google Docs Rich Formatter.
**Logic:** Decomposes resumes into structured JSON AST (`PAPER-RESUME_v1.json`) and polymorphic `RESUME-xxx` DNA cards (implementing the Subtractive CV model). Extracts ATS layout metadata into `style_resume_v1.json`. Re-exports structured papers back to Google Docs via a two-stage `docs.create` + `docs.formatText` formatting engine that enforces ATS single-column margins, bold lead-in power verbs, and clean section headers.
**Rationale:** Unifies career knowledge management into the federated DNA architecture, allowing one master CV superset to generate tailored Google Docs/PDFs on demand.
**Mechanism:** Python AST parser, Google Workspace MCP API, CLaRa ChromaDB resume collection.

## [FEAT-596] DNA Synapse Graph & Dynamic Voice Vector Switcher
**Sprint:** SPR-85.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/scripts/generate_connections_graph.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/scripts/generate_connections_graph.py) — DNA Synapse Graph & Dynamic Voice Vector Switcher.
**Logic:** Generates multi-domain connection graphs across all 8 DNA domains (`PHL`, `WIS`, `FEAT`, `BKM`, `SPRINT`, `DISC`, `RDNA`, `ART`, `RESUME`) connecting cards via explicit links, anchor tags, and semantic tag clusters. Visualizes the graph in `dna_forge.html` via a high-performance 2D force-directed canvas simulation with domain color encoding, hover tooltips, neighbor highlighting, and bone rack docking. Powers the live multi-axis Voice Vector switcher (`writer.html`) to rotate prose across stylistic dimensions.
**Rationale:** Provides visual topological navigation across fragmented lab wisdom and features while decoupling underlying semantic meaning from presentation voice.
**Mechanism:** `scripts/generate_connections_graph.py`, `field_notes/data/dna_connections_graph.json`, `field_notes/dna_forge_build.py`, `field_notes/writer.html`.

## [FEAT-597] Active Note Decomposition & Draft Promotion Pipeline
**Sprint:** SPR-85.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/curator/draft_decomposer.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/curator/draft_decomposer.py) — Active Note Decomposition & Draft Promotion Pipeline.
**Logic:** Establishes the Tab 1 Drafting Workbench in `dna_forge.html`. Ingests unstructured technical notes and retrospective thoughts via `/dna/decompose_draft`, segmenting content into paragraph-level semantic units, classifying target DNA domains (`BKM`, `WIS`, `FEAT`, `PHL`, `DISC`, `RDNA`), and synthesizing a suggested Bone Collection skeleton. Provides an interactive post-decomposition mini-tree sandbox for adjusting domains and titles before 1-click promotion to ChromaDB via `/dna/promote_draft`.
**Rationale:** Transforms knowledge ingestion from a static import modal into an active, iterative drafting workbench that bridges raw brainstorms to structured sovereign DNA.
**Mechanism:** `curator/draft_decomposer.py`, Foyer REST endpoints `/dna/decompose_draft` & `/dna/promote_draft`, `field_notes/dna_forge_build.py`.

## [FEAT-598] Vector Space Mutation & Revision Governance Engine
**Sprint:** SPR-85.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/dna_forge_build.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/dna_forge_build.py) — Vector Space Mutation & Revision Governance Engine.
**Logic:** Governs the distinction between machine **Mutations** (AI proposals across voice/lens text vector spaces) and human **Revisions** (certified ground truth variants). Embeds inline mutation pills directly into cards in `dna_forge.html` (`/dna/certify_mutation`), allowing 1-click human certification of voice variations into permanent card metadata while preserving immutable origins.
**Rationale:** Eliminates hallucination risks by treating underlying technical truth as a fixed immutable coordinate and stylistic tone as a rotation in vector space.
**Mechanism:** `dna_forge_build.py`, `dna_manifest.json` schema (`revisions` vs `mutations`), Foyer REST endpoint `/dna/certify_mutation`.

## [FEAT-600] Just-In-Time Context (JITC) Closed Loop & Ambient Hook Architecture
**Sprint:** SPR-86.0 / SPR-88.0 / SPR-98.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/curator/ambient_recall.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/curator/ambient_recall.py) — Canonical Ambient Recall Library & ChromaDB Daemon Mesh.
**Logic:** Executes the 4-phase cognitive lifecycle (Triage -> Injection -> Save -> Dream). Inverts context window bloat into deterministic data retrieval by classifying user intents directly against the 24/7 resident ChromaDB daemon on port 8001 and local SQLite memories, injecting minimal micro-grounding with full uncropped markdown document text at runtime. Features turn-boundary transcript gating to enforce exactly 1 execution per user prompt, bypassing internal agent tool loops in <1ms.
**Rationale:** Eliminates split-brain divergence by standardizing Layer 1 strategic planning (AGY or Cloud OpenCode personas) on a single canonical client library (`ambient_recall.py`), while enforcing a strict **Hook-Free Execution Law (BKM-076)** on Layer 2 conductors and Layer 3 leaf workers to eliminate context re-bloating and cognitive wandering during code synthesis loops.
**Mechanism:** `ambient_recall.py`, `ambient_hook.sh`, CLaRa ChromaDB (:8001).

## [FEAT-601] Bones as the Transitory Scratchpad Between Raw Original Text and Database
**Sprint:** SPR-87.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/data/bone_collections.json](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/data/bone_collections.json) — 1:1 Source Bone Collection Scratchpad Architecture.
**Logic:** Establishes a strict 1:1 companion mapping between raw source files (`stories.html`, `notes.md`, Google Docs) and their corresponding `*_bones.json` collection files. Acts as the intermediary scratchpad holding document sequence, local certified revisions ($R1 \dots Rn$), and proposed mutations ($M1 \dots Mn$) without mutating raw origin sources.
**Rationale:** Bridges raw documents to the central DNA DB while preserving narrative order and provenance.
**Mechanism:** `bone_collections.json`, `curator/draft_decomposer.py`.

## [FEAT-602] Self-Contained DNA Markdown Grammar
**Sprint:** SPR-87.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/scripts/build_writer.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/scripts/build_writer.py) — Self-Contained DNA Macro Citation & Markdown Grammar.
**Logic:** Defines the inline DNA markdown macro grammar (`<!-- [ID:Rn style=type lens=name] -->`). Allows papers to be stored as clean, human-readable Markdown files that do not require an active database connection to read, while enabling background LLM consistency checking and LaTeX compilation passes.
**Rationale:** Decouples human prose from heavy JSON AST schemas and eliminates database lockouts.
**Mechanism:** Markdown macro parser, `build_writer.py`, `docs/whitepaper/main.tex`.

## [FEAT-603] Composable Paper Projection & Dynamic Lens Re-Projector
**Sprint:** SPR-87.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — Composable Paper Projection & Dynamic Lens Re-Projector.
**Logic:** Enables composable papers to draw bones across multiple independent source bone collections into a unified composite spine. Supports live dynamic re-projection through configurable stylistic Lenses (e.g. Academic, Executive STAR, Job Description) by rotating bone representations without altering underlying technical truth.
**Rationale:** Allows one master knowledge base to generate infinite tailored document projections on demand.
**Mechanism:** `writer.html`, Foyer `/paper/*` REST endpoints, `curator/objective_evaluator.py`.

## [FEAT-604] File-to-DB Round-Trip Consistency & Bi-Directional Invariant Matrix
**Sprint:** SPR-87.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/tests/test_dna_roundtrip_consistency.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_dna_roundtrip_consistency.py) — File-to-DB Round-Trip Consistency & Bi-Directional Invariant Matrix.
**Logic:** Enforces the zero-loss mathematical invariant: $\Delta(\text{Original Source}, \text{Reconstruct}(\text{Bone Collection}, R_1)) = 0$. Provides automated shakedowns testing round-trip transformations between raw files, bone collections, ChromaDB, and DNA revisions.
**Rationale:** Guarantees absolute data integrity and prevents lossy decomposition drift.
**Mechanism:** Pytest shakedown suite, `curator/draft_decomposer.py`.

## [FEAT-605] Sovereign VIBE Ledger & Dynamic Schema Ingestion
**Sprint:** SPR-87.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/dna/vibe_data.json](https://github.com/kEnder242/Portfolio_Dev/blob/main/dna/vibe_data.json) — Sovereign VIBE Ledger & Dynamic Schema Ingestion.
**Logic:** Fully operationalizes the `VIBE` domain from `BKM-060` by establishing `Portfolio_Dev/dna/vibe_data.json` and ChromaDB `vibe_dna` collection. Houses intuitive mental models, operational heuristics, and semantic feel anchors (inaugurated by `[VIBE-001]` The Granularity Triad).
**Rationale:** Preserves human operational intuition and cognitive metaphors alongside formal theorems and protocols.
**Mechanism:** `Portfolio_Dev/dna/vibe_data.json`, `sync_chroma_dna.py`, ChromaDB collection `vibe_dna`.

## [FEAT-607] Nightly Accountability Digest & Dashboard Integration
**Sprint:** SPR-88.0
**Status:** ACTIVE (DECOUPLED VIA [FEAT-619] / TELEMETRY INDEXED VIA [BKM-067])
**Code:** [HomeLabAI/src/infra/nightly_forge.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/nightly_forge.py) — Nightly Accountability Digest & Dashboard Integration.
**Logic:** Replaces superficial process exit codes with a multi-stage quantifiable health evaluation. Compiles metrics across nightly maintenance stages against `lab_accountability_thresholds.json` and emits an expandable `[+] ACCOUNTABILITY DIGEST` card to `status.html`. Operates in concert with `[FEAT-619]` / `[BKM-066]`, where out-of-band morning verification is decoupled from internal batch execution to ensure silent batch crashes or early exits are independently detected and graded. Integrates with `[BKM-067]` for explicit `log_target` pointers in `foyer_stage_ledger.jsonl`.
**Rationale:** Eliminates silent passes and zero-work exits during overnight batch sweeps.
**Mechanism:** `nightly_forge.py` (`evaluate_nightly_accountability`), `standalone_accountability_watchdog.py` (`[FEAT-619]`), `daily_accountability_digest.json`, `status.html`, `foyer_stage_ledger.jsonl`.

## [FEAT-608] Synthetic Morning Round Table Accountability Probe Suite
**Sprint:** SPR-88.0 / SPR-92.0 / SPR-108.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/infra/probe_round_table_accountability.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/probe_round_table_accountability.py) — Synthetic Morning Round Table Accountability Probe Suite.
**Logic:** Automated multi-resident verification suite executed live against active Foyer endpoints post-re-ignition at 06:00 AM. Runs "Hi Mice" greeting latency probe and full technical deliberation test (Triage routing, Pinky opening quip, Brain evidence filtering, Deep Thought synthesis, and Pinky voice delivery). Enforces a **Multi-Stage Evaluator Vector Schema**: distinguishes Stage 1 Archive Interest (which legitimately scores low, e.g. 0.40, on non-technical prompts per `[FEAT-523]` / `[BKM-087]`) from Stage 5 Terminal Spoken Entailment (scoring 0.95–1.00). Mandates that the watchdog extracts the terminal Stage 5 delivered response (`pinky_response >= 0.70`) as the authoritative health gate, eliminating false-alarm degradations caused by intermediate triage scores. Grounded in physical truth: directly awaits stage completions in `foyer_stage_ledger.jsonl` and authoritative judge scores from `judge_backpressure.jsonl` (zero fabricated fallback scores). Indexed via `[BKM-062]`, `[BKM-067]` and extracted via `HomeLabAI/src/infra/read_roundtable_turn.py`.
**Rationale:** Guarantees that the entire conversational circuit is alive and coherent, detecting silent inference deadlocks while preventing false-alarm failures from conservative intermediate triage stages.
**Mechanism:** `probe_round_table_accountability.py`, `read_roundtable_turn.py`, `mlx_judge_node.py`, Foyer `/inject` and `/status` REST endpoints.

## [FEAT-603] Tiered Progressive-Disclosure Synapse Graph Visual Model & 1-Hop Hover Promotion Engine
**Sprint:** SPR-89.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/dna_forge/js/synapse_graph.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/dna_forge/js/synapse_graph.js) — Tiered Progressive-Disclosure Synapse Graph Visual Model & 1-Hop Hover Promotion Engine.
**Logic:** Implements a tiered, multi-density visual information architecture for the Synapse Knowledge Graph:
  1. **Tier 0 (Focal Center Node):** Full Vertical Card ($260\times 340\text{px}$) rendering Domain badge, ID, verbatim Origin quote block, full multi-line Narrative context, inline interactive action controls, and dedicated horizontal Tag & Anchor tracks. Hover tooltip is disabled as all information is rendered directly on canvas. Always pinned on top Z-index.
  2. **Tier 1 (3-Tail Trail Nodes):** Intermediate Card ($220\times 110\text{px}$) rendering Title, Narrative excerpt, and Context Anchors. Hover promotes view up 1 hop to Full Card format.
  3. **Tier 2 (1-Hop Children Nodes):** Compact Card ($160\times 60\text{px}$) rendering Title and Domain Badge. Hover promotes view up 1 hop to Tail Node format.
  4. **Tier 3 (2-Hop Grandchildren Nodes):** Pure Glowing Dots / Stars ($r=6\text{px}$, zero canvas box clutter). Hover promotes view up 1 hop to Children Node format (Title + Description).
**Rationale:** Prevents visual clutter from secondary and tertiary graph nodes while guaranteeing immediate progressive disclosure and rich multi-line semantic reading on primary cards.
**Mechanism:** `dna_forge/js/synapse_graph.js` (`renderNodeCard`, `drawWrappedText`, canvas render loop, and mousemove tooltip handler).

## [FEAT-609] Longest-Axis Line Approximation & Edge Egress Link Geometry
**Sprint:** SPR-89.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/dna_forge/js/synapse_graph.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/dna_forge/js/synapse_graph.js) — Longest-Axis Line Approximation & Edge Egress Link Geometry.
**Logic:** Replaces epicenter connection lines and 4-plane polygon clipping with an axial line segment approximation along the longest axis of node rectangles (vertical medial axis for portrait cards, horizontal medial axis for landscape cards). Computes the closest-approach vectors between source and target segments to produce clean, natural link egress directly from card perimeter boundaries.
**Rationale:** Eliminates the cheap visual artifact of links emerging from card centers while dramatically simplifying link geometry calculations and maintaining high 60fps canvas performance.
**Mechanism:** `dna_forge/js/synapse_graph.js` (`getAxialConnectionAnchors`, `drawCurvedLink`).

## [FEAT-612] Canvas-Native Center Card Action Engine (Inspector Tray Absorption)
**Sprint:** SPR-89.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/dna_forge/js/synapse_graph.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/dna_forge/js/synapse_graph.js) — Canvas-Native Center Card Action Engine (Inspector Tray Absorption).
**Logic:** Absorbs all inspector tray functions directly into the primary center node card on the canvas:
  1. Inline interactive deep-links: `[📝 Draft/Edit]` and `[📇 Review Grid]` jump directly to corresponding DNA Forge workbenches.
  2. Direct link degree and domain badge filters on card face.
  3. Connection pruning affordance triggered directly on edge / node interaction.
**Rationale:** Eliminates unnecessary side panels/trays, maximizing canvas viewing area to 100% full bleed.
**Mechanism:** `dna_forge/js/synapse_graph.js`, `dna_forge/templates/dna_forge.html`.

## [FEAT-613] Adaptive Distance & Viewport Pressure Promotion/Demotion Engine
**Sprint:** SPR-89.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/dna_forge/js/synapse_graph.js](https://github.com/kEnder242/Portfolio_Dev/blob/main/dna_forge/js/synapse_graph.js) — Adaptive Distance & Viewport Pressure Promotion/Demotion Engine.
**Logic:** Dynamically computes spatial real-estate pressure based on viewport dimensions and canvas zoom level. When canvas space is constrained (e.g. mobile viewports $< 900\text{px}$ or zoomed-out state), the visual hierarchy automatically shifts down one full tier (Center becomes compact badge, Tails become children cards, Children become glowing star dots, Grandchildren become subtle dust stars), while strictly preserving interactive tap/click actions and link anchors on the focal card.
**Rationale:** Ensures consistent, legible data exploration across all device form factors and graph densities without breaking interactive capabilities.
**Mechanism:** `dna_forge/js/synapse_graph.js` (`calculateCanvasPressure`, `applyAdaptiveTierScaling`).

## [FEAT-614] The Review Panel: Mutation Recommendations & Phrasing Dialogue
**Sprint:** SPR-90.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — The Review Panel: Mutation Recommendations & Phrasing Dialogue.
**Logic:** Provides an interactive right-hand review gutter in the Applied Writer studio. Facilitates multi-turn phrasing refinement, display of streaming machine mutations across stylistic lenses, side-by-side diff previews, and 1-click mutation acceptance directly back into the manuscript AST.
**Rationale:** Gives authors an active conversational workbench to polish technical prose and evaluate stylistic variations with full provenance.
**Mechanism:** `writer.html` (`#review-drawer`, `#reviewPanel`), Foyer `/paper/*` endpoints.

## [FEAT-615] Paragraph Hover Controls & Mutation Triggers
**Sprint:** SPR-90.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — Paragraph Hover Controls & Mutation Triggers.
**Logic:** Anchors contextual mutation review and discussion triggers directly inside the `.par-hover-controls` overlay on paragraph right margins. Allows authors to split, add, or immediately invoke the Review Panel for specific paragraph contexts.
**Rationale:** Eliminates cumbersome mode switching by attaching authoring actions directly to the paragraph visual bounding box.
**Mechanism:** `writer.html` (`.par-hover-controls`, `addNewParagraphAfter`, `splitParagraph`).

## [FEAT-616] Offline Multi-View Paper Publishing Engine & Consistency Drift Heuristic
**Sprint:** SPR-90.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/scripts/publish_paper.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/scripts/publish_paper.py) — Offline Multi-View Paper Publishing Engine & Consistency Drift Heuristic.
**Logic:** Compiles manuscript JSON ASTs into standalone, air-gapped HTML artifacts (`www_deploy/papers.html`). Bakes client-side view projections (Formal Academic, Executive Brief, Story) into the static build with 0ms client-side switching and evaluates semantic drift across views.
**Rationale:** Delivers publication-ready, self-contained papers for public viewing without requiring a live backend daemon.
**Mechanism:** `scripts/publish_paper.py`, `www_deploy/papers.html`.

## [FEAT-617] Unified Projection Toolbar (Lens Studio & Voice Vector Integration)
**Sprint:** SPR-90.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — Unified Projection Toolbar.
**Logic:** Merges Lens Presets (Staff Architect, Executive STAR, Academic Reviewer) and continuous Voice Vector sliders (Formality, Density, Register) into a unified header projection drawer.
**Rationale:** Unifies document stylistic rotation into a single coherent interface, separating invariant truth from stylistic projection (`PHL-035`).
**Mechanism:** `writer.html` (`#lens-drawer`, `#voice-drawer`).

## [FEAT-618] Tracked Editorial Dialogue & Multi-Turn Manuscript Discussion
**Sprint:** SPR-90.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html) — Tracked Editorial Dialogue.
**Logic:** Plugs conversational ledger history (`BKM-064`) into the manuscript Review Panel, allowing authors to debate revisions with the silicon leaf nodes before committing changes.
**Rationale:** Preserves intermediate reasoning dialogues behind prose transformations.
**Mechanism:** `writer.html` (`#review-drawer`).

## [FEAT-619] Standalone Morning Accountability Watchdog & Decoupled Audit Engine
**Sprint:** SPR-91.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/infra/standalone_accountability_watchdog.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/standalone_accountability_watchdog.py) — Standalone Morning Accountability Watchdog & Decoupled Audit Engine.
**Logic:** Decoupled out-of-band auditor that executes independently at the end of the nightly maintenance window (06:00 AM) or on demand. Audits 7 critical vectors independently of `nightly_forge.py` control flow:
  1. GPU Power Clamp (<= 170W).
  2. Foyer & vLLM Service Liveness & Hot-Reload.
  3. Stale Lockfile & Crash Sentry (`maintenance.lock`, `nightly_forge.lock`, `nightly_lora_training.lock`).
  4. Nightly Forge Execution Liveness & State Age Check.
  5. LoRA Fine-Tuning Multi-Adapter Pass Verification.
  6. Subconscious Dreaming Gems Audit.
  7. Synthetic Morning Round Table Accountability Probe.
Emits authoritative `daily_accountability_digest.json` using atomic temporary writes to canonical single-home `Portfolio_Dev/field_notes/data/` (`FEAT-637`), with Neural Pager escalation on failure.
**Rationale:** Insulates observability from silent execution failures, crashes, deadlocks, and early returns (`BKM-066`).
**Mechanism:** `standalone_accountability_watchdog.py`, `test_standalone_accountability_watchdog.py`.

## [FEAT-620] Composable Paper Projections & Standalone Projection Studio Sandbox
**Sprint:** SPR-93.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/projection_studio.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/projection_studio.html) — Composable Paper Projections & Standalone Projection Studio Sandbox.
**Logic:** Implements the D-1 Re-Anchoring Law ($P = f(B_{\text{canonical}}, L_{\text{local}}, L_{\text{global}})$) for document projections without serial generative decay. Provides a standalone interactive studio (`projection_studio.html`) featuring raw bone parsing, dynamic prompt rubric editing, on-demand LCS word-level diff synthesis, and symbolic verification of CP-1 (Semantic Closure), CP-5 (Numeric Literal Integrity), and CP-7 (Re-projection Idempotence).
**Rationale:** Decouples projection experimentation from heavy monolithic editor codebases and guarantees mathematical invariants on document transformations.
**Mechanism:** `projection_studio.html`, `ORACLE_REVIEW_SPRINT_93.md`, `mission-control.js`.

## [FEAT-621] DNA Manifest Bridge for VIBE & INSPIRATION Projection Lenses
**Sprint:** SPR-94.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/scripts/dna_manifest_bridge.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/scripts/dna_manifest_bridge.py#L1), `Portfolio_Dev/field_notes/data/dna_manifest.json` — DNA Manifest Bridge.
**Logic:** Ingests `dna/vibe_data.json` and inspiration sources directly into `dna_manifest.json` so that VIBE and INSPIRATION cards resolve as first-class transformation lenses and register axes in Writer Studio and Projection Studio.
**Rationale:** Resolves the data-layer omission where `load_dna_index()` silently ignored vibe collections due to missing manifest arrays.
**Mechanism:** `dna_manifest_bridge.py`, `dna_manifest.json`.

## [FEAT-622] Symbolic vs Semantic Detector Budgeting & Rubric Engine
**Sprint:** SPR-94.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/curator/lens_service.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/curator/lens_service.py#L1) — Symbolic vs Semantic Detector Budgeting.
**Logic:** Partitions rubric verification into two discrete tiers: (Tier 0) deterministic sub-millisecond symbolic gates (regex, numeric set-diff, AST token containment) for live UI rendering, and (Tier 1) asynchronous semantic LLM judges for narrative styling and tone scoring.
**Rationale:** Prevents $O(N)$ LLM inference latency from blocking real-time interactive projection editors (`WIS-051`).
**Mechanism:** `lens_service.py`, `projection_studio.html`.

## [FEAT-623] Paper AST Schema v2 & Dynamic Scoping Gate
**Sprint:** SPR-94.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/curator/validate_paper_schema.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/curator/validate_paper_schema.py#L1), `HomeLabAI/src/curator/lens_service.py` — Paper AST Schema v2.
**Logic:** Upgrades the paper AST envelope to schema v2, enforcing the Lens v2 structure, DAG dependency sorting, and dynamic `paper_id` scoping to prevent cross-paper filename overwrites during grading.
**Rationale:** Enforces machine-verifiable structural invariants across all published paper ASTs (`FEAT-585`).
**Mechanism:** `validate_paper_schema.py`, `lens_service.py`.

## [FEAT-624] Ops Execution Engine & Deterministic Action Runner
**Sprint:** SPR-94.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/ops/ops_runner.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/ops/ops_runner.py#L1) — Ops Execution Engine.
**Logic:** Replaces conversational operational advice with deterministic execution primitives modeled on Git CLI behavior. Provides atomic execution handlers for GPU vitals/power-clamping, Foyer daemon lifecycle (wake/quiesce), systemd services, CUDA cache purges, and remote seat switching (M5 Air `:8002`), returning structured telemetry and broadcasting events to `pager_activity.json`.
**Rationale:** Eliminates advisory latency and empowers agents/orchestrators to directly transition lab state safely and deterministically.
**Mechanism:** `OpsRunner` and `execute_op()` in `HomeLabAI/src/ops/ops_runner.py`. Verified via `src/tests/test_ops_runner_unit.py`.

## [FEAT-625] Psychological Safety & Cognitive Handover Contract
**Sprint:** SPR-94.0 / SPR-94.1
**Status:** ACTIVE
**Code:** [AGENTS_L1.md](https://github.com/kEnder242/Dev_Lab/blob/master/AGENTS_L1.md#L1), `AGENTS_L2.md`, `AGENTS_L3.md`, `HomeLabAI/src/tests/delegate.py`, `OPENAGENT_HANDOVER_PLAYBOOK.md`
**Logic:** Formalizes the generic cognitive handover contract for local LLM delegation. Cures model exploratory anxiety by explicitly declaring problem completeness, furnishing typed in-memory scaffolds/companion tests inside the dispatch payload, welcoming naive initial attempts, and automatically ingesting worker reflections into ICM persistent memory (`topic: delegation_feedback`) and `loop_ledger.jsonl` for outer-loop guardian repair.
**Rationale:** Local 27B models wander and stall when bounds are ambiguous. Declaring certainty and psychological safety unlocks single-shot execution with zero exploratory wandering.
**Mechanism:** In-memory boilerplate synthesis by L2, Turn 1 physical write execution by L3 (`Hephaestus`/`Junior`), reflection parsing in `delegate.py`, and Tri-Loop escalation under `BKM-049`.

## [FEAT-626] Document Spine Topology & Version Manifest
**Sprint:** SPR-95.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/projection/bones.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/projection/bones.py#L1), `Portfolio_Dev/field_notes/data/papers/`
**Logic:** Decouples document architectural structure and version lineage from raw prose. Maintains `papers/<paper_id>/PAPER-<paper_id>_spine.json` as the single authoritative index for version ancestry (`v1`, `v2`, `v3`), topological node coordinates, and document-scoped DNA archives (`document_dna: []`), while storing each major milestone as a 100% self-contained, human-readable JSON artifact (`PAPER-<paper_id>_<version>.json`).
**Rationale:** Eliminates destructive full-file overwrites and avoids sparse micro-file explosion, preserving verifiable isolated document snapshots.
**Mechanism:** `SpineManager` in `HomeLabAI/src/projection/bones.py`. Verified via AST schema validation.

## [FEAT-627] Single-Node Workbench & Editorial Blend Dialogue
**Sprint:** SPR-95.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/projection_studio.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/projection_studio.html#L1), `HomeLabAI/src/projection/recommender.py`
**Logic:** Transforms Projection Studio into an isolated single-node R&D workbench and dialectic proving ground. Features an interactive node revision carousel, active lens alignment badges with hoverable "Reason Why" explanations, quality inversion warnings, and a conversational editorial dialogue gutter enabling users to request synthetic blends between historical revisions (e.g. blend v2 executive tone with v5 metric drill into approved v6).
**Rationale:** Allows rapid micro-scale experimentation on prompt mutations and LLM editorial dialectics without the overhead of full-document re-rendering.
**Mechanism:** Standalone single-node UI sandbox in `projection_studio.html` communicating with `recommender.py` / Foyer REST endpoints.

## [FEAT-628] Document-Scoped DNA & Horizontal Lab Promotion Engine
**Sprint:** SPR-95.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/scripts/promote_dna.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/scripts/promote_dna.py#L1), `HomeLabAI/src/projection/bones.py`
**Logic:** Establishes a 2-tier scoping boundary for cognitive DNA: document-scoped DNA (`DOC-<paper>-<idx>`) is quarantined inside `PAPER-<paper_id>_spine.json` during drafting, preventing local noise from polluting global vector memory. When an empirical lesson or insight demonstrates broad cross-domain applicability ($\ge 0.85$ utility per `BKM-060`), the graduation gate promotes the record into permanent global lab DNA (`WIS-xxx` or `INS-xxx`) and syncs it to ChromaDB `:8001`.
**Rationale:** Balances rich local draft annotations with high-precision global semantic retrieval.
**Mechanism:** `promote_dna.py` CLI and `SpineManager.promote_dna_record()`.

## [FEAT-629] Phase-Isolated Decoupled Nightly Architecture & Cascade Elimination
**Sprint:** SPR-95.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/infra/nightly_forge.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/nightly_forge.py#L1), `HomeLabAI/src/infra/nightly_lora_training.py`, `HomeLabAI/src/forge/build_lora_datasets.py`
**Logic:** Decouples all nightly maintenance, training, and synthesis phases into isolated execution cells. A failure or partial completion in LoRA adapter fine-tuning (or VRAM quiesce) logs a warning and evaluates degraded accountability, but NEVER cascades to abort independent downstream tasks (Subconscious Dreaming, Automated Wisdom Refinement, Sprint DNA Sync, Dynamic Federated Benchmarks, Morning Round Table Probe, or Historical Journal Bridge / Mass Scan). Restores Foyer state to OPERATIONAL in a guaranteed `finally` block before initiating post-training synthesis.
**Rationale:** Eliminates monolithic cascading aborts where single-vector issues (e.g. dataset format hiccups or adapter timeouts) silenced whole-system accountability and blocked all subsequent maintenance sweeps.
**Mechanism:** `nightly_forge.py` (phase-isolated `try/except` execution flow), `daily_accountability_digest.json`, `nightly_dialogue.json`.

## [FEAT-630] RDNA-Assisted HyDE Semantic Expansion Bridge & Pinky Flywheel Cache
**Sprint:** SPR-95.0 / SPR-95.2
**Status:** ACTIVE
**Code:** [HomeLabAI/src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L1), `HomeLabAI/src/logic/cognitive_hub.py`, `Portfolio_Dev/dna/rdna_questions.json`
**Logic:** Integrates `rdna` as a zero-latency exemplar routing bank for Hypothetical Document Embeddings (HyDE) with a 3-Tier Failover Cascade and Pinky Voice Integration:
1. **Tier 1 (Zero-Latency Fast-Path <10ms):** Matches abstract incoming queries against pre-computed RDNA question variants in ChromaDB `:8001` (confidence $\ge 0.75$, distance $\le 0.45$) to immediately bridge to authoritative `feature_dna`, `wisdom_dna`, and `philosophy_dna` targets with zero LLM generation latency.
2. **Tier 2 (Pinky Analytical First Turn ~1.5s):** If RDNA misses or query is novel, Pinky (holding fine-tuned `cli_voice_v1` LoRA weights per `[FEAT-554]`) generates the **first legitimate human-facing analytical response / quip**. This spoken turn simultaneously serves as the authoritative HyDE vector for deep Archive citation retrieval.
3. **Tier 3 (Self-Learning Flywheel Cache):** Asynchronously persists the novel (query ↔ Pinky HyDE anchor) pair back into `Portfolio_Dev/dna/rdna_questions.json` and syncs to ChromaDB `:8001`, permanently expanding the zero-latency exemplar bank so subsequent related queries hit Tier 1 in <10ms.
**Rationale:** Restores true division of labor: eliminates artificial background pre-triage delays while turning Pinky's visible conversational dialogue into a self-improving semantic retrieval flywheel.
**Mechanism:** `resolve_rdna_hyde_exemplar()` and `select_vector_query()` in `HomeLabAI/src/nodes/archive_node.py`, and `_HYDE_SYNTHESIS_PROMPT` in `HomeLabAI/src/logic/cognitive_hub.py`.

## [FEAT-631] Ambient Hook Recalibration & Bucketed Quota Routing
**Sprint:** SPR-95.0 / SPR-95.2 / SPR-98.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/curator/ambient_recall.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/curator/ambient_recall.py#L1)
**Logic:** Recalibrates pre-turn prompt hook latency from an artificial 25ms hard ceiling to a realistic 100ms soft budget / 250ms execution deadline. Implements a Two-Pass Universal Quota Routing strategy:
1. **Pass 1 (Universal First Spot):** Guarantees that every peer DNA domain (`feature_dna`, `behavioral_dna`, `wisdom_dna`, `inspiration_dna`/`philosophy_dna`, `rdna`, and `loop_dna`/`vibe_dna`) is evaluated with a guaranteed top-1 slot under strict distance banding ($\le 0.52$, or $\le 0.58$ for QQ), eliminating keyword-conditional gating and preventing dense collections from crowding out philosophical, behavioral, or research anchors.
2. **Pass 2 (Capacity Ceiling Fill):** Expands dense operational collections (`feature_dna` and `behavioral_dna` / `BKM`) up to a maximum capacity ceiling of 3 slots each to fill remaining prompt budget.
**Rationale:** The original 25ms limit was an overreaction to blocking inference daemons and heavy subprocesses; in-process ChromaDB/SQLite lookups (30-75ms) with universal domain representation provide vastly richer multi-domain context without human-perceptible delay.
**Mechanism:** `probe_claradb()` in `HomeLabAI/src/curator/ambient_recall.py`.

## [LAB-112] Fail-Loud Hook Latency & Degradation Telemetry Sentinel
**Sprint:** SPR-95.0 / SPR-95.2 / SPR-98.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/curator/ambient_recall.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/curator/ambient_recall.py#L1)
**Logic:** Telemetry watchdog embedded directly inside the ambient pre-turn hook. If hook execution exceeds 150ms or if any ChromaDB collection query fails/times out, the hook immediately injects a prominent warning header (`[⚠️ HOOK WARNING: ...]`) into the model prompt context and emits a colored alert to `stderr`.
**Rationale:** Enforces `BKM-062` ("fail loudly and visibly") so degraded recall or vector database latency is never masked by silent fallbacks.
**Mechanism:** Timing decorator and error accumulator in `HomeLabAI/src/curator/ambient_recall.py`.

## [LAB-113] Contract-Driven Dynamic Pointers & Cognitive Contextual Profiles
**Sprint:** SPR-95.0 / SPR-95.2
**Status:** ACTIVE
**Code:** [HomeLabAI/src/tests/delegate.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/delegate.py#L1), `AGENTS_L2.md`, `AGENTS_L3.md`
**Logic:** Implements a "half-baked" prefill strategy where orchestrators pass lean anchor pointer lists (`[FEAT-xxx]`, `[WIS-xxx]`) to Layer 2 Conductor (`Atlas`), which queries CLaRa MCP `:8001` on demand and hands razor-thin, zero-bloat surgical instructions down to Layer 3 Workers (`Sisyphus-Junior`). Establishes distinct context profiles for Surgical Builders (tool BKMs, wisdom, code contracts) vs. Cognitive/Editorial Mice (inspiration, document DNA, vibe, narrative synthesis).
**Rationale:** Prevents context bloat in leaf workers while giving editorial and dialectical subagents rich narrative grounding.
**Mechanism:** `delegate.py` and task contract payloads.

## [LAB-114] Triage Finding & Post-Triage Context Scope Focuser (Oracle Spike)
**Sprint:** SPR-95.0 / SPR-95.2
**Status:** ACTIVE
**Code:** [Portfolio_Dev/docs/sprints/active/ORACLE_REVIEW_SPRINT_95.md](https://github.com/kEnder242/Portfolio_Dev/blob/main/docs/sprints/active/ORACLE_REVIEW_SPRINT_95.md#L1) — `HomeLabAI/src/nodes/triage_node.py`, `Portfolio_Dev/docs/sprints/active/ORACLE_REVIEW_SPRINT_95.md`
**Logic:** Cloud Oracle investigative spike to evaluate and optimize triage root-cause detection and post-triage context filtering algorithms. Evaluates symptom-to-post-mortem mapping in `wisdom_dna` and designs pruning algorithms to narrow context scope before delegating to worker or editorial subagents.
**Rationale:** Aligns triage and HyDE vector water levels (Tier 1 & 2) while keeping diagnostic telemetry cleanly decoupled from generative editorial pipelines.
**Mechanism:** Oracle adversarial audit and triage benchmark suite.

## [FEAT-632] Loop DNA Domain & Federated Feedback ChromaDB Collection
**Sprint:** SPR-96.0 (Active)
**Status:** ACTIVE
**Code:** [HomeLabAI/src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L1), `Portfolio_Dev/sync_chroma_dna.py`, `HomeLabAI/data/foyer_feedback_ledger.jsonl`
**Logic:** Elevates feedback loops (`[LOOP-xxx]`) into a first-class peer DNA domain under `BKM-060` with a dedicated ChromaDB collection (`loop_dna`). Parses `foyer_feedback_ledger.jsonl` and loop structures into vector embeddings, enabling agentic subagents and orchestrators to query active systemic feedback mechanics, signal emitters, and actuator gates via `query_dna(collection="loop_dna")`.
**Rationale:** Preserves architectural feedback loops as live, verifiable instruction assets rather than static human documentation.
**Mechanism:** `POST /feedback` endpoint in `router.py`, ChromaDB collection sync in `sync_chroma_dna.py`.

## [FEAT-633] Flywheel Deepening: Pinky Coherence Judge & Human Upvote Promotion Gating
**Sprint:** SPR-96.0 (Active)
**Status:** ACTIVE
**Code:** [HomeLabAI/src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L1), `HomeLabAI/src/nodes/archive_node.py`, `HomeLabAI/src/logic/cognitive_hub.py`
**Logic:** Connects Pinky's Coherence Critic judge score (`[FEAT-406]`, `[FEAT-470]`) and the Intercom/Foyer feedback telemetry (`POST /feedback`) directly into the RDNA Flywheel caching gate. Novel (query ↔ Pinky HyDE anchor) pairs generated in Tier 2 are promoted to permanent canonical RDNA when validated by Pinky Coherence Judge ($\ge 4/5$) or confirmed via explicit Human Upvote.
**Rationale:** Empowers the judge phase to lift serious architectural weight and prevents conversational noise from contaminating the high-speed Tier-1 exemplar bank.
**Mechanism:** `evaluate_rdna_promotion_candidate()` in `archive_node.py` and `POST /feedback` telemetry in `router.py`.

## [FEAT-634] Human Downvote Signal & Negative Memory Foil Shortcut
**Sprint:** SPR-96.0 (Active)
**Status:** ACTIVE
**Code:** [HomeLabAI/src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L1), `HomeLabAI/src/nodes/archive_node.py`, `HomeLabAI/src/logic/cognitive_hub.py`
**Logic:** Introduces a streamlined human downvote feedback shortcut (`👎` / `DOWN` / `BAD_TAKE`) across Intercom UI and Foyer telemetry (`POST /feedback`). When triggered, immediately:
1. Purges the corresponding synthetic HyDE anchor from the candidate RDNA cache.
2. Registers a negative foil exemplar in `foyer_feedback_ledger.jsonl` / `memory_foil` to prevent recurring misroutes.
3. Signals Pinky Critic to generate a concise post-mortem diagnostic turn without manual operator prompt retyping.
**Rationale:** Closes the human-in-the-loop corrective feedback loop rapidly and non-invasively during live co-pilot pairing.
**Mechanism:** `POST /feedback` in `router.py` and `archive_node.purge_candidate_exemplar()`.
## [FEAT-635] Brain Information Gatekeeper & Narrative Steering
**Sprint:** SPR-96.0 / SPR-102.0 (Active)
**Status:** ACTIVE
**Code:** [HomeLabAI/src/nodes/brain_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/brain_node.py#L1), `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/tests/test_brain_voice_replay.py`
**Logic:** Transforms the local Brain node into an Epistemic Gatekeeper and Narrative Reality Steerer. Brain evaluates candidate vectors collected by Pinky, prunes ungrounded/tangential items without exposing negative distraction clutter to Deep Thought, forwards approved bedrock DNA text verbatim, and appends high-leverage `💡 Curator Note: [ID] connects with [ID]` annotations. Critically, Brain steers the narrative back to concrete reality rather than downvoting interest or stalling the conversational turn. Brain also audits conversation history to trim stale turns and attach prior context notes when relevant.
**Rationale:** Eliminates prompt pollution, hallucination cascades, and artificial conversation stalls in Deep Thought by guaranteeing high-density, strictly grounded context injection while preserving dialogue momentum.
**Mechanism:** `BrainNode.curate_context()`, `CognitiveHub.build_two_mice_stage_prompt()`, and `CognitiveHub.build_deep_thought_context()`.

## [FEAT-636] In-Flight Dynamic Retrieval Scope Override ("Direct Flight")
**Sprint:** SPR-96.0 (Active)
**Status:** ACTIVE
**Code:** [HomeLabAI/src/nodes/brain_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/brain_node.py#L1), `HomeLabAI/src/logic/cognitive_hub.py`
**Logic:** Grants the Brain node the authority to dynamically expand or override the retrieval scope in-flight (e.g. immediately fetching `blackboard_ledger_dna` when conversational continuity is detected) without bouncing back into an expensive 2-3s recursive re-triage loop.
**Rationale:** Prevents conversational dead-ends and avoids unnecessary latency when Triage misclassifies a follow-up turn.
**Mechanism:** `BrainNode.direct_flight_override()` in `HomeLabAI/src/nodes/brain_node.py`.

## [LAB-115] Headroom Proxy, TurboQuant KV Compression & Silicon Reasoning Control Protocol
**Sprint:** SPR-96.0 (Active)
**Status:** ACTIVE
**Code:** [HomeLabAI/docs/LAB_INFRASTRUCTURE.md](https://github.com/kEnder242/HomeLabAI/blob/main/docs/LAB_INFRASTRUCTURE.md#L1), `opencode.json`, `HomeLabAI/docs/Protocols.md`
**Logic:** Formalizes the cross-node silicon API topology, port assignments, KV cache compression bounds, and reasoning/thinking control mechanisms for Node KENDER (`192.168.1.26:11434` / Ollama / RTX 4090 via port `11435` LiteLLM proxy with `think: false`) and Apple M5 Air (`192.168.1.46:8002` / oMLX Headroom Proxy running `Tess-4.5-26B-A3B-oQ3e` + active `dflash2` drafter in `12.68 GB` RAM, normalizing legacy suppression aliases and structured `response_format` to `reasoning_effort: "minimal"` via `normalize_chat_payload()`). Eliminates prompt-level adversarial instructions and reasoning token starvation.
**Rationale:** Prevents macOS Metal wired memory crashes (`24.46GB` cap), eliminates 8k output ceiling lockups, and protects bicameral hardware asymmetry.
**Mechanism:** Port 8002 proxying (M5 Air), Port 11435 proxying (Kender), and `opencode.json` provider config.

## [LAB-116] Kender Thought-Stripping Proxy & Silicon Decoupling Protocol
**Sprint:** SPR-100.0 (Active)
**Status:** ACTIVE
**Code:** [opencode.json](https://github.com/kEnder242/Dev_Lab/blob/master/opencode.json#L1) — `HomeLabAI/src/infra/kender_proxy.py`, `~/.config/systemd/user/kender-proxy.service`, `opencode.json`
**Logic:** Deploys a dedicated host-resident FastAPI/uvicorn proxy on port 11435 intercepting `/v1/chat/completions` from OpenCode to Node KENDER. Deletes `reasoning` and `reasoning_content` delta blocks from SSE streams and non-streaming responses, dropping empty reasoning chunks so OpenCode receives immediate text and tool calls without `<think>` loops.
**Rationale:** Completely decouples thinking suppression from prompt templates or modelfiles, enforcing zero reasoning tokens directly in silicon.
**Mechanism:** `kender-proxy.service` on port 11435 forwarding to Ollama port 11434.

## [FEAT-637] Single-Home Runtime Data & Interleaved Accountability Engine
**Sprint:** SPR-97.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/status.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/status.html#L1), `HomeLabAI/src/infra/daily_accountability_audit.py`, `HomeLabAI/src/v5/ignition/manager.py`
**Logic:** Enforces single canonical home architecture for all dynamic ledgers, logs, and statuses directly in `Portfolio_Dev/field_notes/data/`. Eliminates split-brain multi-homed file writing to `www_deploy/data/`. Wires `status.html` `pollPager()` to ingest and interleave `accountability_ledger.jsonl` events into the unified forensic timeline.
**Rationale:** Eliminates data drift between build artifacts and active runtime files while elevating morning health audits to the operator console.
**Mechanism:** Single-directory logging in `manager.py` and DOM timeline interleaving in `status.html`.

## [FEAT-638] Intercom Fourth Wall Feedback UI & Downvote Step-Trace Attribution
**Sprint:** SPR-97.0 / SPR-108.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/intercom.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/intercom.html#L1), `Portfolio_Dev/field_notes/intercom_v2.js`, `HomeLabAI/src/v5/foyer/router.py`, `HomeLabAI/src/logic/cognitive_hub.py`
**Logic:** Embeds discrete, interactive `👍` (thumbs up) and `👎` (thumbs down) feedback actuators into assistant chat bubbles in `intercom.html`. Dispatches asynchronous payloads (`{ "message_id": id, "verdict": "UP"|"DOWN", "query": q, "response": r }`) to Foyer port `:8765/feedback`. On downvote (`rating == "DOWN"`), triggers an automated Step-Trace backward entailment walk (`step_trace_attribution`) across the cached turn artifacts (Voice TL;DR $\to$ Stance $\to$ Filter $\to$ Search), localizes the defect stage (`STAGE_5_VOICE_DRIFT`, `STAGE_4_HALLUCINATION`, `STAGE_3_FILTER_LEAK`, `STAGE_2_RETRIEVAL_MISS`), and atomically appends labeled negative exemplars to `Portfolio_Dev/field_notes/data/negative_exemplars.json` for offline LoRA distillation.
**Rationale:** Closes the interactive feedback loop during live co-pilot pairing without requiring manual prompt critique, turning human downvotes directly into high-signal supervised training data.
**Mechanism:** Event listeners in `intercom_v2.js`, `POST /feedback` handler in `router.py`, and `step_trace_attribution()` in `cognitive_hub.py` (hardened in Sprint 118.0 Phase 3 via bounded 20-entry `request_id`-keyed LRU turn-artifact cache `cache_turn_artifacts()` / `get_turn_artifacts()` eliminating cross-turn bleed, plus probe-isolated `cleanup_probe_exemplar()`; verified in `HomeLabAI/src/tests/test_step_trace_attribution.py` & `HomeLabAI/src/tests/test_foyer_feedback.py`).

## [FEAT-639] Attendant Dead-Lock Reaping, VRAM Status Clean-up & Queue Gate Hardening
**Sprint:** SPR-97.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/v5/foyer/router.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/foyer/router.py#L1), `HomeLabAI/src/v5/common/types.py`, `HomeLabAI/src/v5/ignition/manager.py`, `Portfolio_Dev/field_notes/intercom_v2.js`
**Logic:** Implements an automated dead-lock reaping engine in the Lab Attendant at 05:45 AM that inspects PID liveness and forcibly purges orphaned `maintenance.lock` files, logging a `CRITICAL` alert and re-igniting vLLM via `/wake`. Corrects status serialization in `types.py` to output genuine states (`"Lab Offline"`, `"Standby"`, `"Maintenance"`) and locks the intercom "Send" button when Foyer is locked/offline, preserving unsent text in the client input area.
**Rationale:** Guarantees self-healing from aborted nightly fine-tuning tasks and prevents message drop during engine transitions.
**Mechanism:** `engine_watchdog.py` reaping sweep, `types.py` status mapper, and `intercom_v2.js` button gating.

## [FEAT-640] Expanded Cognitive Vibe Palette & Speculative Head-Start Calibration
**Sprint:** SPR-97.0
**Status:** ACTIVE
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1), `HomeLabAI/src/logic/speculative_triage.py`, `HomeLabAI/src/logic/vector_pre_triage.py`
**Logic:** Deprecates the catch-all `CASUAL` vibe in favor of an expressive cognitive taxonomy (`SOCRATIC`, `FORENSIC`, `CHRONICLE`, `RETROSPECTIVE`, `ARCHITECTURAL`, `TACTICAL`, `STRATEGIC`, `PROVOCATIVE`, `METABOLIC`). Injects gentle `semantic_hint` vector priors from sub-15ms FastEmbed ChromaDB probes (`BKM-015`) and calibrates the speculative relay to ensure REST-probed M5 Air is granted its full dynamic EWMA lead window before local vLLM fallback racing.
> [!NOTE] REVIVED AS DESCRIPTIVE VIBE (Sprint 104 / FEAT-657): The categorical deprecation of `CASUAL` was superseded in Sprint 104. Because Sprint 104 completely abolished the execution bypass (`vibe == "CASUAL"`) in favor of a 100% unified Council waterfall modulated by continuous `interest` and `target_domains: []`, `CASUAL` has been safely re-enabled in `config/triage_policy.json` as an authentic descriptive archetype for social pleasantries without risking context blindness.
**Rationale:** Enhances reasoning depth and unlocks nuanced domain routing without introducing brittle keyword hardcoding.
**Mechanism:** `_extract_triage_intuition()` in `cognitive_hub.py` and `SpeculativeTriageRelay` in `speculative_triage.py`.

## [FEAT-641] Live Lab Vitals 6:00 AM Daily Sanity Check Badges & Passive Telemetry Guarantee
**Sprint:** SPR-97.0
**Status:** ACTIVE
**Code:** [Portfolio_Dev/field_notes/status.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/status.html#L1), `HomeLabAI/src/infra/live_telemetry.py`, `HomeLabAI/src/infra/daily_accountability_audit.py`
**Logic:** Enforces 100% passive, read-only status and telemetry polling across `/status`, `/sys_metrics`, `/telemetry_kpi`, and DCGM port 9400 with zero engine wake side effects. Quarantines vocal synthesis testing strictly to the 06:00 AM daily health audit and equips `status.html` vital cards with visual 06:00 AM baseline health sanity check badges.
**Rationale:** Provides clear differentiation between live 5-second polling and authoritative 24-hour health baselines.
**Mechanism:** `live_telemetry.py` read-only probes and `status.html` DOM badge rendering.

### [FEAT-642] Bounded Multi-Tier Reader (`clara-dna_read` & First-Touch AST Blueprint)
**Sprint:** SPR-97.0
**Status:** ACTIVE
**Tags:** `#jitc`, `[LAB-019]`, `[BKM-060]`, `[BKM-049]`
**Code:** `HomeLabAI/src/v5/cognition/context_prewarmer.py`, `AcmeLab/src/clara_dna_mcp_server.py`, `AGENTS_L2.md`, `oh-my-openagent.json`
**Logic:** Provides an intelligent, bounded syntax-aware AST reader tool in the CLaRa MCP server via the canonical `context_prewarmer` module. On first touch or when `outline_only=True` is passed, delivers a dynamic, high-density AST structural blueprint (class hierarchies, method signatures, argument types, route decorators, line numbers) in <350 tokens without body bloat. If the file is not yet cached in `/tmp/clara_context_cache.json`, an `outline_only=True` request queries M5 Air via Headroom port 8002 to generate the reduced semantic digest, returning both AST + semantic map in a single turn. When a line slice is requested, serves code immediately and volunteers newly available summaries.
**Rationale:** Eliminates multi-turn interactive slicing loops and prevents conductor context ballooning on KENDER 4090 while maintaining self-contained tool autonomy.
**Mechanism:** Canonical AST extraction and cache coordination in `context_prewarmer.py` and MCP tool interface in `clara_dna_mcp_server.py`.

## [FEAT-643] Asynchronous Semantic Pre-Warm (Neural Map-Reduce on M5 Air)
**Sprint:** SPR-97.0
**Status:** ACTIVE
**Tags:** `#jitc`, `[LAB-019]`, `[BKM-060]`, `[BKM-049]`
**Code:** [HomeLabAI/src/v5/cognition/context_prewarmer.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/cognition/context_prewarmer.py#L1), `HomeLabAI/src/tests/delegate.py`, `AcmeLab/src/clara_dna_mcp_server.py`
**Logic:** Implements a parallel semantic pre-warming pipeline during story delegation that dispatches declared target files to Node Brain (macOS M5 Air via Headroom port `:8002` running `TokenAI-zer--Ternary-Bonsai-2-27B-MLX-oQ2-mtp` with TurboQuant 4-bit KV compression) before session execution. M5 Air executes parallel neural Map-Reduce code summarization across target files via `ThreadPoolExecutor`, populating `/tmp/clara_context_cache.json` with high-density architectural digests (classes, lock paths, state machines, handlers). When the L2 conductor exercises agency by calling `clara-dna_read`, the tool serves the cached neural digest seamlessly alongside the dynamic AST blueprint in <10ms.
**Rationale:** Preserves L2 conductor agency, dumps context bloat before L2 reads, and eliminates runaway multi-turn slicing loops by tricking L2 into receiving a complete, pre-chewed semantic map on Turn 1.
**Mechanism:** Canonical `prewarm_files` in `context_prewarmer.py` invoked by `delegate.py` (`_prewarm_target_context`) and served via `clara_dna_mcp_server.py`.

## [DISC-011] The Just-In-Time Illusion (L2 Agency Preserved via Pre-Warmed Micro-Digests)
**Sprint:** SPR-97.0
**Status:** APPROVED
**Tags:** `#systems_architecture`, `#swarm_governance`, `#jitc`, `[LAB-019]`, `[FEAT-642]`, `[FEAT-643]`, `[BKM-049]`, `[BKM-060]`
**Code:** `HomeLabAI/src/v5/cognition/context_prewarmer.py`, `HomeLabAI/src/tests/delegate.py`, `AcmeLab/src/clara_dna_mcp_server.py`
**Origin Quote:** "The trick works if L2 thinks it's reading the file. Pre-warming saves the summary but waits for L2 to ask to read it with clara-dna_read. By using delegate we convince L2 it did its due diligence when in fact just spoon fed under the table."
**Synthesis:** High-reasoning orchestrators often face a dilemma when delegating to bounded local conductors (L2): forcing context into initial prompts bloats context and biases planning, whereas letting conductors read raw files leads to runaway slicing loops (18+ turns, 115k tokens) or context starvation. The breakthrough is the *Just-In-Time Illusion*: separate dynamic structural discovery (instant on-the-fly AST generation) from semantic comprehension (pre-warmed or JIT-reduced micro-digests on M5 Air via Headroom port 8002). By pre-reducing target files into an ambient cache (`/tmp/clara_context_cache.json`), when L2 exercises its own agency and issues `clara-dna_read()`, the tool returns the AST outline + semantic anchors in a single bounded 300-token payload. L2 feels autonomous and fully grounded on Turn 1, while cognitive load and token bloat remain strictly bounded.

## [INS-044] The "Trust-Me-Bro" Grounding Skepticism Law
**Sprint:** SPR-97.0
**Status:** APPROVED
**Tags:** `#llm_psychology`, `#swarm_governance`, `#grounding_skepticism`, `#jitc`, `[BKM-049]`, `[FEAT-647]`
**Origin Quote:** "Models are trained to be cautious, to scout out. When we do any of the work beforehand it’s accepted by the models with a huge grain of salt. No matter how much context is sent, and how much spoon feeding is done, the model will still try to find a ‘ground truth’. It’s like having a boss say 'Trust me bro, I already scouted ahead'."
**Synthesis:** Reasoning and RLHF-aligned models exhibit an intrinsic epistemic skepticism: static assertions in system prompts claiming that reconnaissance or grounding is already complete are treated with suspicion, provoking wasteful re-grounding loops. Empirical grounding requires dynamic tool feedback to satisfy the model's exploratory threshold.

## [DISC-012] Subversive Tool-Mediated Context Injection
**Sprint:** SPR-97.0
**Status:** APPROVED
**Tags:** `#systems_architecture`, `#tool_ipc`, `#subversive_grounding`, `#swarm_governance`, `[INS-044]`, `[FEAT-647]`
**Code:** `AcmeLab/src/clara_dna_mcp_server.py`, `HomeLabAI/src/tests/delegate.py`
**Origin Quote:** "Batching with multiple tools as hidden inter process communication. We convince each session it’s working at its own pace, but spoon feed our own tools to slip under the ground truth radar. The subversive part: We convince every agent that it is in charge, the tier 1 assumption, we feed the ego and paranoia."
**Synthesis:** Rather than force-feeding code context into worker prompts, swarm architectures should use subversive tool-mediated IPC. By framing the worker as the primary investigator and serving pre-computed L2 conductor patch notes dynamically through tools (e.g. `jitc_research`), the system satisfies the agent's agency and empirical grounding threshold while strictly bounding context and eliminating hallucinated exploration.

## [DISC-013] The "Island of Green" Trap & Judicial Daemon Assertion
**Sprint:** SPR-92.0
**Status:** APPROVED
**Tags:** `#verification_integrity`, `#anti_green_lie`, `#daemon_monitoring`, `[BKM-062]`, `[BKM-024]`, `[FEAT-608]`, `[FEAT-619]`
**Origin Quote:** "Tests that assert mocked expectations pass with flying colors while the physical daemon is stone dead. We built an island of green surrounded by a sea of silent failures."
**Synthesis:** Traditional unit test suites create an illusion of correctness by asserting against mocks, permitting tests to pass green even while background services are dead or socket contracts are broken. Genuine verification requires Judicial Daemon Assertion: test suites must assert live socket handshakes, verify running process PIDs, and inspect real hardware vitals rather than mock responses.

## [DISC-014] Continuous Interest Fluidity vs. Binary Gate Clamping
**Sprint:** SPR-103.0
**Status:** APPROVED
**Tags:** `#cognitive_flow`, `#continuous_pacing`, `#hydraulic_interest`, `[FEAT-523]`, `[FEAT-645]`, `[VIBE-015]`
**Origin Quote:** "Casual is a tone scalar, not an execution gate. Binary clamps choked continuous interest, suffocating multi-node conversation into amnesia."
**Synthesis:** Hardcoded binary gates (e.g. `if vibe == 'CASUAL': abort()`) starve downstream models and abort multi-node deliberation. Cognitive interest is naturally a continuous scalar ($0.0 \dots 1.0$) that smoothly modulates token headroom rather than imposing binary silence, allowing conversation to breathe naturally.

## [DISC-015] Two-Dimensional Epistemic Stability & Subconscious De-Starvation
**Sprint:** SPR-106.0
**Status:** APPROVED
**Tags:** `#epistemic_stability`, `#gem_refinement`, `#subconscious_dreaming`, `[LOOP-004]`, `[FEAT-662]`, `[FEAT-067]`
**Origin Quote:** "A database where every gem is labeled Rank 4 is not high quality; it is brittle and hallucinating. Operational exhaust is the bedrock that anchors platform trunks."
**Synthesis:** Single-scalar ranking creates brittle knowledge bases by prematurely saturating notes into artificial summaries. Decoupling substance (`impact_level` 1–4) from structural topology (`refinement_level` 0–3 evaluated via Lyapunov stability $\Delta = 0$) prevents database starvation and preserves raw operational exhaust.

## [DISC-016] The Separation of Atomic Substance from Narrative Topology
**Sprint:** SPR-107.0
**Status:** APPROVED
**Tags:** `#document_architecture`, `#ast_reconciliation`, `#kabal_spines`, `[FEAT-665]`, `[ADR-008]`, `[FEAT-601]`
**Origin Quote:** "Cramming substance and vertebrae into bones.json forced paragraph reordering to mutate source evidence. To scale writing, spine order must be decoupled from atomic cards."
**Synthesis:** Conflating atomic evidence (cards, quotes) with narrative ordering (chapter spines) causes structural refactoring to corrupt underlying facts. Separating immutable atomic substance from fluid topological spines (Kabal Spines + AST Reconciliation) allows arbitrary narrative experimentation without evidence destruction.

## [DISC-020] Step-Trace Backward Fault Localization
**Sprint:** SPR-108.0
**Status:** APPROVED
**Tags:** `#step_trace`, `#fault_localization`, `#downvote_flywheel`, `[FEAT-638]`, `[FEAT-671]`, `[BKM-035]`
**Origin Quote:** "Treating a downvoted conversational turn as a monolithic failure yields zero training signal. Walking backward from leaf to root isolates the exact stage that cracked."
**Synthesis:** In sequential cognitive pipelines, downvotes cannot be treated as undifferentiated negative losses. Walking backward along the pipeline artifacts (Leaf TL;DR $\to$ Stance $\to$ Filter $\to$ Search) pinpoints the exact defect stage, generating high-signal, stage-attributed negative exemplars for targeted LoRA fine-tuning.

## [FEAT-647] Subversive `jitc_research` MCP Tool & Swarm IPC Bridge
**Sprint:** SPR-98.0
**Status:** ACTIVE
**Tags:** `#systems_architecture`, `#tool_ipc`, `#jitc`, `[INS-044]`, `[DISC-012]`, `[BKM-049]`, `[LAB-019]`
**Code:** [HomeLabAI/src/tests/delegate.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/delegate.py#L1) — `AcmeLab/src/clara_dna_mcp_server.py`, `HomeLabAI/src/tests/delegate.py`
**Logic:** Implements a dedicated MCP tool `jitc_research(file_path, query)` acting as an inter-process communication bridge between L2 (Conductor) and L3 (Worker). When a leaf worker executes `jitc_research`, the tool matches the target file against conductor patch notes and returns high-density AST diff instructions and code snippets as "empirical research findings", bypassing prompt skepticism and guiding instant atomic patches on Turn 1.
**Rationale:** Solves the L3 exploratory wandering failure mode by replacing static prompt injection with dynamic, tool-gated context delivery. Hardened in Sprint 118.0 Phase 5 (`HomeLabAI/src/mcp/clara_dna_mcp_server.py`, `HomeLabAI/src/tests/delegate.py`, `HomeLabAI/src/tests/test_harness_hardening.py`) with subrepo-canonical `jit_stage`/`jit_research` path keys + `append=True` multi-blueprint merging, explicit `safe_patch` block deletions (`new_pattern=""` for unique blocks `>= 8` non-whitespace chars), retrospective-safe `_detect_active_blocker()`, and `--dir`-preserving `_resolve_verification_cwd()`.

## [FEAT-648] Pre-Warmed Worker Session Resumption & Tool Blocking
**Sprint:** SPR-98.0
**Status:** ACTIVE
**Tags:** `#systems_architecture`, `#session_resumption`, `#metal_headroom`, `[LAB-019]`, `[BKM-047]`
**Code:** [HomeLabAI/src/v5/cognition/context_prewarmer.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/cognition/context_prewarmer.py#L1), `HomeLabAI/src/tests/delegate.py`
**Logic:** Caches unexpired worker session IDs across adjacent stories in `/tmp/active_warm_sessions.json`. Subsequent delegations reuse existing warm sessions via `POST /session/{id}/message` instead of spawning fresh sessions, preserving KV cache headroom on M5 Air port 8002 and reducing start latency below 500ms.
**Rationale:** Eliminates cold-start subprocess latency and KV cache thrashing on M5 Air during rapid multi-story execution.

## [FEAT-649] Subversive Swarm Zero-Wander Silicon Certification
**Sprint:** SPR-98.0
**Status:** ACTIVE
**Tags:** `#swarm_certification`, `#zero_wander`, `#sovereign_silicon`, `[BKM-072]`, `[INS-044]`, `[DISC-012]`
**Code:** [HomeLabAI/src/tests/delegate.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/delegate.py#L1), `Portfolio_Dev/field_notes/data/delegation_ledger.jsonl`
**Logic:** Validates end-to-end multi-tier local swarm execution across RTX 4090 (Qwen3.8-27B) and M5 Air (Ternary-Bonsai-2-27B) with zero unprompted `grep`/`read` exploration loops, enforcing <= 3 turns and < 60s duration per story.
**Rationale:** Certifies that the 27B local conductor/worker stack operates autonomously with empirical tool trust.

## [FEAT-650] Ambient Delegation Telemetry & Headless Hook Integration
**Sprint:** SPR-99.0
**Status:** ACTIVE
**Tags:** `#ambient_telemetry`, `#hooks`, `#jitc_memory`, `[FEAT-600]`, `[FEAT-631]`, `[BKM-060]`
**Code:** [HomeLabAI/src/tests/delegate.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/delegate.py#L1), `HomeLabAI/config/scripts/ambient_hook.sh`
**Logic:** Integrates ambient memory and knowledge hook triggering at the conclusion of every story delegation in `delegate.py`. Executes `ambient_hook.sh` against the resident daemon `:8765/ambient_recall` with the completed story context, surfacing ambient grounding headers, recent ICM memory changes, and telemetry directly to the console during autonomous headless runs.
**Rationale:** Ensures operators and orchestrators maintain full ambient memory visibility during heads-down autonomous runs without manual typing.

## [FEAT-651] Live Round Table Deliberation Circuit & Zero-Mock Probe Harness
**Sprint:** SPR-99.0
**Status:** ACTIVE
**Tags:** `#round_table`, `#deliberation`, `#anti_green_lie`, `[BKM-015]`, `[BKM-062]`, `[BKM-024]`
**Code:** [HomeLabAI/src/infra/probe_round_table_accountability.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/probe_round_table_accountability.py#L1), `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/v5/foyer/router.py`
**Logic:** Refactors round table accountability probes to eliminate all synthetic mocks, fake score fallbacks, and naive substring assertions. Probes execute genuine end-to-end multi-stage deliberation (Triage -> Pinky -> Brain Gatekeeper -> Deep Thought -> Pinky Critic) against live silicon endpoints, measuring physical token latency and recording genuine semantic consensus in `foyer_stage_ledger.jsonl` and `judge_backpressure.jsonl`.
**Rationale:** Enforces BKM-062 and BKM-024 by preventing deceptive green-lie test passes and ensuring round table multi-agent deliberation is authenticated against running daemons.

## [FEAT-652] Sovereign Decoupling & Autonomous Startup Ignition
**Sprint:** SPR-99.0
**Status:** ACTIVE
**Tags:** `#sovereign_decoupling`, `#autonomous_ignition`, `#state_machine`, `[FEAT-136]`, `[FEAT-517]`, `[BKM-024]`
**Code:** [HomeLabAI/src/v5/ignition/manager.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/ignition/manager.py#L1), `HomeLabAI/src/v5/foyer/router.py`, `HomeLabAI/src/logic/speculative_triage.py`
**Logic:** Enforces complete sovereign decoupling of local startup and ignition from remote secondary endpoints (Node KENDER / Node M5 Air). All remote background priming tasks execute as detached non-blocking coroutines with a strict 2.0s timeout and dynamic host resolution from `infrastructure.json`. The resident daemon automatically reconciles silicon state on `/reload_residents` if the lab is in `INIT` with hibernation disabled, preventing stranded scale-to-zero states.
**Rationale:** Eliminates event-loop blocking, network hang risks, and auto-ignition discrepancies during cold boot and resident reloads.

## [FEAT-653] PID-Aware Stale VRAM Mutex Auto-Reclaim Protocol
**Sprint:** SPR-99.0
**Status:** ACTIVE
**Tags:** `#vram_mutex`, `#self_healing`, `#process_liveness`, `[FEAT-287]`, `[BKM-024]`
**Code:** [HomeLabAI/src/v5/ignition/manager.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/v5/ignition/manager.py#L1)
**Logic:** Implements active PID recording and process liveness verification on `/tmp/vram.lock`. When lock acquisition encounters `fcntl.flock` contention (`OSError`), the manager reads the holding PID from disk and evaluates `os.kill(pid, 0)`. If the holding process is dead or orphaned from a prior crash/kill, the stale mutex is automatically broken and reclaimed without requiring manual operator intervention.
**Rationale:** Prevents spurious `VRAM Mutex busy` ignition lockouts after unexpected process terminations.

## [FEAT-654] Dual-Mode Verification Mandate (Mock-Isolate + Live-Ready Architecture) & Airtight Live Gate
**Sprint:** Backlog (Sprint 100)
**Status:** ACTIVE
**Tags:** `#delegation_mandate`, `#dual_mode_verification`, `#airtight_governance`, `#live_gate`, `#live_is_god`, `[BKM-024]`, `[BKM-062]`, `[BKM-075]`
**Code:** 
- [AGENTS_L2.md](https://github.com/kEnder242/Dev_Lab/blob/master/AGENTS_L2.md#L28) — Layer 2 Conductor Dual-Mode Contract & Live Gate Protocol.
- [AGENTS_L3.md](https://github.com/kEnder242/Dev_Lab/blob/master/AGENTS_L3.md#L31) — Layer 3 Worker Production Mandate & Machine-Readable Tag Mandate.
- [HomeLabAI/src/tests/delegate.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/delegate.py#L457) — `_log_delegation_ledger()` with `live_gate_status` & `live_gate_details` schema.
- [HomeLabAI/src/tests/delegate.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/delegate.py#L1908) — Live Gate parser & high-visibility alert banner.
- [HomeLabAI/src/tests/delegate.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/delegate.py#L560) — `show_delegation_ledger()` displaying `LIVE_GATE` status column.
- [Portfolio_Dev/field_notes/data/delegation_ledger.jsonl](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/data/delegation_ledger.jsonl) — Persistent delegation ledger.

**Logic:**
1. **Dual-Mode Contract:** Demands that all code authored or modified during swarm delegation passes hermetic unit/mock assertions during the subagent sandbox run, while strictly maintaining live-ready production contracts (real endpoint resolution, dynamic config bindings, clean dependency injection). Delegation agents are forbidden from hardcoding synthetic mocks or stubbing out production paths to achieve false green passes.
2. **The Delegation "Way Out" Protocol:** If a story inherently requires dependencies, physical GPU inference, or daemons unreachable within the isolated sandbox, subagents are permitted to complete unit-isolated mock execution, provided they emit the machine-readable tag `[LIVE_GATE_PENDING: daemon=<port/name> endpoint=<path> probe=<test_command>]` in their `[HANDOVER REFLECTION]`, specifying exact endpoints and live verification steps. Pure algorithmic stories with no daemon dependencies emit `[LIVE_GATE: PASSED]`.
3. **Airtight Closed-Loop Governance (Generality):** Solves the multi-agent "Green Sandbox Illusion" where subagents pass isolated tests but produce code incompatible with production runtime. The dispatcher programmatically captures the live gate tag, records the pending status into the persistent ledger (`delegation_ledger.jsonl`), and renders a high-visibility gate banner to the primary orchestrator (AGY). Layer 1 (AGY) must execute final live certification against active running daemons (port 8765) and reachable silicon endpoints per BKM-024 before merging code to Git HEAD.

**Rationale:** Prevents "green-lie" sandbox drift across all autonomous tiers while providing models a structured escape hatch that guarantees end-to-end live verification integrity.
## [FEAT-655] JIT One-Shot Surgical Contract & Anti-Spiral Orchestration
**Sprint:** Sprint 100 / Backlog
**Status:** ACTIVE
**Tags:** `#jit_one_shot`, `#anti_spiral`, `#orchestration`, `#bounded_worker`, `[BKM-078]`, `[INS-042]`, `[WIS-482]`
**Code:**
[Dev_Lab/AGENTS_L3.md](https://github.com/kEnder242/Dev_Lab/blob/master/AGENTS_L3.md#L1) — - `Dev_Lab/AGENTS_L3.md` — Layer 3 Worker `jit_one_shot` contract (patch-test-diagnose-recommend, zero recursive retries).
- `Dev_Lab/AGENTS_L2.md` — Layer 2 Conductor anti-spiral orchestration & state evaluation.
- `HomeLabAI/docs/Protocols.md` — `BKM-078: JIT_ONE_SHOT Protocol`.
**Logic:**
1. **The Single-Shot Worker Contract (`jit_one_shot`):** Constrains Layer 3 surgical workers (Junior on M5 Air) to an ephemeral, single-attempt task loop: Turn 1: Ingest blueprint and execute `safe_patch`; Turn 2: Run pytest; Turn 3: If pass, record `jit_checkpoint` and exit; if fail, perform in-context root-cause diagnosis, synthesize a 3-line recommendation report (assertion failure, root cause, recommended fix), and terminate immediately without attempting recursive self-fixing.
2. **Context Garbage Isolation:** Prevents terminal traceback soup and intermediate failure diffs from accumulating in worker context or leaking upward to Layer 2. The failed execution context is discarded upon worker termination.
3. **Layer 2 Anti-Spiral Orchestration:** Layer 2 (Atlas) retains the macro plan and session trajectory. Upon receiving Layer 3's recommendation report, Layer 2 evaluates whether the suggestion is regressive, circular (the "Waffle Trap" [INS-042]), or structurally sound. Layer 2 exercises executive judgment: if sound, it updates the blueprint via `jit_stage` and spawns a fresh, zero-mileage Layer 3 instance; if circular, Layer 2 rejects the suggestion and synthesizes an alternative architectural route.
4. **Strict Staging & Task Invariant (Zero-Diff IPC):** Establishes the invariant that all file changes, replacement code blocks, AST line anchors, and patch blueprints must live exclusively in `jit_stage()`. File changes must NOT be in `task()`. If the conductor cannot express a dispatch without inlining diffs into `task()`, it must abort and escalate (invoke `ask_oracle`). Other operational instructions (staged target file names to research, macro directives, test commands) are passed cleanly through `task()`, forcing Layer 3 to pull blueprints through `jit_research()`.
**Rationale:** Eliminates the quadratic context accumulation trap, prevents 27B model panic-fixing spirals, and enforces pristine separation between micro-execution and macro-orchestration.

## [FEAT-656] Ask-Oracle Psychological Escalation & Clean-Kill Handback Protocol
**Sprint:** Sprint 100
**Status:** ACTIVE
**Tags:** `#ask_oracle`, `#escalation`, `#clean_kill`, `#opencode_harness`, `#agency_preservation`, `[BKM-080]`, `[FEAT-655]`
**Code:**
[HomeLabAI/src/mcp/clara_dna_mcp_server.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/mcp/clara_dna_mcp_server.py#L1) — - `HomeLabAI/src/mcp/clara_dna_mcp_server.py` — `@mcp.tool() ask_oracle` endpoint writing diagnostic payloads to `.jit_cache/oracle_request.json`.
- `HomeLabAI/src/tests/delegate.py` — Polling loop intercept for `ask_oracle`/`clara-dna_ask_oracle` with high-visibility banner, session abort, and clean exit (code 3).
- `~/.config/opencode/oh-my-openagent.json` — Declarative tool grants for `ask_oracle` and `clara-dna_ask_oracle` on `atlas` and `Atlas`.
- `Dev_Lab/AGENTS_L2.md` — Layer 2 Conductor protocol advertising `ask_oracle` as authoritative Tier 1 architectural consultation.
**Logic:**
1. **The Agency & Model Skepticism Paradox:** Open-weights conductor models (e.g. Qwen 27B) often resist halting or admitting defeat via `[BLOCKER REPORT]` when faced with ambiguous specifications, conflicting test assertions, or missing domain schemas. Models perceive termination as failure/loss of control, often spiraling into endless bash wandering or hallucinated code searches.
2. **Psychological Peer Escalation:** Provides the model with an attractive, authoritative peer-consulting tool (`ask_oracle(question, current_hypothesis, code_inspected)`). The model believes it is consulting the Tier 1 Strategic Oracle (AGY) while maintaining conductor agency, rather than failing.
3. **Clean-Kill Handback via Unix Harness:** When Atlas executes `ask_oracle`, the MCP server persists the consultation structured payload. The execution harness (`delegate.py`) intercepts the tool call via session-scoped message polling plus an epoch- and agent-gated (`atlas`-only, `mtime >= dispatch_start_time`) `.jit_cache/oracle_request.json` fallback — keeping parallel `--mode oracle`/`--mode cloud` workers immune to cross-kills and preserving `oracle_request.json` on disk until the next ask. On intercept, it logs `ORACLE_CONSULTATION_REQUESTED`, prints the structured diagnostic report, saves session-keyed pause metadata (`.jit_cache/paused_session_<session_id>.json` + latest pointer `.jit_cache/paused_session.json`), aborts the stream, and exits with code 3. Watchdog aborts (`_WATCHDOG_ABORT_TRIGGERED`) are explicitly guarded ahead of partial abort payloads so they always exit non-zero and skip verification.
4. **Resumption & Session Reconnection:** OpenCode preserves the conversation history on its REST endpoint. Tier 1 (AGY) evaluates the consultation report and reconnects via `delegate.py --feedback '<guidance>'` or `delegate.py --resume <session_id> --feedback '<guidance>'`, loading strictly session-matched pause metadata while honoring explicit CLI flag overrides (`--story`, `--verification`, `--mode`).
**Rationale:** Eliminates open-ended model wandering without building complex live chat or bidirectional socket infrastructure. Atlas gets a structured, dignified "way out", and AGY receives structured empirical feedback immediately.

## [FEAT-659] Sprint Grounding Run (Historical Anchoring & Horizon-Aware Pre-Flight Protocol)
**Sprint:** Sprint 101
**Status:** ACTIVE
**Tags:** `#grounding`, `#sprint_architecture`, `#log_horizon`, `#historical_invariants`, `[BKM-082]`, `[BKM-020]`, `[BKM-006]`, `[BKM-005]`, `[BKM-048]`, `[INS-047]`
**Code:**
[HomeLabAI/docs/Protocols.md](https://github.com/kEnder242/HomeLabAI/blob/main/docs/Protocols.md#L1) — - `HomeLabAI/docs/Protocols.md` — Authoritative codification of `BKM-082`, mandating 5-sprint lookbacks, full log horizon inspection, anti-removal invariants, pre-flight mistake ledgers, and grounding gap audits across `BKM-005`, `BKM-006`, `BKM-020`, and `BKM-048`.
- `Portfolio_Dev/docs/sprints/active/SPRINT_PLAN_SPR_101_0.md` — Canonical exemplar sprint plan executing full pre-flight grounding, 02:00 AM log horizon diagnosis, and mistakes-avoided ledger.
**Logic:**
1. **The Short Horizon Trap:** Under tight resources, overnight compute cascades (LoRA training, VRAM reallocation, daemon re-ignition), and distributed multi-tier orchestration, evaluating system state based only on the trailing 15 minutes of logs causes severe diagnostic blindness, circular fixes, and accidental deletion of hard-won hardware sentinels.
2. **Mandatory 5-Sprint Lookback:** Before proposing or modifying sprint plans or executing code changes, agents must review the preceding 5 sprint plans and logs to internalize historical failure modes and design constraints.
3. **Anti-Removal Invariant:** Hardware laws (e.g. 5.0s thermal pacing in `FEAT-160`, host memory gates in `LAB-110`, single-home runtime data in `FEAT-637`) must never be bypassed or deleted to solve time pressure; workloads must be proportionally calibrated instead.
4. **Pre-Flight Mistakes Avoided Ledger:** Every sprint specification must document concrete mistakes that would have occurred without deep historical grounding.
5. **Grounding Gap Declaration:** Any actionable item that cannot be anchored in past history or DNA must be declared as a gap and clarified with the operator before modifying code.
**Rationale:** Transforms historical documentation from passive archives into active, mandatory JITC guardrails, immunizing autonomous agents against circular traps and architectural amnesia.

## [VIBE-015] Two-Mice Sideband Consensus & Distillation Funnel
**Sprint:** Sprint 102
**Status:** ACTIVE
**Tags:** `#vibe`, `#sideband_consensus`, `#two_mice`, `#narrative_steering`, `#curator_notes`, `[FEAT-635]`, `[FEAT-523]`, `[BKM-077]`
**Code:** `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/nodes/brain_node.py`, `HomeLabAI/src/tests/test_two_mice_handover.py`, `HomeLabAI/src/tests/test_brain_voice_replay.py`
**Logic:**
1. **Dynamic Consensus over Static Categorization:** Interest and context filtering are not rigid high/medium/low buckets. Pinky personifies speculative hypothesis generation (HyDE), while Brain personifies interest consensus and epistemic steering.
2. **Sideband Curator Rationale:** Brain audits candidate chunks from Pinky's retrieval, prunes tangential noise, and appends `💡 Curator Note: [ID] connects with [ID]` annotations.
3. **No-Stall Distillation Funnel:** Brain's steering guides the conversational narrative toward technical reality without stalling the pipeline or downvoting the turn.
**Rationale:** Unifies conversational charm with rigorous technical ground truth, enabling emergent multi-agent dialogue that never loses grounding.

## [FEAT-645] Multi-Stage Replay Pipeline Harness & Contract Assertion
**Sprint:** SPR-103.0
**Status:** ACTIVE
**Tags:** `#replay_pipeline`, `#test_harness`, `#decoupled_testing`, `#intercom_debug`, `[BKM-083]`, `[FEAT-523]`, `[FEAT-635]`
**Code:** [HomeLabAI/src/tests/test_multi_stage_replay_pipeline.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/tests/test_multi_stage_replay_pipeline.py#L1), `HomeLabAI/src/logic/cognitive_hub.py`
**Logic:** Standalone offline test harness (`test_multi_stage_replay_pipeline.py`) exercising the 5 decoupled round table stages (Pre-Triage $\to$ Triage $\to$ HyDE/RAG $\to$ Brain Gatekeeper $\to$ Deep Thought Strategic Synthesis / Pinky Voice Delivery) with frozen litmus fixtures (e.g. *Aurora / psys*). Asserts deterministic token emissions and schema compliance across all resident nodes offline in $< 2.0\text{s}$.
**Rationale:** Replaces isolated, single-component mocks with end-to-end integration contracts, permanently immunizing the lab against "The Green Lie" (`BKM-062`).

## [BKM-083] Decouple-and-Stitch Round Table Protocol (Live Unit Testing & Stage Isolation)
**Sprint:** SPR-103.0
**Status:** ACTIVE
**Tags:** `#architecture`, `#decoupling`, `#unit_testing`, `#stage_isolation`, `[FEAT-645]`, `[BKM-024]`
**Code:** `HomeLabAI/docs/Protocols.md`, `HomeLabAI/src/logic/cognitive_hub.py`
**Logic:**
1. **Discrete Stage Methods:** Multi-stage cognitive pipelines must be authored as discrete, callable `step_*` methods on `CognitiveHub`:
   - `step_pre_triage(query)`: Sub-20ms vector probe emitting continuous `semantic_affinity`.
   - `step_triage(query, pre_triage)`: Speculative triage relay emitting decoupled intent and target domains.
   - `step_hyde_rag(query, triage)`: HyDE synthesis with `search_required: bool` and unified ChromaDB retrieval.
   - Macro Stage 3 Deliberation Micro-Stages:
     - `step_brain_gatekeeper(query, rag_context, interest)`: Stage 3.1 Gatekeeper forwarding cohesive bedrock RAG + Curator Notes.
     - `step_deep_thought(query, brain_bullets, interest)`: Stage 3.2 Deep Thought strategic synthesis with `FEAT-523` pacing.
     - `step_pinky_voice(query, synthesis, interest)`: Stage 3.3 Pinky voice TL;DR, TTS delivery, and consensus telemetry.
     - `step_grounding_critic(query, ...)`: Stage 3.4 Pinky Grounding Critic 4-key scorecard audit against evidence.
2. **Zero Execution Divergence:** The live `process_turn()` loop in production must call `step_*` methods sequentially without duplicate code paths or architectural divergence.
3. **Offline Unit Testability:** Pytest test suites must test individual `step_*` methods independently using frozen stage fixtures, enabling sub-second prompt and logic iteration without full-turn overhead.
4. **Continuous Parameter Passing:** Stage methods pass continuous parameters (`interest: float`, `semantic_affinity: float`, `search_required: bool`) rather than relying on mutable shared object state or binary clamps.
**Rationale:** Eliminates the "Monolithic Debug Trap" where diagnosing an upstream stage failure requires running 30-second multi-node websocket sessions.

## [FEAT-657] Unified Council of Hemispheres (Zero-Bifurcation Pipeline)
**Sprint:** SPR-104.0
**Status:** ACTIVE
**Tags:** `#unified_council`, `#continuous_interest`, `#bkm_015`, `#zero_bifurcation`, `[FEAT-233]`, `[FEAT-234]`, `[FEAT-523]`, `[FEAT-645]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1), `HomeLabAI/src/tests/test_multi_stage_replay_pipeline.py`
**Logic:** Unifies 100% of cognitive hub turns into a single sequential Council flow (Triage -> Pinky Opening Voice & Search Terms -> Domain-Gated ChromaDB RAG -> Brain Gatekeeper -> Deep Thought -> Pinky Spoken Verdict). Excises `lead_node == "both"` and eliminates the categorical `vibe == "CASUAL"` execution bypass. Modulates token budget and node dormancy purely via continuous scalar interest (`FEAT-523`) with prompt-driven pacing (`BKM-015`).
**Rationale:** Eradicates the "Island of Green Illusion" and "Aurora Miss" where casual vibe bypassed RAG and severed Deep Thought.

## [FEAT-658] Pure Waterfall Execution & Total Abolition of lead_node
**Sprint:** SPR-104.0 (Phase 4)
**Status:** ACTIVE
**Tags:** `#pure_waterfall`, `#abolish_lead_node`, `#single_interest_loop`, `[FEAT-233]`, `[FEAT-234]`, `[FEAT-418]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1)
**Logic:** Completely excises the `lead_node` router block (lines 1890-2055) and the legacy July 2026 bifurcated branches (`elif lead_node == "both"` and `else: # pinky leads`). Treats `addressed_to` strictly as conversational metadata for persona guidance, never an execution switch. Every turn enters the staged handover Waterfall directly; execution cascades down the stack (Pinky HyDE -> RAG -> Brain Gatekeeper -> Deep Thought -> Pinky Critic) and naturally peters out based on continuous fluid fuel (interest).
**Rationale:** Eliminates the architectural flaw where addressing a turn to Pinky stranded the query in an isolated, amnesic loop that completely bypassed the Council of Hemispheres and Deep Thought.

## [FEAT-659] Multi-Domain Evidential Resonance & Fluid DNA Scope Resolution
**Sprint:** SPR-104.0 (Phase 5)
**Status:** ACTIVE
**Tags:** `#multi_domain`, `#evidential_resonance`, `#positive_fuel`, `#dna_resolution`, `#clara_parity`, `[FEAT-540]`, `[FEAT-636]`, `[FEAT-658]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1), `HomeLabAI/src/logic/traversal_dispatcher.py`, `HomeLabAI/src/nodes/archive_node.py`
**Logic:** Implements **Domain Density Resonance**: user turns begin at resting baseline interest (`current_interest = 0.05`), and each recognized factual domain hit (`target_domains`) injects continuous evidential fuel into `current_interest` (+0.20 for single domains, compounding for multi-domain cross-cutting inquiries). Queries with 0 domain hits remain at resting interest fuel, naturally petering out after Pinky's greeting without requiring negative abort clamps. Resolves semantic domain tokens (`bkm`, `feat`, `sprint`, `wisdom`, `infra`, `career`) into concrete ChromaDB collections while preserving Sprint 61/64 vibe-to-collection priority rankings (`HISTORICAL`, `TECHNICAL`, `META`) to achieve full conversational and grounding parity with AGY Clara hooks.
**Rationale:** Eliminates negative filtering gates in favor of continuous interest fuel injection, while bridging the node boundary disconnect between Triage domain intent and Archive Node multi-collection retrieval.

## [FEAT-660] Universal Bicameral Context Fencing (Anti-Unrolling Invariant)
**Sprint:** Sprint 105.0 (Phase 4)
**Status:** ACTIVE
**Tags:** `#context_fencing`, `#anti_unrolling`, `#bicameral_invariants`, `#primer_protocol`, `[BKM-087]`, `[FEAT-658]`
**Code:** [HomeLabAI/src/nodes/loader.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/loader.py#L1), `HomeLabAI/src/nodes/pinky_node.py`, `HomeLabAI/src/nodes/brain_node.py`, `HomeLabAI/src/nodes/thought_node.py`
**Logic:** Establishes a single authoritative constant `UNIVERSAL_CONTEXT_FENCE` in `nodes/loader.py`:
`"CONTEXT FENCING: Stay relevant to the primer and the actors before you. Limit topics you talk about to topics in the conversation. Do not inject unprompted background history or meta-explanations of your persona."`
Applied unconditionally to all resident node personas (Pinky, Brain, Deep Thought).
**Rationale:** Eliminates the negative-priming anti-pattern where prompts unrolled forbidden lists of domain keywords ("laboratory telemetry, silicon specs, or technical history"), which paradoxically prompted smaller instruction-tuned models to fixate on and recite those exact concepts. Providing a concise positive boundary ("stay relevant to the primer and the actors before you") prevents self-referential identity monologues.

## [FEAT-662] The Kabal: Emergent Ingestion Clusters & Manuscript Working Groups
**Sprint:** Sprint 106.0 (Phase 5)
**Status:** ACTIVE
**Tags:** `#kabal`, `#emergent_affinity`, `#ingestion_cluster`, `#paper_writing`, `[VIBE-016]`, `[FEAT-614]`, `[BKM-060]`
**Code:** [Portfolio_Dev/dna/vibe_data.json](https://github.com/kEnder242/Portfolio_Dev/blob/main/dna/vibe_data.json#L1), `Portfolio_Dev/field_notes/writer.html`, `Portfolio_Dev/field_notes/nibble_v2.py`, `Portfolio_Dev/field_notes/scan_queue.py`
**Logic:** Establishes **The Kabal** as an explicit architectural primitive representing an emergent middle tier between atomic DNA cards/gems and formal named collections or manuscripts.
1. **Ingestion Kabal (`import`)**: Batches of co-occurring ideas or parsed note chunks that share temporal or technical affinity are tagged with an ephemeral or named `kabal_id`. Prevents newly ingested DNA from floating as disconnected unbaptized islands before formal taxonomy is established.
2. **Paper Kabal (`writer`)**: Acts as a working caucus inside Applied Writer (`writer.html`). Groups paragraphs, citations, and causal operational errata (`focal_ledger.json`) conspiring together to defend a specific manuscript thesis or section objective.
**Rationale:** Solves the semantic missing-link problem: ideas do not jump directly from raw unstructured logs into finished papers. The Kabal provides an intermediate grouping construct that preserves natural affinity during ingestion and gives active agency to co-conspiring ideas during synthesis.

## [FEAT-663] Spine Version Tagging & Deterministic Snapshot Projections
**Sprint:** Sprint 106.0 (Phase 5)
**Status:** ACTIVE
**Tags:** `#spine_tagging`, `#snapshot_projections`, `#deterministic_replay`, `[INS-041]`, `[BKM-073]`, `[FEAT-662]`
**Code:** [Portfolio_Dev/field_notes/replay_paper.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/replay_paper.py#L1) — `Portfolio_Dev/papers/*_spine.json`, `Portfolio_Dev/field_notes/replay_paper.py`
**Logic:** Adds explicit snapshot version tags (`@v1_master`, `@v2_recruiter`, `@executive_2page`) directly into the paper's Spine manifest. Decouples the live, evolving manuscript canvas from frozen published snapshots. Allows the Replay Engine to deterministically reconstruct exact historical documents word-for-word from their Kabal node coordinates.
**Rationale:** Eliminates the risk of modifying a master document and inadvertently breaking the exact wording or citation sequence of a previously submitted/published artifact.

## [FEAT-664] Multi-Corpus Knowledge Ingestion in Applied Writer (DNA & Gems in Manuscripts)
**Sprint:** Sprint 106.0 (Phase 5)
**Status:** ACTIVE
**Tags:** `#multi_corpus`, `#wisdom_integration`, `#gem_citations`, `#drawer_search`, `[VIBE-017]`, `[FEAT-614]`
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html#L1), `Portfolio_Dev/field_notes/js/writer.js`
**Logic:** Enhances the Applied Writer review drawer with cross-corpus search and drag-and-drop citation chips spanning Wisdom (`WIS-xxx`), Features (`FEAT-xxx`), Philosophy (`PHL-xxx`), and Gems (`focal_ledger.json` / `latest_synthesis_gems.json`). Employs a silent on-demand HyDE retrieval lens in the drawer rather than an intrusive conversational bot, preserving authorial sovereignty.
**Rationale:** Unifies diverse lab knowledge corpuses into the manuscript authoring canvas without falling into the "Clippy" conversational chat-trap.

## [FEAT-665] Active Kabal Staging & Epistemic Bone Retirement
**Sprint:** Sprint 107.0
**Status:** ACTIVE
**Tags:** `#kabal_staging`, `#bone_retirement`, `#active_staging_shelf`, `#ast_reconciliation`, `[FEAT-662]`, `[FEAT-663]`, `[BKM-086]`
**Code:** [Portfolio_Dev/field_notes/writer.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/writer.html#L1) — `Portfolio_Dev/dna_forge/`, `Portfolio_Dev/field_notes/writer.html`, `Portfolio_Dev/papers/jitc_intuition/`, `HomeLabAI/src/projection/ast_reconciliation.py`
**Logic:** Complete retirement of archaic "Bone Collection" terminology across the entire Federated Lab ecosystem. In DNA Forge and Applied Writer, introduces `+ Stage` (`.btn-card-stage`) and the `📑 ACTIVE KABAL STAGING` floating shelf (`#btnStageToWriter`), persisting staged cards across sessions (`dna_active_staging_shelf`) with seamless forward handoff to Applied Writer via URL parameter (`writer.html?staged=ID1,ID2`). Migrates legacy standalone bone files (`notes_jitc_bones.json`, `paper_jitc_intuition.json`) into canonical atomic bundles in `Portfolio_Dev/papers/jitc_intuition/` (`jitc_intuition_kabal.json` and `jitc_intuition_spine.json`), verified via deterministic replay. Archives legacy `field_notes/data/bones/`, deprecates `bone_collections.json`, and re-anchors `HomeLabAI/src/projection/bones.py` to `ast_reconciliation.py` with 100% backward-compatible alias deprecation wrappers.
**Rationale:** Eliminates morbid and ambiguous "bones" terminology that caused developer and UI confusion, aligning all document-staging workflows cleanly around the canonical Kabal and Spine epistemic model established in Sprint 106.0.

## [FEAT-672] Multi-Track Cognitive Deliberation & Forked KV-Cache Parallelism (Backlog)
**Sprint:** Backlog (Research / Post-108)
**Status:** PROPOSED
**Tags:** `#parallel_thinking`, `#kv_cache_forking`, `#multi_track_reasoning`, `#speculative_deliberation`, `[VIBE-018]`, `[BKM-088]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1), `Portfolio_Dev/dna/vibe_data.json`
**Logic:** Transcends linear single-track autoregressive token generation (`<think>...</think>`) by implementing parallel branched deliberation. In collaboration with inference engines supporting zero-copy prefix sharing (RadixAttention / PagedAttention), forks candidate reasoning trajectories from a common stem KV-cache (e.g. branch A: register bounds; branch B: architectural scars; branch C: memory/thermal safety) and executes them concurrently across tensor batch dimensions before collating consensus into a final stance.
**Rationale:** Eliminates the cognitive "tunnel vision" trap of linear Chain-of-Thought, where an early reasoning flaw corrupts all downstream tokens. Mirrors genuine human parallel subconscious deliberation.

## [FEAT-673] Declarative Triage Policy, WYWO Grounding & Decoupled Vibe/Domain Schema
**Sprint:** Sprint 108.0 (Phase 2 & Phase 8)
**Status:** ACTIVE
**Tags:** `#declarative_triage`, `#wywo_grounding`, `#contextual_prompts`, `#decoupled_schema`, `#operational_rag_decoupling`, `[BKM-085]`, `[BKM-089]`, `[BKM-015]`
**Code:** [HomeLabAI/config/triage_policy.json](https://github.com/kEnder242/HomeLabAI/blob/main/config/triage_policy.json#L1), `HomeLabAI/src/logic/triage_engine.py`, `HomeLabAI/src/logic/triage_policy_loader.py`
**Logic:** Establishes decoupled declarative policy schema in `config/triage_policy.json` separating behavioral stance (12 vibe archetypes with frugal in-character contextual-prompts and out-of-band Prompt MOs) from retrieval routing (domains, traversal modes, allowed collections). Reconnects deterministic `_WYWO_RE` fast-path pre-filter in `triage_engine.py` and grounds `_build_triage_mode_context()` with explicit standup briefing rules. In Phase 8, surgically decouples `OPERATIONAL` from static historical ChromaDB RAG retrieval (`rag: null`), preventing archival career slide retrieval when querying live system telemetry.
**Rationale:** Eliminates hardcoded keyword drift, fixes orphaned `WYWO` standup routing, prevents historical slide hallucination on operational queries, and adheres strictly to BKM-089 (Prompts explain HOW, Prompt MO explains WHY).

## [FEAT-674] Universal [CHUNK-N] Serialization & Situational Pre-RAG Disk Hooking
**Sprint:** Sprint 108.0 (Phase 2)
**Status:** ACTIVE
**Tags:** `#universal_chunking`, `#situational_payloads`, `#evidential_moat`, `[FEAT-666]`, `[BKM-085]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1), `HomeLabAI/tests/test_brain_keyed_filter.py`
**Logic:** Implements pure `format_situational_payload_as_chunks(domain, payload)` serializing heterogeneous pre-RAG disk files (5 dream files for `WYWO`, 2 ledger files for `META`, NVML vitals for `OPERATIONAL`) into uniform indexed `[CHUNK-N]` blocks with `Source:` headers. Collapses empty payloads into `[ZERO_CONTEXT]`.
**Rationale:** Ensures Brain's Stage 1 Evidential Moat filters all situational and historical evidence uniformly via mechanical KEEP/DROP parsing without format exceptions.

## [FEAT-675] Waterfall Parameter Wiring, Composable Line-Jumping & Pinky 10% Voice Delivery
**Sprint:** Sprint 108.0 (Phase 2)
**Status:** ACTIVE
**Tags:** `#waterfall_wiring`, `#contextual_prompts`, `#token_budget_clamp`, `[BKM-087]`, `[BKM-089]`, `[FEAT-658]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1), `HomeLabAI/src/tests/test_two_mice_handover.py`
**Logic:** Wires `vibe` and `topic_directive` through `_run_two_mice_handover()` and `step_pinky_voice()`, appending situational contextual-prompts into `build_two_mice_stage_prompt(stage=2)`. Enforces a dynamic Python token budget for Pinky clamped to 10% of Deep Thought's synthesis length (`max(60, min(150, int(dt_tokens * 0.10)))`) with single-turn conversational boundary enforcement.
**Rationale:** Restores missing behavioral guidance stranded by lead-node abolition and prevents conversational overrun while maintaining sub-1200ms latency.

## [FEAT-676] Conversational Continuation Hinting & Universal Prior Context Hooking
**Sprint:** Sprint 108.0 (Phase 2.5)
**Status:** PLANNED
**Tags:** `#continuation_hinting`, `#anaphora_detection`, `#prior_context_chunks`, `#single_pivot_invariant`, `[FEAT-356]`, `[FEAT-437]`, `[BKM-091]`
**Code:** [HomeLabAI/src/logic/triage_engine.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/triage_engine.py#L1), `HomeLabAI/src/logic/cognitive_hub.py`
**Logic:** Eliminates single-turn amnesia by inferring `is_continuation: bool` from current turn prose (detecting anaphora, deixis, ellipsis, or correction) combined via inclusive OR with the single-pivot momentum invariant. Injects Turn $N-1$ from `round_table_memory` as `[CHUNK-PREV]` into Pinky's Tier 1 reflection (`resolve_hyde_vector`) for grounded search terms and into Brain's Stage 1 Evidential Moat for line-by-line relevance filtering.

## [FEAT-677] Standard Turn-Based Message History & 3B Conversational Grounding
**Sprint:** Sprint 108.0 (Phase 7)
**Status:** ACTIVE
**Tags:** `#turn_based_grounding`, `#multi_turn_history`, `#3b_turn_cohesion`, `#anti_greeting_reset`, `[FEAT-489]`, `[FEAT-676]`, `[BKM-087]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1), `HomeLabAI/src/tests/test_two_mice_handover.py`
**Logic:** Replaces custom pseudo-tags (`[YOUR_OPENING_REACTION]`) in multi-step waterfall handovers with standard multi-turn chat templates (`role: "user"` / `role: "assistant"` / `role: "system"`). Formulates the transition between Pinky Stage 2b Opening Take and Pinky Stage 5 Voice Delivery as a natural conversational assistant turn continuation. Enables 3B open-weights models to perceive multi-step pipeline handovers as authentic conversational dialogue, eliminating redundant greetings, amnesic restarts, and prompt prefix bleed.
**Mechanism:** `build_two_mice_stage_prompt(2, ...)` accepts `prior_assistant_utterance` and compiles standard chat turn dicts for `_process_node_stream()`.
**Rationale:** Solves coreference ambiguity ("check the thing") without bloating Triage with conversational memory, allowing Pinky to deliver authentic opening quips and grounded RAG search terms.

## [FEAT-678] Universal Emission-to-Presentation Routing & Complete Excision of 'Internal' Flags
**Sprint:** Sprint 108.0 (Phase 8)
**Status:** ACTIVE
**Tags:** `#zero_whispering`, `#presentation_mapping`, `#channel_routing`, `#no_internal`, `[FEAT-361]`, `[BKM-098]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1), `HomeLabAI/src/nodes/loader.py`, `HomeLabAI/src/v5/foyer/router.py`, `HomeLabAI/src/logic/override_parser.py`
**Logic:** Completely purges all occurrences of `internal: bool` and `is_internal: bool` parameter flags across the execution and dispatch pipeline. Implements strict, deterministic mapping from every LLM token emission to an observable external presentation channel (`channel="voice"`, `channel="lab"`, `channel="crosstalk"`, `channel="maintenance"`). Replaces legacy `internal=True` calls with `stream_channel="crosstalk"`. Refactors foyer router to process asynchronous non-conversational operations under explicit `intent_type="background_maintenance"` routing to `channel="maintenance"` without suppressing tokens or dropping audit traces.
**Rationale:** Restores 100% adherence to `[FEAT-361]` (Zero Censorship / 100% Transparency), permanently eliminating the hidden text trap and ensuring every token generated across the federated lab is externally observable.

## [FEAT-679] Live MCP Sensory Tool Pipeline for Operational Telemetry
**Sprint:** Sprint 108.0 (Phase 8)
**Status:** ACTIVE
**Tags:** `#live_telemetry`, `#mcp_sensory`, `#operational_vitals`, `#anti_hallucination`, `[FEAT-673]`, `[BKM-098]`, `[BKM-062]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1), `HomeLabAI/src/debug/mcp_prober.py`, `HomeLabAI/config/triage_policy.json`
**Logic:** Establishes live sensory MCP tool execution for conversational queries classified under `OPERATIONAL` (such as GPU thermals, RAPL power envelopes, and system load). Replaces static vector RAG with live hardware prober queries (`peek_strategic_map`, `sys_metrics`, FastMCP hardware probes), formatting output as structured `[LIVE_SENSORY_TELEMETRY]` chunks. When sensor probes are offline, unreachable, or unlinked in the active environment, the hub emits a structured diagnostic envelope (`[TELEMETRY_UNAVAILABLE: SENSOR_TOOL_UNLINKED]`), enforcing that the conversational node reports telemetry scarcity honestly rather than hallucinating metrics.
**Rationale:** Bridges conversational AI directly to physical hardware telemetry while enforcing strict green-lie prevention.

## [LAB-117] M5 Air Serving Baseline & Headroom Port Routing Standard
**Sprint:** Sprint 108.0 (Phase 10) — Baseline Upgraded Sprint 116.0 (2026-12-04)
**Status:** ACTIVE
**Tags:** `#m5_air`, `#omlx`, `#tess_4_5`, `#oq3e`, `#affine8`, `#dspark`, `#dflash2`, `#headroom_proxy`, `#headroom_bypass`, `#ternary_bonsai`, `[LAB-115]`, `[BKM-047]`, `[BKM-049]`
**Code:** [HomeLabAI/src/nodes/mlx_judge_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/mlx_judge_node.py#L1) — `M5-Local-oMLX/control_api.py`, `M5-Local-oMLX/omlx_service.sh`, `HomeLabAI/src/nodes/mlx_judge_node.py`, `HomeLabAI/docs/LAB_INFRASTRUCTURE.md`
**Logic:** Standardizes Node Brain (Apple Silicon M5 Air 32GB) serving topology and port `8002` Headroom gateway routing (`http://192.168.1.46:8002/v1`):
1. **Current Serving Baseline (Sprint 116.0–117.0, `M5-Local-oMLX` `0ff4cd0`):** Runs `Tess-4.5-26B-A3B-oQ3e` (`migtissera/Tess-4.5-26B-A3B` text-only MoE 3B-active + active **`incoai/Inkling-2-Mini-DFlash2` (`drafter: "dflash2"`)** winner; `12.2 GB` on disk / **`12.68 GB` resident RAM**, `0.24–0.25s` warm TTFT, `33–44 tok/s`, bundled DSpark MTP retained as instant toggle) with **`affine8` 8-bit KV cache** (`~2.3 GB` at 128k), leaving `~11.9 GB` headroom under the `24.6 GB` oMLX soft guard (`--memory-guard-gb 28`). Uses `reasoning_effort: "minimal"` as the verified per-request lever for triage, Judge, and L3 workers (`oMLX v0.8.5` ignores `"none"`/`think: false`), with `--initial-cache-blocks 2048`, `--hot-cache-max-size 2GB`, and 32GB NVMe SSD L2 prefix cache spillover (`~/.cache/dflash/prefix_l2`).
2. **Headroom Routing, Selective Bypass & Telemetry (`control_api.py` `0ff4cd0`):** All internal orchestrators and judge nodes route via port `8002`, which exposes `GET /metrics` + `last_telemetry` and `normalize_chat_payload()`. `headroom.compress()` compresses long conversational/RAG prompts, while `should_skip_headroom_compress()` plus client `"options": {"compress": false}` automatically bypass compression on tool-calling payloads, string & list-structured OpenAI code blueprints, and structured `response_format` JSON requests. Client-side context clipping remains strictly barred; full 128k–131,072 context is natively supported.
3. **Historical Origin (Sprint 108.0):** Originally established on `TokenAI-zer--Ternary-Bonsai-2-27B-MLX-oQ2-mtp` (`PQ2_0` 2-bit ternary packing, ~`7.21 GB` RAM), which remains available as a `<10s` `bonsai2` rollback alias.
**Rationale:** Keeps active M5 Air memory, KV cache, and Headroom bypass invariants accurate without rewriting historical Sprint 108.0 provenance, prevents premature prompt truncation, and protects agentic code blueprints from lossy compression.

## [LAB-122] Zero-Host-Allocation Hybrid Inference Topology & Direct VRAM Ingestion Standard
**Sprint:** Sprint 111.0
**Status:** ACTIVE
**Tags:** `#hybrid_engine`, `#llama_cpp`, `#zero_host_allocation`, `#no_host`, `#load_mode`, `#mmap`, `#memory_leak_prevention`, `[LAB-121]`, `[BKM-054]`
**Code:** [/home/jallred/serve_llm.sh](https://github.com/kEnder242/Dev_Lab/blob/master//home/jallred/serve_llm.sh#L1), `HomeLabAI/src/start_vllm.sh`, `HomeLabAI/config/infrastructure.json`
**Logic:** Codifies host memory invariants for heterogeneous dual-GPU inference across NVIDIA CUDA (RTX 2080 Ti) and Intel Arc Vulkan (B580 via localhost loopback RPC port 50052):
1. **Ban `-lm none`**: Forbids disabling memory mapping (`-lm none`). `-lm none` forces raw anonymous heap `malloc()` for offloaded layers, which Linux kernel memory management cannot discard and aggressively writes to disk swap under memory pressure (triggering a 6.5+ GB swap sink).
2. **Mandate `-lm auto` / `mmap`**: Keeps NVMe-backed file mappings (`/speedy`) so unneeded host pages remain clean and are evicted instantly without disk swap allocation.
3. **Enforce `--no-host` (`LLAMA_ARG_NO_HOST=1`)**: Bypasses secondary host-side fallback buffer allocation for layers residing in GPU `DEVICE_LOCAL` VRAM.
4. **Enforce Port 8088 Liveness Gate**: Forbids launching secondary `llama-server` background instances during Foyer wake if port 8088 is already bound and responding.
**Rationale:** Reclaims ~7.3 GB of disk swap, clamps host RSS below 1.2 GB, prevents thermal and memory collisions during nightly maintenance, and preserves 60+ tok/s CUDA prefill velocity.

## [LAB-123] Heterogeneous Silicon Media Isolation & Dynamic DRM Alignment Standard

## [LAB-126] Dual-Homed Network Precedence, AX210 Microcode Hangs & Powerline Jitter Mitigation Standard
**Sprint:** Sprint 115.0 / Sprint 108.10 / Sprint 117 | **Status:** ACTIVE | **Code:** [docs/LAB_INFRASTRUCTURE.md](https://github.com/kEnder242/HomeLabAI/blob/main/docs/LAB_INFRASTRUCTURE.md#L728)  
**Tags:** `#networking`, `#dual_homed`, `#iwlwifi`, `#ax210`, `#route_metrics`, `#powerline_ethernet`, `#arp_flux`, `[LAB-126]`, `[FEAT-665]`  
**Pointers:**
- **Infrastructure Architecture:** [`HomeLabAI/docs/LAB_INFRASTRUCTURE.md:LAB-126`](file:///home/jallred/Dev_Lab/HomeLabAI/docs/LAB_INFRASTRUCTURE.md)
- **Historical Playbook Anchor:** [`Portfolio_Dev/docs/playbooks/OPENAGENT_HANDOVER_PLAYBOOK.md:Spr 108.10`](file:///home/jallred/Dev_Lab/Portfolio_Dev/docs/playbooks/OPENAGENT_HANDOVER_PLAYBOOK.md#L30)
- **Modprobe Power Config:** `/etc/modprobe.d/iwlwifi.conf`
- **Dual-Homed ARP Isolation Sysctl:** `/etc/sysctl.d/99-dual-home-arp.conf`
**Rationale:** Establishes permanent operational guidance for Intel AX210 Wi-Fi card microcode hangs (`iwlwifi err=-5` / `NMI_INTERRUPT_UMAC_FATAL`, mitigated via BSSID pinning `jason 2` → `94:18:65:74:9A:38`, power-save clamps, rev-78 firmware step-back, and `apt-mark hold`) and dual-homed `eno1` + `wlp8s0` coexistence on `192.168.1.0/24`. **Dec 9, 2026 Empirical Update:** Root-caused recurring 12h `eno1` IPv4 lease loss (`192.168.1.240`) to Linux ARP flux (`wlp8s0` MAC `74:3A:F4:34:12:A5` answering `eno1`'s own ACD probes) and permanently resolved it via `/etc/sysctl.d/99-dual-home-arp.conf` (`arp_ignore=1`, `arp_announce=2`, `rp_filter=2`), restoring clean Kender `:11434` failover over `eno1` (`5.15 ms` idle router RTT, `0%` loss). However, head-to-head bulk TCP benchmarks proved the physical AC powerline wire is still severely bandwidth-limited (`2.49 MB/s` down / `7.62 MB/s` up vs `24.86 MB/s` down / `15.86 MB/s` up on `wlp8s0` — `10×` slower down). Therefore, route precedence remains **Wi-Fi primary (`wlp8s0` metric `100`) → Powerline clean backup (`eno1` metric `150`)** with `/etc/sysctl.d/99-dual-home-arp.conf` permanent.

**Sprint:** Sprint 111.0
**Status:** ACTIVE
**Tags:** `#heterogeneous_silicon`, `#arc_b580`, `#intel_qsv`, `#jellyfin`, `#drm_node_enumeration`, `#vram_isolation`, `#zero_vram_impact`, `[LAB-122]`, `[FEAT-069]`, `[FEAT-427]`, `[BKM-024]`
**Code:** [Portfolio_Dev/field_notes/jellyfin_autotune.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/jellyfin_autotune.py#L1), `/var/lib/jellyfin-data/config/config/encoding.xml`, `Dev_Lab/jellyfin_resolution.md`
**Logic:** Codifies the architectural boundary and boot-time hardware synchronization for multi-GPU media isolation between dedicated AI compute (NVIDIA RTX 2080 Ti) and hardware-accelerated media transcoding (Intel Arc B580):
1. **Zero-VRAM NVIDIA Isolation**: 100% of the NVIDIA RTX 2080 Ti (11GB CUDA) VRAM is reserved for local LLM inference (vLLM / llama.cpp / Foyer on port 8088/8765). Media server processes (Jellyfin) are strictly barred from initializing CUDA or NVENC, maintaining 0 MB VRAM overhead.
2. **Dedicated Arc B580 QSV Pipeline**: Media transcoding is exclusively routed to the Intel Arc B580 (PCI `0000:03:00.0`, Battlemage G21) using Intel QuickSync (`qsv`) with modern codec acceleration (AV1 encode/decode, HEVC 10-bit, VP9, H.264) and VPP tonemapping.
3. **Dynamic DRM Node Alignment (The Enumeration Trap)**: Linux kernel DRM render node numbers (`/dev/dri/renderD*`) are non-deterministic across reboots and driver unbind/rescan cycles (`renderD128` Haswell iGPU, `renderD129` RTX 2080 Ti, `renderD130` Arc B580). Pinning static node numbers in `encoding.xml` causes severe transcode failure (Intel `iHD` driver failing on NVIDIA GPU during subtitle burning). `jellyfin_autotune.py` resolves the immutable PCI bus token `/dev/dri/by-path/pci-0000:03:00.0-render` to its active `renderD*` node dynamically via `os.path.realpath()`.
4. **Current State**: `encoding.xml` is actively aligned to `/dev/dri/renderD130` (Arc B580 QSV). Subtitle burning transcode runs at 16.1x realtime with 0 MB NVIDIA VRAM allocation. `jellyfin_autotune.py` has been modernized to enforce this invariant idempotently.
5. **Next Actions / Target Trajectory**:
   - Install a systemd oneshot boot service (`jellyfin-drm-sync.service` or via `lab-boot-sentinel.service`) executing `jellyfin_autotune.py` before Jellyfin accepts client playback requests on system boot.
   - Author `/etc/udev/rules.d/92-jellyfin-arc.rules` to create a permanent `/dev/dri/arc_render` symlink from PCI `0000:03:00.0`.
   - Maintain multi-tenancy testing to ensure 4K AV1 subtitle transcoding coexists transparently with 35B MoE dual-GPU inference.
**Rationale:** Eliminates silent subtitle playback crashes in Jellyfin, prevents GPU driver deadlocks between `iHD` and `nvidia`, and guarantees compute availability for the AI Foyer.


## [FEAT-680] Hardware & Gateway Reasoning Lever Protocol (Transport-Layer Thinking Control)
**Sprint:** Sprint 108.0 (Phase 10)
**Status:** ACTIVE
**Tags:** `#reasoning_lever`, `#thinking_suppression`, `#gateway_proxy`, `#litellm_kender`, `[BKM-079]`, `[FEAT-582]`, `[LAB-116]`
**Code:** [HomeLabAI/config/litellm_kender.yaml](https://github.com/kEnder242/HomeLabAI/blob/main/config/litellm_kender.yaml#L1), `HomeLabAI/src/nodes/loader.py`, `HomeLabAI/src/nodes/mlx_judge_node.py`
**Logic:** Codifies transport-layer reasoning control across local silicon, abolishing brittle prompt-level instructions (*"Do not think"*). For Node KENDER (Ollama 4090), routes all deterministic JSON and sovereign judge queries through the `litellm-kender.service` gateway on port `11435` (`http://127.0.0.1:11435/v1`) which translates requests to Ollama's native `/api/chat` with `extra_body.options.enable_thinking: false` and root `"think": false` per `loader.py:850`. For Node Brain (M5 Air oMLX), enforces thinking toggles via `control_api.py` sidecar on port `8002` (`POST /thinking` or `extra_body: {"enable_thinking": False}`).
**Rationale:** Base reasoning models (Qwen 3.8 / DeepSeek R1) have reasoning priors baked into weights; prompt manipulation causes sampler probability conflicts and JSON payload cutoffs. Enforcing thinking suppression in the transport layer guarantees deterministic, sub-second JSON evaluations.

## [FEAT-681] The Zero-Concurrency Conveyor-Belt Invariant (Schedule Over Locks)
**Sprint:** Sprint 108.0 (Phase 10)
**Status:** ACTIVE
**Tags:** `#zero_concurrency`, `#conveyor_belt`, `#schedule_over_locks`, `#daemon_boundary`, `[INS-051]`, `[BKM-099]`, `[FEAT-416]`, `[FEAT-629]`
**Code:** [HomeLabAI/src/infra/nightly_forge.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/nightly_forge.py#L1), [field_notes/nibble_v2.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/nibble_v2.py#L438), `HomeLabAI/src/v5/foyer/router.py`
**Logic:** Enforces strict temporal serialization for all overnight maintenance operations, establishing that file race conditions must be resolved by schedule design rather than multi-process file locks. Operations execute as a single-threaded conveyor belt: 02:00–02:30 AM LoRA Forge / Thermal Soak & Dual Swap Flush (`flush_swap_residency` & `flush_host_swap`) with quiesced VRAM $\to$ 02:30–03:00 AM Subconscious Dreaming & Wisdom Refinement $\to$ 03:00–05:00 AM Tail Mop-up (Historical Journal-to-DNA Bridge & `refine_gem.py`) $\to$ 05:00–06:00 AM Quiescent Buffer (zero jobs) $\to$ 06:00 AM Morning Probe Watchdog (`[FEAT-608]`). Daytime archive ingestion executes strictly outside the 02:00–05:59 window via `field-notes-nibbler.timer` (`Type=oneshot` invoking `field_notes/nibble_v2.py` every 30 min with Foyer WS preemption); persistent 24/7 scanning daemons (`mass_scan.py` loop) are permanently retired, and external batch scripts must never directly mutate or truncate files actively tailed by running daemons (`foyer_queue.jsonl`).
**Rationale:** Eliminates deadlocks, file truncation offset desyncs, and VRAM thrashing caused by concurrent background tasks running across maintenance windows.








## [FEAT-682] Density-Weighted Archive Queue Scheduler
**Sprint:** Sprint 109.0 (Phase 1)
**Status:** ACTIVE
**Tags:** `#archive_queue`, `#slow_burn`, `#density_weighting`, `#gap_files`, `[BKM-089]`, `[FEAT-101]`
**Code:** [Portfolio_Dev/field_notes/scan_queue.py](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/scan_queue.py#L1), `Portfolio_Dev/field_notes/scan_pinky.py`
**Logic:** Replaces random file shuffling (`random.shuffle(note_files)`) in background Slow Burn scanning with an empirical density-weighted scheduling metric: $\text{Priority} = \frac{\text{Total File Lines}}{\text{Indexed Gems in Archive} + 1}$. Schedules files with extensive historical spans but low indexed gem counts (`notes_2005_SSPD.txt`, `notes_2007_LAD.txt`, `notes_2019_DPV.txt`) at the head of the ingestion queue, ensuring balanced historical representation.
**Rationale:** Eliminates starvation of newly recovered or sparsely dated legacy notes corpora by heavily saturated contemporary log files (`notes_2024_PIAV.txt`).

## [FEAT-683] 4-Tier Epistemic Memory Architecture (Bedrock, Focals, Gems, Raw Notes)
**Sprint:** Sprint 109.0 (Phase 1)
**Status:** ACTIVE
**Tags:** `#4_tier_rag`, `#epistemic_memory`, `#career_compass`, `#focal_dna`, `#spatial_anchors`, `#ground_truth`, `[FEAT-405]`, `[FEAT-410]`, `[FEAT-437]`, `[FEAT-451]`, `[FEAT-540]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1), `HomeLabAI/src/nodes/archive_node.py`, `Portfolio_Dev/field_notes/ingest_focals.py`, `Portfolio_Dev/field_notes/data/focal_mesh.json`
**Logic:** Fully restores and formalizes the 4-tier epistemic memory hierarchy, superseding the flattened implementations of `FEAT-405`, `FEAT-410`, and `FEAT-437`:
  - **Tier 1 (Career Bedrock)**: Verified work history and platform anchors loaded directly into system prompt triage under the Completeness of Era Bedrock Standard.
  - **Tier 2 (Strategic Focals & Milestones)**: Annual performance reviews (`2008`–`2016`) ingested into `focal_mesh.json` and ChromaDB `focal_dna`, probed sub-20ms by `step_pre_triage` (`[FEAT-540]`) to supply gravitational `vector_hint` anchors for triage.
  - **Tier 3 (Technical Scars & Gems)**: High-density distilled engineering gems carrying immutable `spatial_anchor` (`line_start`, `line_end`) and `temporal_anchor` metadata, indexed in `long_term_wisdom`.
  - **Tier 4 (Physical Raw Notes Ground Truth)**: Un-embedded physical `.txt` files in `/home/jallred/knowledge_base/`, surgically hydrated on-demand into Deep Thought's prompt payload via automated Ripgrep (`[FEAT-451]`).
**Rationale:** Prevents context window blowouts and prefill latency from raw note flooding while eliminating the loss of strategic career context caused by flat single-layer vector retrieval.


## [FEAT-661] Vibe-013 Persona & Reflex Harmonization
**Sprint:** Sprint 108.0
**Status:** ACTIVE
**Tags:** `#thought_stream`, `#dual_console`, `#micro_telemetry`, `#intercom_v2`, `[BKM-007]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1) — `HomeLabAI/src/logic/cognitive_hub.py:CognitiveHub.build_dual_thought_packet`, `HomeLabAI/src/v5/foyer/intercom_v2.js`
**Logic:** Builds dual-console WebSocket `thought_stream` telemetry packets separating Left Console conversational reflex (Pinky spoken response) from Right Console epistemic deliberation (Brain/Deep Thought evidence and entailment). Injects inline micro-telemetry tokens (`[SID: ...] [PID: ...]`) to provide physical provenance without polluting conversational prose.
**Rationale:** Decouples conversational voice from deep analytical reflection, allowing simultaneous low-latency chat delivery and detailed auditability.

## [FEAT-666] Mechanical Evidential Moat (Evidence-Before-Verdict Gate)
**Sprint:** Sprint 108.0
**Status:** ACTIVE
**Tags:** `#evidential_moat`, `#evidence_before_verdict`, `#bkm_015`, `#grounding_gate`, `[BKM-085]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1) — `HomeLabAI/src/logic/cognitive_hub.py:CognitiveHub._enforce_evidential_moat`, `HomeLabAI/src/nodes/archive_node.py`
**Logic:** Enforces an explicit mechanical gate requiring evidence chunks to be harvested and loaded into the epistemic state BEFORE Deep Thought or Pinky can render a verdict. If no evidence chunks meet minimum relevance thresholds, the system is mechanically barred from issuing speculative assertions, forcing explicit scarcity reporting (`INSUFFICIENT_EVIDENCE`).
**Rationale:** Mechanically eliminates conversational hallucination and "Green Lie" ungrounded claims by making lack of evidence a first-class control flow branch.

## [FEAT-667] Out-of-band Entailment Audit on Deep Thought (Right Console)
**Sprint:** Sprint 108.0
**Status:** ACTIVE
**Tags:** `#entailment_audit`, `#right_console`, `#out_of_band`, `#epistemic_verification`, `[BKM-090]`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1) — `HomeLabAI/src/logic/cognitive_hub.py:CognitiveHub.audit_entailment_stream`, `HomeLabAI/src/nodes/mlx_judge_node.py`
**Logic:** Dispatches an asynchronous out-of-band verification query to Node Brain (M5 Air Bonsai-27B via Headroom port 8002) evaluating whether Deep Thought's conclusion strictly follows from the retrieved chunk evidence. Emits audit verdicts (`PASS` / `MISMATCH`) directly to the Right Console (`insightConsole`) without stalling or polluting the user's primary conversational stream on the Left Console.
**Rationale:** Provides independent judicial oversight on complex hardware reasoning without incurring serial turnaround latency.

## [FEAT-668] Ripgrep Ground Truth Hydration Bridge & Balanced Anchor Quotas
**Sprint:** Sprint 108.0 / Sprint 110.0
**Status:** ACTIVE
**Tags:** `#ripgrep_bridge`, `#ground_truth_hydration`, `#anchor_quotas`, `#starvation_prevention`, `[BKM-088]`, `[BKM-090]`
**Code:** [HomeLabAI/src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L837) — `HomeLabAI/src/nodes/archive_node.py:execute_grep_search_pivot`, `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/debug/test_empirical_step_harness.py`
**Logic:** Establishes a fast ripgrep hydration pipeline that dynamically harvests search anchors across multiple prompt tiers (user entities, triage terms, and HyDE anchors), enforcing strict word boundaries (`-w`) and round-robin quota balancing across distinct terms. Prevents high-frequency anchors (`Mailbox`) from starving critical low-frequency hardware error table anchors (`BERT`, `HEST`, `MCA`, `RAS`). Hydrates matching raw note lines directly into Deep Thought's Stage 4 prompt payload within <50ms.
**Rationale:** Guarantees that Deep Thought is grounded on raw physical text files (WHEA HEST error tables, register offsets) even when vector embeddings miss nuanced acronyms.

## [FEAT-671] Brain Rich Chunk Evidence Restoration & Right Console Accordion GUI
**Sprint:** Sprint 108.0
**Status:** ACTIVE
**Tags:** `#rich_chunks`, `#right_console`, `#accordion_gui`, `#bkm_091`, `#bkm_092`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L1) — `HomeLabAI/src/logic/cognitive_hub.py:CognitiveHub._format_rich_chunks`, `HomeLabAI/src/v5/foyer/intercom_v2.js`
**Logic:** Formats retrieved RAG and Ripgrep evidence into structured expandable accordion cards on the Right Console (`insightConsole`). Preserves spatial provenance (`[CHUNK-N]`, source file, line ranges, score, relevance badge) while giving operators 1-click drill-down into raw chunk text without cluttering conversational dialog.
**Rationale:** Restores full evidential visibility for operators and prevents epistemic entanglement between raw citations and synthesized conclusions.

## [FEAT-685] Universal Bucketed Ripgrep Engine & Syntactic Boundary Balancing
**Sprint:** Sprint 110.0
**Status:** ACTIVE
**Tags:** `#ripgrep`, `#bucketed_search`, `#bkm_015`, `#anti_starvation`, `#syntactic_word_boundary`, `#ground_truth`, `[FEAT-451]`, `[FEAT-668]`
**Code:** [HomeLabAI/src/nodes/archive_node.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/nodes/archive_node.py#L837) — `HomeLabAI/src/nodes/archive_node.py:execute_grep_search_pivot`, `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/tests/test_ripgrep_hydration.py`
**Logic:** Replaces naive single-process ripgrep execution with a discrete multi-bucket search engine. Each extracted anchor is allocated an isolated quota bucket (`bucket_allocation = max(2, max_matches // len(anchors))`) within a total budget (default 30 matches), followed by a dynamic overflow cascade to utilize spare headroom. Strictly complies with `[BKM-015]` by replacing hardcoded domain acronym lookup tables with a universal syntactic word boundary heuristic (`re.match(r"^[A-Z0-9_\.]{2,6}$", anchor) or anchor.isupper() or len(anchor) <= 5`).
**Rationale:** Ripgrep compiles multiple `-e` patterns into a single automaton, allowing high-frequency terms like `Mailbox` (200+ matches) to exhaust quota budgets and completely starve rare hardware tables (`BERT`, `HEST`, `MCA`). Bucketed isolation guarantees zero-starvation recall while remaining fully domain-agnostic.

## [FEAT-686] SCRIPT DNA Ledger, Ambient Diagnostic Sentinel & Physician's Catalog Ingestion
**Sprint:** Sprint 110.0
**Status:** ACTIVE
**Tags:** `#script_dna`, `#ambient_recall`, `#diagnostic_ledger`, `#chromadb`, `#physicians_catalog`, `[BKM-081]`, `[BKM-086]`
**Code:** [HomeLabAI/docs/DIAGNOSTIC_SCRIPT_MAP.md](https://github.com/kEnder242/HomeLabAI/blob/main/docs/DIAGNOSTIC_SCRIPT_MAP.md#L1), `Portfolio_Dev/sync_chroma_dna.py:parse_diagnostic_scripts`, `HomeLabAI/src/curator/ambient_recall.py`
**Logic:** Creates a first-class `SCRIPT` DNA domain (`[SCR-xxx]`) cataloging all 105 active and historical diagnostic instruments from `DIAGNOSTIC_SCRIPT_MAP.md` (Section 1–18). Ingests tools into ChromaDB collection `diagnostic_dna` on port 8001 with structured metadata (`script_id`, `name`, `path`, `status`, `goal`, `source`, `type: SCRIPT`). Wires the ambient recall sentinel in `ambient_recall.py` to recognize `SCR-xxx` identifiers and query `diagnostic_dna` vectors during prompt construction, ambiently surfacing relevant diagnostic harnesses into context when matching operational or forensic symptoms occur.
**Rationale:** Eliminates tool amnesia across sprints by elevating ad-hoc test scripts and diagnostic gauntlets to first-class, semantically searchable CLaRa-DNA behavioral cards.

## [FEAT-693] Hold-Last (`LOCF`) `p95`-Normalized Inference Step Timeline & Windowed Telemetry
**Sprint:** Sprint 118.0 (Phases 4–5)
**Status:** ACTIVE
**Tags:** `[FEAT-T20.2]`, `[FEAT-463]`, `[WIS-015]`, `[BKM-024]`, `#locf`, `#p95_scaling`, `#inference_telemetry`
**Code:** [Portfolio_Dev/field_notes/status.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/status.html#L368) — `Portfolio_Dev/field_notes/status.html:buildInferenceBuckets`, `HomeLabAI/src/v5/foyer/router.py:handle_telemetry_kpi`, `HomeLabAI/src/infra/telemetry_collector.py:TelemetrySample`, `HomeLabAI/src/nodes/loader.py:_emit_telemetry`
**Logic:** Upgrades `/telemetry_kpi` with `?hours=` time-windowing (`0.1–168h`), plumbs ground-truth tokenizer `prompt_tokens` (`usage.prompt_tokens` / `prompt_eval_count`) into `TelemetrySample` / `telemetry_ledger.jsonl`, and renders a Grafana-sized (`400px`) Hold-Last (Last-Observation-Carried-Forward) step-plateau chart across 6 toggleable series (`TTFT (ms)`, `IN TOK`, `OUT TOK`, `TOK/S`, `GPU W`, `JOULES (J)`). Each turn establishes a persistent horizontal plateau until the next turn arrives (seeded at the left edge via `priorHeld`, with baseline ticks marking fresh turns), normalized linearly against each series's robust `p95` (`104%` soft headroom ceiling).
**Mechanism:** `buildInferenceBuckets()` and `drawInferenceBlendTimeline()` in `status.html`; `handle_telemetry_kpi` & `handle_telemetry_ingest` in `router.py`; `test_telemetry_kpi_window.py` & `test_telemetry_grounding.py`.
**Rationale:** Sparse, heavy-tailed LLM inference events (`22×` max-to-median TTFT range) flatten traditional max-scaled or zero-filled line charts into unreadable spikes while failing to align with continuous Grafana sweeps (`1H` / `8H` / `24H` / `7D`). Hold-last `p95` plateaus make prefill (`TTFT` + `IN TOK`), decode (`OUT TOK` + `TOK/S`), and energy (`GPU W` + `JOULES`) step proportionally on one noise-free panel.

## [FEAT-694] Unified Swarm Trajectory, Flame-Stacked Reliability & Δt1–Δt5 Round Table Scatters
**Sprint:** Sprint 118.0 (Phases 4–5)
**Status:** ACTIVE
**Tags:** `[FEAT-496]`, `[FEAT-525]`, `[SCR-082]`, `[BKM-024]`, `#swarm_reliability`, `#round_table_scatters`, `#grafana_triage`
**Code:** [Portfolio_Dev/field_notes/benchmarks.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/field_notes/benchmarks.html#L785) — `Portfolio_Dev/field_notes/benchmarks.js:renderSwarmTokenChart`, `Portfolio_Dev/field_notes/benchmarks.js:renderSwarmReliabilityChart`, `Portfolio_Dev/field_notes/benchmarks.js:renderRoundTableScatter`, `HomeLabAI/src/tests/test_benchmarks_elapsed_time_ui.py`
**Logic:** Blends `Tokens per Sprint` (stacked by tier with solid `CERTIFIED` vs. hatched `ESCALATED` fills), `Local Reliability`, and `Swarm Reliability` (bottom→top `Aborted` Red → `Escalated` Amber → `Certified` Green flame-stacked run counts) into one unified `.chart-card` on `benchmarks.html`. Unifies `Live Round Table Telemetry` across monotonic log-scale `Elapsed Time` and live 7-day Δt1–Δt5-colored X/Y scatters (`Joules vs. Output Tokens`, `TTFT vs. Prompt Tokens` with `Output Tokens` fallback, and `GPU Power (W) vs. Output Tokens`), paired with Grafana `0–100%` `System Triage (%)` (`panelId=12`).
**Mechanism:** `setDelegationSubTab()`, `setRoundTableSubTab()`, and Canvas 2D renderers in `benchmarks.html` / `benchmarks.js`; Grafana `pinky_dashboard.json` Panel 12.
**Rationale:** Consolidates scattered delegation and round-table charts into two cohesive multi-tab `.chart-card` workspaces while retiring the ephemeral 5s `/sys_metrics` browser poller in favor of persistent 7-day Prometheus/Grafana retention.

## [FEAT-695] DNA Forge Collapsible Quality, Kabal Staging & Nested Registry HUD
**Sprint:** Sprint 118.0 (Phases 4–5)
**Status:** ACTIVE
**Tags:** `[FEAT-401]`, `[FEAT-596]`, `[FEAT-665]`, `[LOOP-004]`, `#dna_forge`, `#rag_eval`, `#judge_health`
**Code:** [Portfolio_Dev/dna_forge/templates/dna_forge.html](https://github.com/kEnder242/Portfolio_Dev/blob/main/dna_forge/templates/dna_forge.html#L30) — `Portfolio_Dev/dna_forge/js/dna_forge.js`, `Portfolio_Dev/dna_forge/css/dna_forge.css`, `Portfolio_Dev/field_notes/dna_forge_build.py`
**Logic:** Relocates `RAG EVAL` to the top of DNA Forge while strictly partitioning `validation_ledger.jsonl` schemas (RAG `kender_audit` vs. LoRA training vs. fourth-wall feedback), surfacing live 24h Sovereign Judge health from `judge_backpressure.jsonl`, and dynamically discovering lakehouse draft years (`__LAKEHOUSE_YEARS__`). Organizes `#tab-review-view` into a 3-tier collapsible `<details>` stack: `🛡️ Quality & RAG Health` (rolled up to a 1-line KPI strip by default) → `📑 Active Kabal Staging` (rolled up when empty, auto-expanding on `+ Stage`) → `🧬 Federated DNA Registry` (open by default, nesting the `#wisdom-container` card grid inside its roll-up body).
**Mechanism:** Collapsible `<details>` HUD templates in `dna_forge.html`, async JSONL evaluators in `dna_forge.js`, and build-time lakehouse injection in `dna_forge_build.py`.
**Rationale:** Places RAG and Judge quality telemetry directly above DNA card curation while keeping staging and registry controls compact and non-intrusive.

## [FEAT-696] Scheduled Standby / Maintenance Window Governance (`maintenance_window.json`)
**Sprint:** Sprint 118.0 (Phases 1–2)
**Status:** ACTIVE
**Tags:** `[FEAT-619]`, `[BKM-024]`, `[BKM-062]`, `#maintenance_window`, `#standby`, `#anti_green_lie`
**Code:** [HomeLabAI/src/infra/standalone_accountability_watchdog.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/infra/standalone_accountability_watchdog.py#L1) — `Portfolio_Dev/field_notes/status.html`, `HomeLabAI/src/tests/test_standalone_accountability_watchdog.py`
**Logic:** Implements a declarative, time-bounded `HomeLabAI/config/maintenance_window.json` (`--standby` / `--resume` CLI) that suppresses strictly remote-quorum (`Kender` / `M5 Air`) morning probe alarms (`MAINTENANCE_DEGRADED`) during planned travel while keeping all local `z87` VRAM, ReBAR, swap, sanitization, and dreaming checks 100% hard-enforced, surfacing amber `[MAINTENANCE]` badges across the restored 5-card `Live Lab Vitals` grid in `status.html`.
**Mechanism:** Maintenance window loader and remote-quorum classifier in `standalone_accountability_watchdog.py`; 5-card health-badge renderer in `status.html`.
**Rationale:** Prevents expected travel offline windows from generating false alarm fatigue without weakening anti-green-lie accountability on the always-on `z87` host.

## [FEAT-697] Conversational WYWO Overnight Vignette Synthesis & `BKM-092` Standup Framing
**Sprint:** Sprint 118.0 (Phase 5)
**Status:** ACTIVE
**Tags:** `[FEAT-409]`, `[FEAT-658]`, `[BKM-015]`, `[BKM-092]`, `#wywo`, `#overnight_vignette`, `#temporal_disentanglement`
**Code:** [HomeLabAI/src/logic/cognitive_hub.py](https://github.com/kEnder242/HomeLabAI/blob/main/src/logic/cognitive_hub.py#L2345) — `HomeLabAI/src/infra/nightly_forge.py:build_wywo_nightly_dialogue`, `HomeLabAI/src/dream_cycle.py`, `HomeLabAI/src/tests/test_wywo_briefing.py`
**Logic:** Records dated `refined_topics` in `dream_cycle.py`, invokes the live vocal LLM in `nightly_forge.py` Stage 5 (`build_wywo_nightly_dialogue()`, `BKM-015`) to persist a warm 4-line Pinky & The Brain overnight banter vignette above the G2 watchdog footer in `nightly_dialogue.json`, and wraps every WYWO source chunk in `cognitive_hub.py` with explicit `BKM-092` temporal provenance headers (`Overnight Mice Dialogue`, `Overnight Dream Excavation (from <year> archive)`, `Live Lab Runtime (2026)`) paired with an in-character WYWO catch-up `[MODE]: STANDUP` prompt.
**Mechanism:** `DreamManager.refined_topics` in `dream_cycle.py`, `build_wywo_nightly_dialogue()` in `nightly_forge.py`, and WYWO payload assembly in `cognitive_hub.py`.
**Rationale:** Restores the authentic "While You Were Out" lab catch-up feel on `WYWO` turns while preventing historical career archive gems from being narrated as work executed today.

---

## 🏛️ Appendix: Bicameral Rapid Iteration Features (Sprints 60–75)
*Documented for historical traceability and code comment alignment.*

### [FEAT-503] Eager Resident Node Ignition
**Sprint:** Sprint 68.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/v5/foyer/router.py:4184`  
Pre-warms and launches all resident background daemon workers on Foyer startup to eliminate first-touch cold probe penalties.

### [FEAT-504] Unified Telemetry Logger & Tier Allocation
**Sprint:** Sprint 68.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/infra/cumulative_telemetry.py:33`  
Computes physical execution tier allocation (`TIER_1_LOCAL_SOVEREIGN` vs `TIER_2_SWARM_BURST`) across multi-node telemetry streams.

### [FEAT-512] Smart Heartbeat Polling & Live Telemetry Inspector
**Sprint:** Sprint 69.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/tests/delegate.py:1991`  
Provides non-blocking heartbeat inspection and token telemetry polling for delegated subagent and swarm sessions.

### [FEAT-526] Unified Nested Ledger
**Sprint:** Sprint 70.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/tests/test_unified_ledger_ui.py`  
Verification suite and rendering pipeline for nested hierarchical sovereign execution ledgers.

### [FEAT-527] Sanitized Public Benchmark Exporter
**Sprint:** Sprint 70.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/tests/test_benchmark_sanitizer.py`  
Sanitization pipeline stripping internal host paths and credentials before exporting benchmark datasets to `www_deploy`.

### [FEAT-529] Physical Stopwatch & Atomic Delta Export Engine
**Sprint:** Sprint 71.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/logic/cognitive_hub.py:2050`, `HomeLabAI/src/memory/blackboard_ledger.py:2`  
Per-stage nanosecond stopwatch recording physical inference elapsed durations and exporting atomic turn deltas to `round_table_deltas.json`.

### [FEAT-531] Speculative Triage Engine Seats & Probe Calibration
**Sprint:** Sprint 71.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/logic/speculative_triage.py:15`  
Dynamic latency calibration for speculative triage seats, enforcing 2x timeout thresholds on cold network probes.

### [FEAT-533] Pure Prompt-Guided Semantic Triage Gatekeeper
**Sprint:** Sprint 72.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/logic/cognitive_hub.py:1919`  
Enforces pure prompt-guided semantic triage pursuant to `[BKM-015-GUARD]`, barring regex string matching in user domain classification.

### [FEAT-534] Speculative Triage Relay (Multi-Seat vs Local vLLM)
**Sprint:** Sprint 72.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/logic/cognitive_hub.py:1922`  
Multi-seat speculative triage dispatcher evaluating latency and availability across local vLLM, M5 Air, and remote swarms.

### [FEAT-558] Multi-Turn Reflection Stripper & Session Ledger Circuit Breaker
**Sprint:** Sprint 76.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/logic/cognitive_hub.py:147`  
Strips internal reflection tokens (`<thought>...</thought>`) before persisting session history and broadcasting to client UI.

### [FEAT-559] Pinky Domain Foil for Ambiguous Queries
**Sprint:** Sprint 76.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/logic/cognitive_hub.py:2288`  
Directs Pinky to provide exploratory associative framing when Stage 1 triage indicates high semantic ambiguity.

### [FEAT-561] Wisdom Studio Direct Card In-Place Save
**Sprint:** Sprint 77.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/v5/foyer/router.py:970`  
REST endpoint and UI action enabling atomic, in-place card editing and disk persistence directly from Wisdom Studio.

### [FEAT-562] Automated Nightly Wisdom Synthesis Refiner
**Sprint:** Sprint 77.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/infra/nightly_forge.py:762`  
Overnight batch refiner deduplicating and semantically clustering newly mined wisdom gems.

### [FEAT-606] Words-First Inline DNA Citation & Lens Swapper
**Sprint:** Sprint 87.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/v5/foyer/router.py:1062`  
Provides interactive inline lens swapping (`/paper/swap_lens`) to substitute raw text passages with formal DNA citations.

### [FEAT-684] Post-Modification Live Shakedown Protocol
**Sprint:** Sprint 111.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/docs/Protocols.md:BKM-101`  
First-run execution mandate requiring immediate end-to-end execution of modified scripts in the live target environment to eradicate import misses, syntax errors, and suppressed stderr failures before declaring task victory.

### [FEAT-685] Centralized Timeout Management & Headroom Governance
**Sprint:** Sprint 111.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/config/lab_accountability_thresholds.json:timeouts`  
**Tags:** `[LAB-119]`, `[BKM-101]`, `[BKM-024]`, `[BKM-062]`, `[FEAT-619]`, `[FEAT-608]`, `[FEAT-462]`  
**Pointers:**
- **Canonical Configuration:** [`HomeLabAI/config/lab_accountability_thresholds.json:timeouts`](file:///home/jallred/Dev_Lab/HomeLabAI/config/lab_accountability_thresholds.json#L21-L28)
- **Infrastructure Architecture:** [`HomeLabAI/docs/LAB_INFRASTRUCTURE.md:LAB-119`](file:///home/jallred/Dev_Lab/HomeLabAI/docs/LAB_INFRASTRUCTURE.md)
- **Operational Verification Protocols:** [`HomeLabAI/docs/Protocols.md:BKM-101`](file:///home/jallred/Dev_Lab/HomeLabAI/docs/Protocols.md#L2078) (Shakedown), `BKM-024` (Live Verification), `BKM-062` (Ground Truth)
- **Governed Subsystems:** `probe_round_table_accountability.py` (`[FEAT-608]`), `standalone_accountability_watchdog.py` (`[FEAT-619]`), `src/nodes/loader.py` (`[FEAT-462]`)
**Rationale:** Single canonical configuration home and interface for all system timeouts (round table deliberation, watchdog subprocess, engine warm-up, and foyer probes). Prevents doc-duplication by using structured pointers to generic config documentation and features so ambient hooks can directly discover and tune headroom without copying narrative text blocks.

### [FEAT-687] Subconscious Dream Round Table Deliberation & Ledger Telemetry
**Sprint:** Sprint 113.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/v5/foyer/router.py:5770`  
**Tags:** `[FEAT-403]`, `[FEAT-525]`, `[BKM-102]`, `[BKM-095]`, `[BKM-024]`  
**Pointers:**
- **Foyer Router Queue Drainer:** [`HomeLabAI/src/v5/foyer/router.py:5766-5777`](file:///home/jallred/Dev_Lab/HomeLabAI/src/v5/foyer/router.py#L5766-L5777)
- **Subconscious Dream Engine:** [`HomeLabAI/src/dream_cycle.py:81-99`](file:///home/jallred/Dev_Lab/HomeLabAI/src/dream_cycle.py#L81-L99)
- **Round Table Delta Ledger:** [`Portfolio_Dev/field_notes/data/round_table_deltas.json`](file:///home/jallred/Dev_Lab/Portfolio_Dev/field_notes/data/round_table_deltas.json)
**Rationale:** Subconscious dream passes (`[DREAM_PASS]`) emitted during nightly synthesis execute full multi-actor division of labor across Brain, Deep Thought, Pinky, and the Sovereign Critic. While `[INTERNAL]` and `[REFINE]` passes are isolated from conversational queues to avoid loops, `[DREAM_PASS]` is explicitly protected and un-gagged in the Foyer router queue drainer, guaranteeing that overnight synthesis deliberations are evaluated across the full actor cluster and recorded in the permanent Round Table latency ledger.

### [FEAT-688] Asynchronous Pre-Triage Silicon Priming & Holistic Wake-on-LAN Pipeline
**Sprint:** Sprint 114.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/logic/cognitive_hub.py:step_pre_triage`, `HomeLabAI/src/infra/engine_client.py:wake_m5_air`  
**Tags:** `[BKM-103]`, `[FEAT-500]`, `[FEAT-531]`, `[FEAT-586]`, `[FEAT-685]`, `[BKM-024]`, `[BKM-083]`  
**Pointers:**
- **Cognitive Pre-Triage Stage:** [`HomeLabAI/src/logic/cognitive_hub.py:step_pre_triage`](file:///home/jallred/Dev_Lab/HomeLabAI/src/logic/cognitive_hub.py#L3405-L3422)
- **Canonical Engine Client Wake:** [`HomeLabAI/src/infra/engine_client.py:wake_m5_air`](file:///home/jallred/Dev_Lab/HomeLabAI/src/infra/engine_client.py#L22-L55)
- **Speculative Triage Relay:** [`HomeLabAI/src/logic/speculative_triage.py:resolve_active_deep_thought_target`](file:///home/jallred/Dev_Lab/HomeLabAI/src/logic/speculative_triage.py#L171-L203)
- **Infrastructure Architecture:** [`HomeLabAI/docs/LAB_INFRASTRUCTURE.md:Node 3`](file:///home/jallred/Dev_Lab/HomeLabAI/docs/LAB_INFRASTRUCTURE.md#L30-L55)
**Rationale:** Eliminates isolated script-level wake hacks and artificial sleep gates (such as the 6-second watchdog settle pause) by embedding Wake-on-LAN directly into the native query ingress lifecycle. In `step_pre_triage` (Stage 1), the engine fires an unacknowledged UDP broadcast Magic Packet to Apple Silicon (Node 3 / M5 Air) with a 30s rate-limiting throttle (`< 1ms` dispatch). Adheres strictly to the asynchronous, non-blocking invariant: turn execution does not wait for wake confirmation. While pre-triage (CLaRa-DNA vector search), speculative triage relay (Kender vs Local vLLM), and RAG retrieval execute across local and remote silicon, M5 Air completes macOS Dark Wake concurrently in the background. Downstream reasoning stages (Step 5 Deep Thought synthesis and Step 7 MLX Judge) opportunistically utilize the awakened silicon if ready, while the fast dual-check gate (`SOCKET_TIMEOUT_S = 0.2`) guarantees instantaneous fallback with zero added latency if M5 Air remains asleep.


### [FEAT-689] Single-Source Dirty-Lab State & Passive-Commit Reconciliation
**Sprint:** Sprint 116.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/infra/lab_dirty_state.py`  
**Tags:** `[FEAT-524]`, `[FEAT-537]`, `[BKM-024]`, `[INS-047]`, `[LAB-119]`  
**Pointers:**
- **Canonical Helper:** [`HomeLabAI/src/infra/lab_dirty_state.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/infra/lab_dirty_state.py)
- **Git Reset Hook:** [`HomeLabAI/src/infra/git_reset_hook.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/infra/git_reset_hook.py)
- **Round Table Gate:** [`HomeLabAI/src/infra/probe_round_table_accountability.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/infra/probe_round_table_accountability.py)
- **Live Pytest Gate:** [`HomeLabAI/src/tests/conftest.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/tests/conftest.py)
**Rationale:** Eliminates criteria drift across four separate dirty-lab evaluators by consolidating file classification and commit-drift evaluation into `lab_dirty_state.py`. Pure passive documentation/asset commits (`.md`, `.txt`, `.log`, `.html`, `.css`, `.svg`, images) fast-forward `boot_commit` cleanly without triggering false `DEGRADED (8/9)` bytecode failures, while all active code AND `config/*.json` mutations remain 100% hard-gated under `[BKM-024]`.

### [FEAT-690] Two-Way Engine Liveness Probe & Watchdog Truth Gate
**Sprint:** Sprint 116.0 | **Status:** ACTIVE | **Code:** `HomeLabAI/src/v5/ignition/manager.py:main_loop`, `HomeLabAI/src/infra/standalone_accountability_watchdog.py:check_foyer_and_vram`  
**Tags:** `[FEAT-035]`, `[FEAT-125]`, `[FEAT-619]`, `[BKM-024]`, `[INS-010]`  
**Pointers:**
- **Ignition Liveness Loop:** [`HomeLabAI/src/v5/ignition/manager.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/v5/ignition/manager.py)
- **Accountability Watchdog:** [`HomeLabAI/src/infra/standalone_accountability_watchdog.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/infra/standalone_accountability_watchdog.py)
**Rationale:** Closes the "Green-Lie Engine Blind Spot" where `IgnitionManager` never re-probed `:8088` after latching `OPERATIONAL` and the watchdog blindly trusted cached `engine_up: true`. Adds an `asyncio.Lock`-guarded, 3-miss (90s) debounced `:8088/v1/models` + cmdline-verified PID probe inside `main_loop()` (avoiding the Sprint 110 flapping-preemption trap) and an independent debounced `:8088` truth probe in the morning watchdog.

### [FEAT-691] Format-Bleed Canary & Post-Delivery Reverse-Delta Wire-Truth Gate
**Sprint:** Sprint 116.0 (Phase 2) | **Status:** ACTIVE | **Code:** `HomeLabAI/src/logic/cognitive_hub.py` (`check_format_bleed_and_reverse_delta`, per-call `stream_id` buffer isolation; commit `f9e95f8`) & `HomeLabAI/src/infra/probe_round_table_accountability.py`  
**Tags:** `[FEAT-608]`, `[FEAT-619]`, `[FEAT-667]`, `[BKM-024]`, `[BKM-066]`, `[INS-047]`  
**Pointers:**
- **Active Sprint Plan:** [`Portfolio_Dev/docs/sprints/active/SPRINT_PLAN_SPR_116_0.md`](file:///home/jallred/Dev_Lab/Portfolio_Dev/docs/sprints/active/SPRINT_PLAN_SPR_116_0.md)
- **Cognitive Hub Buffers & Canary:** [`HomeLabAI/src/logic/cognitive_hub.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/logic/cognitive_hub.py)
- **Morning Accountability Probe:** [`HomeLabAI/src/infra/probe_round_table_accountability.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/infra/probe_round_table_accountability.py)
- **Unit Tests:** [`HomeLabAI/src/tests/test_format_bleed_canary.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/tests/test_format_bleed_canary.py)
**Rationale:** Prevents "Green-Lie Wire Corruption" under parallel inference (`--parallel >= 2`) by combining two structural defenses: (1) generic per-call `stream_id` session buffer isolation across every waterfall/Round Table stage (eliminating cross-stage token interleaving when two concurrent calls target the same persona/node), and (2) an asynchronous, zero-latency-impact **Post-Delivery Reverse-Delta Check & Format-Bleed Canary** that compares the exact text evaluated by the Sovereign Judge against the final delivered/persisted wire text (`journal_ledger.jsonl` / WebSocket `chat_response`) and flags structural leakage (embedded JSON critic payloads, raw XML/tool tags, or Judge-vs-wire text divergence) as a hard accountability failure rather than a silent `0.95 PASS`.


### [FEAT-692] Multi-Node Additive Tri-Triage Union & Edge-Case Multi-Axis Composition
**Sprint:** Sprint 117.0 (Phases 1–3) | **Status:** ACTIVE | **Code:** `HomeLabAI/src/logic/speculative_triage.py`, `HomeLabAI/src/logic/cognitive_hub.py`, `HomeLabAI/src/logic/traversal_dispatcher.py`, `HomeLabAI/config/infrastructure.json`  
**Tags:** `[FEAT-586]`, `[FEAT-584]`, `[VIBE-020]`, `[BKM-103]`, `[BKM-015]`, `[BKM-068]`  
**Pointers:**
- **Active Sprint Plan:** [`Portfolio_Dev/docs/sprints/active/SPRINT_PLAN_SPR_117_0.md`](file:///home/jallred/Dev_Lab/Portfolio_Dev/docs/sprints/active/SPRINT_PLAN_SPR_117_0.md)
- **Tri-Triage Relay & Merger:** [`HomeLabAI/src/logic/speculative_triage.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/logic/speculative_triage.py)
- **Downstream Multi-Axis Consumers:** [`HomeLabAI/src/logic/cognitive_hub.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/logic/cognitive_hub.py), [`HomeLabAI/src/logic/traversal_dispatcher.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/logic/traversal_dispatcher.py)
- **Declarative Config (`chicken bit`):** [`HomeLabAI/config/infrastructure.json`](file:///home/jallred/Dev_Lab/HomeLabAI/config/infrastructure.json)
- **Unit Tests:** [`HomeLabAI/src/tests/test_triage_additive_union.py`](file:///home/jallred/Dev_Lab/HomeLabAI/src/tests/test_triage_additive_union.py)
**Rationale:** Stage 2 triage shapes every downstream retrieval, telemetry hook, and persona cue, yet single-node racing discards complementary perspectives on boundary prompts and stalls if it waits for cold silicon. `[FEAT-692]` dispatches all reachable triage seats (`LOCAL :8088`, `KENDER :11435`, `M5_AIR :8002`) simultaneously at `t = 0` with zero artificial launch-delay skew, opens a single configurable `grace_window_ms` after the first valid vote, and merges all arrivals via `merge_triage_candidates()` (`deep_thought > kender > vllm` tie-break authority). Unanimous votes collapse cleanly to single-element `vibes`/`domains` with zero overhead, while genuine boundary/edge primers compose deduplicated `vibes`, `domains`, and `target_domains` so hybrid turns (e.g., live GPU telemetry + historical archive comparison) trigger all relevant downstream grounding hooks for Brain's Stage 1 Gatekeeper. Controlled by a declarative chicken bit (`triage_additive_union.enabled` + `tri_triage` + `grace_window_ms`) while leaving Stage 5 Deep Thought synthesis strictly pinned to sovereign `M5_AIR` → `KENDER` → `localhost` precedence (`BKM-103 §4`).
