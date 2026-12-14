// Copyright 2025-2026 Jason Allred
// SPDX-License-Identifier: Apache-2.0
/**
 * Federated Silicon Benchmarks & Round Table Delta-T Engine
 * [FEAT-525] Multi-Seat Hardware Dashboard, ROI & Cumulative Stage Delta-T Telemetry
 */

let cachedData = null;
let cachedDeltas = null;

// ==============================================================================
// 0. CANONICAL SEAT DISPLAY REGISTRY (DYNAMICALLY HYDRATED FROM benchmarks_cache.json)
// Translates historical log/artifact seat strings at display time without mutating logs.
// ==============================================================================
const SEAT_CANONICAL = {
    m5_air:      { full: 'Apple M5 Air',     short: 'Apple M5 Air',     color: '#bc8cff', legacyPoint: 'rgba(188, 140, 255, 0.24)', legacyRay: 'rgba(188, 140, 255, 0.65)' },
    kender_4090: { full: 'Windows 4090RTX',  short: 'Windows 4090RTX',  color: '#58a6ff' },
    z87_2080ti:  { full: 'Linux Hybrid GPU', short: 'Hybrid',           color: '#3fb950', legacyPoint: 'rgba(63, 185, 80, 0.20)',   legacyRay: 'rgba(63, 185, 80, 0.55)' },
    cloud_swarm: { full: 'Opencode Cloud',   short: 'Opencode Cloud',   color: '#f778ba' }
};

function resolveSeatKey(raw) {
    const s = String(raw || '').trim().toLowerCase();
    if (!s) return null;
    if (s === 'm5_air' || s.includes('m5') || s.includes('omlx')) return 'm5_air';
    if (s === 'kender_4090' || s.includes('4090') || s.includes('kender')) return 'kender_4090';
    if (s === 'z87_2080ti' || s.includes('hybrid') || s.includes('2080') || s.includes('b580') || s.includes('dual-pool')) return 'z87_2080ti';
    if (s === 'cloud_swarm' || s.includes('cloud') || s.includes('oracle') || s.includes('openrouter') || s.includes('opencode')) return 'cloud_swarm';
    return null;
}

function hydrateSeatNamesFromCache(results) {
    (Array.isArray(results) ? results : []).forEach(r => {
        const key = resolveSeatKey(r.seat_id || r.display_name);
        if (key && SEAT_CANONICAL[key] && r.display_name) {
            const clean = String(r.display_name).split(' (')[0].trim();
            if (clean) SEAT_CANONICAL[key].full = clean;
        }
    });
    // Sync dynamic legend labels in DOM if tagged with data-seat-key
    document.querySelectorAll('[data-seat-key]').forEach(el => {
        const key = el.getAttribute('data-seat-key');
        const suffix = el.getAttribute('data-seat-suffix') || '';
        const mode = el.getAttribute('data-seat-mode') || 'full';
        if (SEAT_CANONICAL[key]) {
            const base = (mode === 'short') ? SEAT_CANONICAL[key].short : SEAT_CANONICAL[key].full;
            el.textContent = suffix ? `${base} ${suffix}` : base;
        }
    });
}

function translateSeatName(raw, opts) {
    const o = opts || {};
    const key = resolveSeatKey(raw);
    if (!key || !SEAT_CANONICAL[key]) return raw || 'Unknown';
    const base = o.short ? SEAT_CANONICAL[key].short : SEAT_CANONICAL[key].full;
    return o.legacy ? `${base} Legacy` : base;
}

function colorForSeat(raw) {
    const key = resolveSeatKey(raw);
    return (key && SEAT_CANONICAL[key]) ? SEAT_CANONICAL[key].color : '#8b949e';
}

// ==============================================================================
// 1. HARDWARE & ROI BENCHMARKS LOADER
// ==============================================================================
async function loadBenchmarks() {
    try {
        const resp = await fetch('benchmarks_cache.json?t=' + Date.now());
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        cachedData = await resp.json();
        
        renderAll(cachedData.results || []);
        await loadLiveUsageStream();
        await loadCumulativeTelemetry();
    } catch (e) {
        console.warn("[Benchmarks] Telemetry cache unreachable:", e);
        renderAll([]);
        await loadLiveUsageStream();
        await loadCumulativeTelemetry();
    }
        await initDeltaTView();
        await loadDelegationRuns();
    }

function renderAll(results) {
    hydrateSeatNamesFromCache(results);
    renderSeatCards(results);
    renderBars(results);
}

function renderSeatCards(results) {
    const container = document.getElementById('seat-cards-container');
    if (!container) return;
    
    let html = '';
    results.forEach(r => {
        const isOnline = r.status === 'online';
        const statusClass = isOnline ? 'status-online' : 'status-offline';
        const statusText = isOnline ? 'ONLINE' : 'OFFLINE / SLEEP';
        const modelText = (r.model !== null && r.model !== undefined) ? r.model : '--';
        const ctxText = (r.context_window && r.context_window !== 'null') ? r.context_window : '--';
        const tpText = (typeof r.throughput === 'number' && isOnline) ? r.throughput.toFixed(1) + ' tok/s' : '--';
        const ttftText = (typeof r.warm_ttft_ms === 'number' && isOnline) ? r.warm_ttft_ms.toFixed(0) + ' ms' : '--';
        const nameClean = r.display_name.split(' (')[0];
        const powerText = (r.power_watts !== null && r.power_watts !== undefined) ? r.power_watts.toFixed(0) + 'W' : 'N/A (Cloud Hosted)';
        html += `
            <div class="seat-card">
                <div class="seat-header">
                    <div>
                        <h3 class="seat-title">${nameClean}</h3>
                        <div class="seat-subtitle">${r.architecture}</div>
                    </div>
                    <span class="status-badge ${statusClass}">${statusText}</span>
                </div>
                <div class="seat-stat">
                    <span class="stat-label">Resident Model:</span>
                    <span class="stat-value" style="color:#58a6ff;">${modelText}</span>
                </div>
                <div class="seat-stat">
                    <span class="stat-label">Context Window:</span>
                    <span class="stat-value" style="color:#d2a8ff;">${ctxText}</span>
                </div>
                <div class="seat-stat">
                    <span class="stat-label">Target Role:</span>
                    <span class="stat-value">${r.role}</span>
                </div>
                <div class="seat-stat">
                    <span class="stat-label">Throughput:</span>
                    <span class="stat-value" style="color:#3fb950;">${tpText}</span>
                </div>
                <div class="seat-stat">
                    <span class="stat-label">Warm TTFT:</span>
                    <span class="stat-value">${ttftText}</span>
                </div>
                <div class="seat-stat">
                    <span class="stat-label">Power Draw:</span>
                    <span class="stat-value" style="color:#e3b341;">${powerText}</span>
                </div>
            </div>
        `;
    });
    container.innerHTML = html;
}

function renderBars(results) {
    const throughputContainer = document.getElementById('throughput-bars');
    const ttftContainer = document.getElementById('ttft-bars');
    const tokensJouleContainer = document.getElementById('tokens-joule-bars');
    const roiMultipliersContainer = document.getElementById('roi-multipliers-bars');
    const reasoningContainer = document.getElementById('reasoning-bars');

    const maxThroughput = Math.max(...results.map(r => r.throughput), 50);
    const maxTtft = Math.max(...results.map(r => r.warm_ttft_ms), 1500);
    const validTokensJoule = results.map(r => r.tokens_per_joule).filter(v => v !== null && v !== undefined);
    const maxTokJoule = validTokensJoule.length > 0 ? Math.max(...validTokensJoule, 1.0) : 1.0;

    // 1. Throughput Bars
    if (throughputContainer) {
        let tpHtml = '';
        results.forEach(r => {
            const pct = (r.throughput / maxThroughput) * 100;
            tpHtml += `
                <div class="bar-row">
                    <div class="bar-label">${r.display_name.split(' (')[0]}</div>
                    <div class="bar-wrapper">
                        <div class="bar-fill" style="width:${pct}%; background:#3fb950;"></div>
                    </div>
                    <div class="bar-value">${r.throughput.toFixed(1)} tok/s</div>
                </div>
            `;
        });
        throughputContainer.innerHTML = tpHtml;
    }

    // 2. TTFT Bars
    if (ttftContainer) {
        let ttftHtml = '';
        results.forEach(r => {
            const pct = (r.warm_ttft_ms / maxTtft) * 100;
            ttftHtml += `
                <div class="bar-row">
                    <div class="bar-label">${r.display_name.split(' (')[0]}</div>
                    <div class="bar-wrapper">
                        <div class="bar-fill" style="width:${pct}%; background:#58a6ff;"></div>
                    </div>
                    <div class="bar-value">${r.warm_ttft_ms.toFixed(0)} ms</div>
                </div>
            `;
        });
        ttftContainer.innerHTML = ttftHtml;
    }

    // 3. Tokens per Joule Bars
    if (tokensJouleContainer) {
        let tjHtml = '';
        results.forEach(r => {
            const isCloud = (r.power_watts === null || r.tokens_per_joule === null);
            const tjVal = isCloud ? 'N/A (Offloaded)' : r.tokens_per_joule.toFixed(3) + ' Tok/J';
            const pct = (!isCloud && r.tokens_per_joule > 0) ? (r.tokens_per_joule / maxTokJoule) * 100 : 2;
            const color = isCloud ? '#30363d' : (r.tokens_per_joule >= 0.7 ? '#3fb950' : (r.tokens_per_joule >= 0.3 ? '#58a6ff' : '#e3b341'));
            tjHtml += `
                <div class="bar-row">
                    <div class="bar-label">${r.display_name.split(' (')[0]}</div>
                    <div class="bar-wrapper">
                        <div class="bar-fill" style="width:${pct}%; background:${color};"></div>
                    </div>
                    <div class="bar-value">${tjVal}</div>
                </div>
            `;
        });
        tokensJouleContainer.innerHTML = tjHtml;
    }

    // 4. ROI Multipliers Bars
    if (roiMultipliersContainer) {
        const validMultipliers = results.map(r => r.cloud_multiplier).filter(m => m !== null && m !== undefined);
        const maxMultiplier = validMultipliers.length > 0 ? Math.max(...validMultipliers, 10.0) : 10.0;

        let roiHtml = '';
        results.forEach(r => {
            const isCloud = (r.electricity_cost_per_1m === null);
            const costVal = isCloud ? 'Cloud Baseline ($3.00)' : '$' + r.electricity_cost_per_1m.toFixed(4) + ' (' + r.cloud_multiplier + 'x)';
            const multiplier = isCloud ? 1.0 : (r.cloud_multiplier || 1.0);
            const pct = Math.max(3, (multiplier / maxMultiplier) * 100);
            const color = isCloud ? '#30363d' : (multiplier >= 50 ? '#3fb950' : (multiplier >= 25 ? '#58a6ff' : '#e3b341'));
            roiHtml += `
                <div class="bar-row">
                    <div class="bar-label">${r.display_name.split(' (')[0]}</div>
                    <div class="bar-wrapper">
                        <div class="bar-fill" style="width:${pct}%; background:${color};"></div>
                    </div>
                    <div class="bar-value" style="width:200px;">${costVal}</div>
                </div>
            `;
        });
        roiMultipliersContainer.innerHTML = roiHtml;
    }

    // 5. Reasoning CoT Depth Bars
    if (reasoningContainer) {
        let reasoningHtml = '';
        results.forEach(r => {
            const pct = (r.reasoning_token_ratio || 0.1) * 100;
            reasoningHtml += `
                <div class="bar-row">
                    <div class="bar-label">${r.display_name.split(' (')[0]} (${r.model})</div>
                    <div class="bar-wrapper">
                        <div class="bar-fill" style="width:${pct}%; background:#d2a8ff;"></div>
                    </div>
                    <div class="bar-value">${pct.toFixed(0)}% CoT Depth</div>
                </div>
            `;
        });
        reasoningContainer.innerHTML = reasoningHtml;
    }
}

function renderThroughputLiveChart(records) {
    const canvas = document.getElementById('throughput-live-chart');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const width = canvas.width;
    const height = canvas.height;

    // Background reset
    ctx.fillStyle = '#0d1117';
    ctx.fillRect(0, 0, width, height);

    const colorFor = (seat) => colorForSeat(seat);
    const labelFor = (seat) => translateSeatName(seat);

    // [STORY 113.82] Filter valid receipts >= 2026-10-08 timeline clamp
    // [INVARIANT] Anything less than a second is bad data
    const minTimelineFloor = 1791417600; // 2026-10-08 00:00:00 UTC
    const validRecords = (Array.isArray(records) ? records : []).filter(r => {
        const dur = Number(r.duration_seconds);
        const decDur = Number(r.decode_duration_s !== undefined ? r.decode_duration_s : dur);
        const tp = (r.throughput_tok_s !== null && r.throughput_tok_s !== undefined) ? Number(r.throughput_tok_s) : NaN;
        const ts = Number(r.timestamp);
        return isFinite(tp) && tp > 0 && tp <= 120.0 && isFinite(dur) && dur >= 1.0 && isFinite(decDur) && decDur >= 1.0 && isFinite(ts) && ts >= minTimelineFloor;
    });

    if (!validRecords.length) {
        ctx.fillStyle = '#8b949e';
        ctx.font = '12px "JetBrains Mono", monospace';
        ctx.textAlign = 'center';
        ctx.fillText('⚡ No live throughput telemetry recorded yet for this timeline window.', width / 2, height / 2);
        return;
    }

    validRecords.sort((a, b) => Number(a.timestamp) - Number(b.timestamp));

    const bySeat = {};
    validRecords.forEach(r => {
        const seat = r.seat || 'Unknown';
        if (!bySeat[seat]) bySeat[seat] = [];
        bySeat[seat].push(r);
    });
    const seatNames = Object.keys(bySeat);

    const padLeft = 70;
    const padRight = 50;
    const padTop = 40;
    const padBottom = 45;
    const chartW = width - padLeft - padRight;
    const chartH = height - padTop - padBottom;

    const maxVal = Math.max(10, ...validRecords.map(r => Number(r.throughput_tok_s) || 0)) * 1.25;
    const minTime = Math.min(...validRecords.map(r => Number(r.timestamp)));
    const maxTime = Math.max(...validRecords.map(r => Number(r.timestamp)));
    const timeSpan = maxTime - minTime;

    const getX = (ts) => padLeft + (timeSpan > 0 ? ((ts - minTime) / timeSpan) * chartW : chartW / 2);
    const getY = (val) => padTop + chartH - (val / maxVal) * chartH;

    // Horizontal grid + Y labels (tok/s)
    const ySteps = 4;
    ctx.lineWidth = 1;
    for (let i = 0; i <= ySteps; i++) {
        const val = (maxVal / ySteps) * i;
        const y = getY(val);
        ctx.strokeStyle = '#1f242c';
        ctx.beginPath();
        ctx.moveTo(padLeft, y);
        ctx.lineTo(width - padRight, y);
        ctx.stroke();
        ctx.fillStyle = '#8b949e';
        ctx.font = '10px "JetBrains Mono", monospace';
        ctx.textAlign = 'right';
        ctx.fillText(val.toFixed(1), padLeft - 10, y + 3);
    }

    // Universal Timeline X ticks & gridlines (starting 2026-10-08)
    const timeSteps = 5;
    for (let i = 0; i <= timeSteps; i++) {
        const curTs = minTime + (timeSpan > 0 ? (timeSpan * i) / timeSteps : 0);
        const x = padLeft + (i / timeSteps) * chartW;
        ctx.strokeStyle = '#161b22';
        ctx.beginPath();
        ctx.moveTo(x, padTop);
        ctx.lineTo(x, height - padBottom);
        ctx.stroke();

        const d = new Date(curTs * 1000);
        const mo = String(d.getMonth() + 1).padStart(2, '0');
        const da = String(d.getDate()).padStart(2, '0');
        const hr = String(d.getHours()).padStart(2, '0');
        const mi = String(d.getMinutes()).padStart(2, '0');
        const dateLabel = `${mo}/${da} ${hr}:${mi}`;

        ctx.fillStyle = '#8b949e';
        ctx.font = '9px "JetBrains Mono", monospace';
        ctx.textAlign = 'center';
        ctx.fillText(dateLabel, x, height - padBottom + 18);
    }

    // [STORY 113.82] Pure Scatter Plot: dense points rendered as dots without line strokes
    seatNames.forEach(seat => {
        const pts = bySeat[seat];
        const color = colorFor(seat);

        // Scatter points
        pts.forEach(r => {
            const x = getX(Number(r.timestamp));
            const val = Number(r.throughput_tok_s);
            const y = getY(val);
            ctx.fillStyle = color;
            ctx.beginPath();
            ctx.arc(x, y, 3.2, 0, Math.PI * 2);
            ctx.fill();
        });

        // Value badge above the latest point of this seat
        if (pts.length > 0) {
            const lastR = pts[pts.length - 1];
            const x = getX(Number(lastR.timestamp));
            const y = getY(Number(lastR.throughput_tok_s));
            ctx.fillStyle = color;
            ctx.font = 'bold 9px "JetBrains Mono", monospace';
            ctx.textAlign = 'center';
            ctx.fillText(Number(lastR.throughput_tok_s).toFixed(1), x, y - 8);
        }
    });

    ctx.fillStyle = '#8b949e';
    ctx.font = '10px "JetBrains Mono", monospace';
    ctx.textAlign = 'left';
    ctx.fillText('▲ Live Post-Prefill Throughput (tok/s)', padLeft, padTop - 12);
    ctx.textAlign = 'right';
    ctx.fillText('Universal Timeline (Chronological) ►', width - padRight, height - padBottom + 34);
}

function renderDecodeEfficiencyChart(records) {
    const canvas = document.getElementById('decode-efficiency-chart');
    if (!canvas) return;
    if (!canvas.width || canvas.width === 0) canvas.width = 1000;
    if (!canvas.height || canvas.height === 0) canvas.height = 320;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const width = canvas.width;
    const height = canvas.height;

    records = (Array.isArray(records) && records.length > 0) ? records : (window.cachedLiveRecords || []);

    // Reset background
    ctx.fillStyle = '#0d1117';
    ctx.fillRect(0, 0, width, height);

    const normalizeSeatKey = (seat) => resolveSeatKey(seat) || (seat || 'Unknown');
    const colorFor = (seatKey) => (SEAT_CANONICAL[seatKey] ? SEAT_CANONICAL[seatKey].color : '#8b949e');

    // [Option 1A / Story 116.28] Explicit seat-era cutoffs (UTC epoch seconds)
    // Apple M5 Air: 2026-12-05 00:00 PST (2026-12-05T08:00:00Z) separates Bonsai-2 legacy (~3.8 tok/s) from Tess-4.5 MoE (~28-40 tok/s)
    // Linux Hybrid GPU: 2026-11-06 00:00 UTC separates legacy local-unified-base (~14.8 tok/s) from MoE era Qwen3.6/MiniCPM5 (~29 tok/s)
    const ERA_CUTOFFS = {
        m5_air: 1796457600,
        z87_2080ti: 1793923200
    };
    const classifyEra = (seatKey, ts) => {
        const cutoff = ERA_CUTOFFS[seatKey];
        if (!cutoff) return 'current';
        return ts >= cutoff ? 'current' : 'legacy';
    };

    const minTimelineFloor = 1791417600; // 2026-10-08
    // [INVARIANT] Anything less than a second is bad data
    const validPoints = (Array.isArray(records) ? records : []).filter(r => {
        const ts = Number(r.timestamp);
        const tok = Number(r.tokens_generated);
        const dur = Number(r.decode_duration_s !== undefined ? r.decode_duration_s : (r.duration_seconds - (r.ttft_s || 0)));
        return isFinite(ts) && ts >= minTimelineFloor && isFinite(tok) && tok > 5 && isFinite(dur) && dur >= 1.0 && dur <= 60.0;
    });

    if (!validPoints.length) {
        ctx.fillStyle = '#8b949e';
        ctx.font = '12px "JetBrains Mono", monospace';
        ctx.textAlign = 'center';
        ctx.fillText('⚡ No empirical decode receipts available for generation curves.', width / 2, height / 2);
        return;
    }

    const padLeft = 70;
    const padRight = 50;
    const padTop = 35;
    const padBottom = 45;
    const chartW = width - padLeft - padRight;
    const chartH = height - padTop - padBottom;

    // X: Net decode seconds (t_wall - t_TTFT)
    // Y: Output Tokens
    const maxX = 30.0; // clamp view to 30s
    const maxY = 600.0; // clamp view to 600 tokens

    const getX = (dur) => padLeft + (Math.min(dur, maxX) / maxX) * chartW;
    const getY = (tok) => padTop + chartH - (Math.min(tok, maxY) / maxY) * chartH;

    // Horizontal grid & Y labels (Tokens)
    const ySteps = 5;
    for (let i = 0; i <= ySteps; i++) {
        const val = (maxY / ySteps) * i;
        const y = padTop + chartH - (val / maxY) * chartH;
        ctx.strokeStyle = '#1f242c';
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(padLeft, y);
        ctx.lineTo(width - padRight, y);
        ctx.stroke();

        ctx.fillStyle = '#8b949e';
        ctx.font = '10px "JetBrains Mono", monospace';
        ctx.textAlign = 'right';
        ctx.fillText(`${val.toFixed(0)} tok`, padLeft - 10, y + 3);
    }

    // Vertical grid & X labels (Seconds)
    const xSteps = 6;
    for (let i = 0; i <= xSteps; i++) {
        const val = (maxX / xSteps) * i;
        const x = padLeft + (val / maxX) * chartW;
        ctx.strokeStyle = '#161b22';
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(x, padTop);
        ctx.lineTo(x, height - padBottom);
        ctx.stroke();

        ctx.fillStyle = '#8b949e';
        ctx.font = '10px "JetBrains Mono", monospace';
        ctx.textAlign = 'center';
        ctx.fillText(`${val.toFixed(0)}s`, x, height - padBottom + 18);
    }

    // Partition in-window points into legacy vs current buckets and collect per-(seat, era) tok/s ratios
    const legacyPts = [];
    const currentPts = [];
    const ratiosByGroup = {};
    validPoints.forEach(r => {
        const dur = Number(r.decode_duration_s !== undefined ? r.decode_duration_s : (r.duration_seconds - (r.ttft_s || 0)));
        const tok = Number(r.tokens_generated);
        if (dur > maxX || tok > maxY || dur < 1.0) return;
        const seat = normalizeSeatKey(r.seat);
        const era = classifyEra(seat, Number(r.timestamp));
        const pt = { dur, tok, seat, era, rate: tok / dur };
        if (era === 'legacy') legacyPts.push(pt);
        else currentPts.push(pt);
        const key = `${seat}||${era}`;
        if (!ratiosByGroup[key]) ratiosByGroup[key] = [];
        ratiosByGroup[key].push(pt.rate);
    });

    // Layer 1: Plot ghosted legacy points underneath
    legacyPts.forEach(pt => {
        const x = getX(pt.dur);
        const y = getY(pt.tok);
        ctx.fillStyle = (SEAT_CANONICAL[pt.seat] && SEAT_CANONICAL[pt.seat].legacyPoint) || 'rgba(139, 148, 158, 0.20)';
        ctx.beginPath();
        ctx.arc(x, y, 2.5, 0, Math.PI * 2);
        ctx.fill();
    });

    // Layer 2: Plot bright current-era points on top
    currentPts.forEach(pt => {
        const x = getX(pt.dur);
        const y = getY(pt.tok);
        ctx.fillStyle = colorFor(pt.seat);
        ctx.beginPath();
        ctx.arc(x, y, pt.seat === 'm5_air' ? 4.0 : 3.2, 0, Math.PI * 2);
        ctx.fill();
        if (pt.seat === 'm5_air') {
            ctx.strokeStyle = '#0d1117';
            ctx.lineWidth = 1.0;
            ctx.stroke();
        }
    });

    // Layer 3: Empirical Theil-Sen through origin rays (m = median(tok / dur)) per (seat, era)
    const medianOf = (arr) => {
        const s = [...arr].sort((a, b) => a - b);
        const mid = Math.floor(s.length / 2);
        return s.length % 2 ? s[mid] : (s[mid - 1] + s[mid]) / 2;
    };

    const rayConfigs = [];
    Object.keys(ratiosByGroup).forEach(key => {
        const [seat, era] = key.split('||');
        const rates = ratiosByGroup[key];
        if (!rates || rates.length < 3) return;
        if (seat === 'cloud_swarm' && rates.length < 5) return;
        const slope = medianOf(rates);
        const isLegacy = (era === 'legacy');
        const rayName = translateSeatName(seat, { short: true, legacy: isLegacy });
        const tag = isLegacy
            ? `${rayName}: ${slope.toFixed(1)} tok/s`
            : (rates.length < 20
                ? `${rayName}: ${slope.toFixed(1)} tok/s (n=${rates.length}, emerging)`
                : `${rayName}: ${slope.toFixed(1)} tok/s`);
        const endSec = Math.min(maxX, maxY / slope);
        const endTok = slope * endSec;
        rayConfigs.push({
            seat,
            era,
            isLegacy,
            slope,
            color: isLegacy ? ((SEAT_CANONICAL[seat] && SEAT_CANONICAL[seat].legacyRay) || 'rgba(139,148,158,0.5)') : colorFor(seat),
            label: tag,
            endSec,
            endTok,
            endX: getX(endSec),
            endY: getY(endTok)
        });
    });

    // Draw rays (legacy dotted first, current bold dashed on top)
    rayConfigs.sort((a, b) => (a.isLegacy === b.isLegacy ? 0 : (a.isLegacy ? -1 : 1)));
    ctx.save();
    rayConfigs.forEach(ray => {
        ctx.setLineDash(ray.isLegacy ? [2, 4] : [6, 4]);
        ctx.strokeStyle = ray.color;
        ctx.lineWidth = ray.isLegacy ? 1.2 : 1.9;
        ctx.beginPath();
        ctx.moveTo(getX(0), getY(0));
        ctx.lineTo(ray.endX, ray.endY);
        ctx.stroke();
    });
    ctx.restore();

    // Draw ray labels with simple vertical collision avoidance
    ctx.font = 'bold 9.5px "JetBrains Mono", monospace';
    const labelPlacements = rayConfigs.map(ray => {
        const textW = ctx.measureText(ray.label).width;
        const clampedX = Math.max(padLeft + 6, Math.min(width - padRight - textW - 4, ray.endX - textW / 2));
        const rawY = Math.max(padTop + 11, Math.min(height - padBottom - 6, ray.endY - 6));
        return { ...ray, labelX: clampedX, labelY: rawY, textW };
    }).sort((a, b) => a.labelY - b.labelY);

    for (let i = 1; i < labelPlacements.length; i++) {
        const prev = labelPlacements[i - 1];
        const cur = labelPlacements[i];
        const horizOverlap = !(cur.labelX + cur.textW + 6 < prev.labelX || prev.labelX + prev.textW + 6 < cur.labelX);
        if (horizOverlap && (cur.labelY - prev.labelY) < 13) {
            cur.labelY = Math.min(height - padBottom - 6, prev.labelY + 13);
        }
    }

    labelPlacements.forEach(lp => {
        ctx.fillStyle = 'rgba(13, 17, 23, 0.78)';
        ctx.fillRect(lp.labelX - 3, lp.labelY - 9, lp.textW + 6, 12);
        ctx.fillStyle = lp.color;
        ctx.textAlign = 'left';
        ctx.fillText(lp.label, lp.labelX, lp.labelY);
    });

    // Axis titles
    ctx.fillStyle = '#8b949e';
    ctx.font = '10px "JetBrains Mono", monospace';
    ctx.textAlign = 'left';
    ctx.fillText('▲ Output Tokens (count)', padLeft, padTop - 12);
    ctx.textAlign = 'right';
    ctx.fillText('Net Decode Duration (t_wall - t_TTFT) [seconds] ►', width - padRight, height - padBottom + 34);
}

async function loadLiveUsageStream() {
    const container = document.getElementById('live-usage-container');
    if (!container) return;

    try {
        const resp = await fetch('data/live_usage_stream.jsonl?t=' + Date.now());
        if (!resp.ok) {
            container.innerHTML = '<div style="font-family:monospace; font-size:0.75rem; color:#8b949e;">Live usage stream initialized. Awaiting workload dispatches...</div>';
            return;
        }
        const text = await resp.text();
        const lines = text.trim().split('\n').filter(l => l.trim().length > 0);
        if (lines.length === 0) {
            container.innerHTML = '<div style="font-family:monospace; font-size:0.75rem; color:#8b949e;">Live usage stream initialized. Awaiting workload dispatches...</div>';
            return;
        }

        const allRecords = lines.map(l => {
            try { return JSON.parse(l); } catch(e) { return null; }
        }).filter(r => r !== null && Number(r.duration_seconds) >= 1.0);
        window.cachedLiveRecords = allRecords;
        renderThroughputLiveChart(allRecords);
        renderDecodeEfficiencyChart(allRecords);

        const records = [...allRecords].reverse();
        let tableHtml = '<div style="overflow-x:auto;"><table class="live-stream-table" style="margin:0;"><thead><tr><th style="background:#0d1117;">Timestamp</th><th style="background:#0d1117;">Tier</th><th style="background:#0d1117;">Seat</th><th style="background:#0d1117;">Task / Story</th><th style="background:#0d1117;">Model</th><th style="background:#0d1117; text-align:right;">Output Tokens</th><th style="background:#0d1117; text-align:right;">Duration</th><th style="background:#0d1117; text-align:right;">Throughput</th></tr></thead><tbody>';
        records.forEach(r => {
            const timeStr = r.date_str ? r.date_str : (r.timestamp ? new Date(r.timestamp * 1000).toLocaleString() : 'N/A');
            const isLocal = (r.tier === 'sovereign_local') || (r.seat && !r.seat.includes('Cloud') && r.provider !== 'openrouter');
            const tierBadge = isLocal 
                ? '<span style="display:inline-block; padding:2px 6px; font-size:0.68rem; font-weight:700; border-radius:4px; background:#1b4728; color:#3fb950; border:1px solid #238636;">LOCAL</span>'
                : '<span style="display:inline-block; padding:2px 6px; font-size:0.68rem; font-weight:700; border-radius:4px; background:#382714; color:#f78166; border:1px solid #bd561d;">CLOUD</span>';
            const rawSeat = r.seat || (r.provider === 'openrouter' ? 'cloud_swarm' : ((r.provider || '').includes('m5') ? 'm5_air' : 'kender_4090'));
            const seatBadge = translateSeatName(rawSeat);
            const hasValidTp = (r.throughput_tok_s !== null && r.throughput_tok_s !== undefined && isFinite(Number(r.throughput_tok_s)) && Number(r.throughput_tok_s) > 0);
            const tpDisplay = hasValidTp
                ? `<span style="font-weight:700; color:#3fb950;">${Number(r.throughput_tok_s).toFixed(1)} tok/s</span>`
                : '<span style="color:#8b949e; font-weight:400;">— (N/A)</span>';
            tableHtml += '<tr>' +
                '<td style="color:#8b949e;">' + timeStr + '</td>' +
                '<td>' + tierBadge + '</td>' +
                '<td style="font-weight:700; color:#58a6ff;">' + seatBadge + '</td>' +
                '<td style="max-width:250px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">' + (r.task_title || r.source) + '</td>' +
                '<td style="color:#d2a8ff;">' + r.model + '</td>' +
                '<td style="text-align:right;">' + r.tokens_generated + '</td>' +
                '<td style="text-align:right;">' + r.duration_seconds + 's</td>' +
                '<td style="text-align:right;">' + tpDisplay + '</td>' +
            '</tr>';
        });
        tableHtml += '</tbody></table></div>';
        container.innerHTML = tableHtml;
    } catch (e) {
        container.innerHTML = '<div style="font-family:monospace; font-size:0.75rem; color:#8b949e;">Live usage stream initialized. Awaiting workload dispatches...</div>';
    }
}

async function loadCumulativeTelemetry() {
    try {
        const resp = await fetch('data/cumulative_tokens.json?t=' + Date.now());
        if (!resp.ok) return;
        const data = await resp.json();

        const tokensEl = document.getElementById('realizedTokensVal');
        const apiEl = document.getElementById('realizedApiCostVal');
        const powerEl = document.getElementById('realizedPowerCostVal');
        const savingsEl = document.getElementById('realizedSavingsVal');
        const pctEl = document.getElementById('realizedPctVal');
        const syncEl = document.getElementById('realized-sync-time');

        if (tokensEl) {
            const toks = data.lifetime_tokens_generated || 0;
            tokensEl.textContent = toks >= 1000000 ? (toks / 1000000).toFixed(2) + ' MTok' : toks.toLocaleString() + ' tok';
        }
        if (apiEl) apiEl.textContent = '$' + (data.commercial_api_cost_usd || 0).toFixed(2);
        if (powerEl) powerEl.textContent = '$' + (data.actual_electricity_cost_usd || 0).toFixed(4);
        if (savingsEl) savingsEl.textContent = '$' + (data.net_dollars_saved_usd || 0).toFixed(2);
        if (pctEl) pctEl.textContent = (data.percent_saved || 100.0).toFixed(1) + '% Reduction';
        if (syncEl && data.last_updated) syncEl.textContent = 'Last Activity: ' + data.last_updated;
    } catch (e) {
        console.error(e);
    }
}

// ==============================================================================
// SHARED EXPANDABLE DRAWER HELPER [STORY 102.22]
// ==============================================================================
// Standardizes the <details class="feature-details"> boilerplate shared by the
// blackboard ledger turn drawers and the batch scans ledger drawer.
// options: { id: string, open: boolean, summaryHtml: string, contentHtml: string }
function createExpandableDrawer(options) {
    const details = document.createElement('details');
    details.className = 'feature-details';
    if (options.id) details.id = options.id;
    if (options.open) details.setAttribute('open', '');
    details.innerHTML = `
        <summary${options.summaryStyle ? ` ${options.summaryStyle}` : ''}>
            ${options.summaryHtml}
        </summary>
        <div class="details-content" style="${options.contentBorder || ''}">
            ${options.contentHtml}
        </div>
    `;
    return details;
}

// ==============================================================================
// 2. ROUND TABLE DELTA-T & BLACKBOARD LEDGER ENGINE [FEAT-525]
// ==============================================================================
async function loadDeltaTData() {
    if (cachedDeltas) return cachedDeltas;
    try {
        const resp = await fetch('data/round_table_deltas.json?t=' + Date.now());
        if (resp.ok) {
            cachedDeltas = await resp.json();
            return cachedDeltas;
        }
    } catch (e) {
        console.warn("[Delta-T] Telemetry ledger fetch failed:", e);
    }
    cachedDeltas = [];
    return cachedDeltas;
}

function renderDeltaTChart(data) {
    const canvas = document.getElementById('delta-t-chart');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const width = canvas.width;
    const height = canvas.height;

    // Background reset
    ctx.fillStyle = '#0d1117';
    ctx.fillRect(0, 0, width, height);

    if (!data || data.length === 0) {
        ctx.fillStyle = '#8b949e';
        ctx.font = '12px "JetBrains Mono", monospace';
        ctx.textAlign = 'center';
        ctx.fillText('⚡ No live Round Table telemetry turns recorded yet. Run live deliberation to stream data.', width / 2, height / 2);
        return;
    }

    const padLeft = 70;
    const padRight = 50;
    const padTop = 40;
    const padBottom = 55;
    const chartW = width - padLeft - padRight;
    const chartH = height - padTop - padBottom;

    // Log10 Y-axis scaling so normal runs (10s-200s) stay readable alongside 1000s+ outlier spikes
    const rawMax = Math.max(10, ...data.map(d => d.total_elapsed_s || d.total_s || (d.checkpoints_elapsed_s && d.checkpoints_elapsed_s.pinky_judgment) || (d.cumulative && d.cumulative.pinky_judgment) || 1.0));
    const minVal = 0.5;
    const minLog = Math.log10(minVal);
    // Pick a clean log ceiling (1x, 2x, or 5x power of 10 above rawMax * 1.15)
    const targetMax = rawMax * 1.15;
    const maxExp = Math.floor(Math.log10(targetMax));
    const maxBase = Math.pow(10, maxExp);
    const maxVal = (targetMax <= maxBase) ? maxBase : (targetMax <= 2 * maxBase ? 2 * maxBase : (targetMax <= 5 * maxBase ? 5 * maxBase : 10 * maxBase));
    const maxLog = Math.log10(maxVal);

    const getY = (val) => {
        const clamped = Math.max(minVal, Number(val) || minVal);
        const frac = (Math.log10(clamped) - minLog) / (maxLog - minLog);
        return padTop + chartH - Math.max(0, Math.min(1, frac)) * chartH;
    };

    // Build clean logarithmic tick marks (0.5, 1, 5, 10, 50, 100, 500, 1000, ... up to maxVal)
    const yTicks = [minVal];
    for (let exp = 0; exp <= maxExp + 1; exp++) {
        const p = Math.pow(10, exp);
        if (p > minVal && p <= maxVal) yTicks.push(p);
        if (5 * p > minVal && 5 * p < maxVal) yTicks.push(5 * p);
    }
    if (yTicks[yTicks.length - 1] !== maxVal) yTicks.push(maxVal);

    // Horizontal grid lines (Logarithmic time in seconds)
    ctx.lineWidth = 1;
    yTicks.forEach(val => {
        const y = getY(val);
        const isDecade = Number.isInteger(Math.log10(val));
        ctx.strokeStyle = isDecade ? '#2b333e' : '#181d24';
        ctx.beginPath();
        ctx.moveTo(padLeft, y);
        ctx.lineTo(width - padRight, y);
        ctx.stroke();

        ctx.fillStyle = isDecade ? '#c9d1d9' : '#6e7681';
        ctx.font = '10px "JetBrains Mono", monospace';
        ctx.textAlign = 'right';
        const lbl = val >= 1 ? `${val}s` : `${val.toFixed(1)}s`;
        ctx.fillText(lbl, padLeft - 10, y + 3);
    });

    const series = [
        { key: 'triage', name: 'Δt1: Triage (Windows 4090RTX)', color: '#58a6ff' },
        { key: 'pinky_stance', name: 'Δt2: Brain Gatekeeper (Moat RAG)', color: '#f778ba' },
        { key: 'brain_arch', name: 'Δt3: Deep Thought (Synthesis)', color: '#f85149' },
        { key: 'oracle', name: 'Δt4: Pinky Voice (Delivery Pop)', color: '#bc8cff' },
        { key: 'pinky_judgment', name: 'Δt5: Sovereign Critic (Entailment Audit)', color: '#3fb950' }
    ];

    const numTurns = data.length;
    const getX = (idx) => padLeft + (numTurns > 1 ? (idx / (numTurns - 1)) * chartW : chartW / 2);

    // Adaptive X-axis turn tick thinning so labels never collide
    const maxTurnChars = Math.max(2, ...data.map(t => String(t.turn || '').length));
    const minTurnTickPx = Math.max(34, maxTurnChars * 8 + 14);
    const turnTickStep = Math.max(1, Math.ceil((numTurns * minTurnTickPx) / chartW));
    const badgeStep = Math.max(1, Math.ceil((numTurns * 56) / chartW));

    // Vertical turn grid lines & Turn labels
    data.forEach((turnData, idx) => {
        const x = getX(idx);
        const isLast = (idx === numTurns - 1);
        const isFirst = (idx === 0);
        const showLabel = isFirst || isLast || (idx % turnTickStep === 0 && (numTurns - 1 - idx) >= Math.ceil(turnTickStep / 2));

        ctx.strokeStyle = showLabel ? '#1f2633' : '#141922';
        ctx.beginPath();
        ctx.moveTo(x, padTop);
        ctx.lineTo(x, padTop + chartH);
        ctx.stroke();

        if (showLabel) {
            // X-axis label (Turn Integer)
            ctx.fillStyle = '#c9d1d9';
            ctx.font = '11px "JetBrains Mono", monospace';
            ctx.textAlign = 'center';
            ctx.fillText(turnData.turn, x, height - padBottom + 18);
        }
    });

    // Draw Monotonic Elapsed Lines from top (Judgment) down to bottom (Triage)
    series.slice().reverse().forEach(s => {
        ctx.strokeStyle = s.color;
        ctx.lineWidth = 2.5;
        ctx.beginPath();

        data.forEach((d, idx) => {
            const x = getX(idx);
            const checkpoints = d.checkpoints_elapsed_s || d.cumulative || {};
            const val = checkpoints[s.key] || 0;
            const y = getY(val);
            if (idx === 0) ctx.moveTo(x, y);
            else ctx.lineTo(x, y);
        });
        ctx.stroke();

        // Plot points & badges
        data.forEach((d, idx) => {
            const x = getX(idx);
            const checkpoints = d.checkpoints_elapsed_s || d.cumulative || {};
            const val = checkpoints[s.key] || 0;
            const y = getY(val);

            ctx.fillStyle = s.color;
            ctx.beginPath();
            ctx.arc(x, y, 4.5, 0, Math.PI * 2);
            ctx.fill();

            ctx.strokeStyle = '#0d1117';
            ctx.lineWidth = 1.5;
            ctx.stroke();

            // Total elapsed duration badge at Judgment level (always show newest & outlier spikes, thin crowded neighbors)
            if (s.key === 'pinky_judgment') {
                const totalElapsed = d.total_elapsed_s || d.total_s || val;
                const isSpike = totalElapsed >= 300;
                const isLast = (idx === numTurns - 1);
                const showBadge = isLast || isSpike || (idx % badgeStep === 0 && (numTurns - 1 - idx) >= Math.ceil(badgeStep / 2));
                if (showBadge) {
                    ctx.fillStyle = isSpike ? '#f0883e' : '#3fb950';
                    ctx.font = 'bold 10px "JetBrains Mono", monospace';
                    ctx.textAlign = 'center';
                    const txt = totalElapsed >= 100 ? `${totalElapsed.toFixed(0)}s` : `${totalElapsed.toFixed(1)}s`;
                    ctx.fillText(txt, x, y - 9);
                }
            }
        });
    });

    // Axis titles
    ctx.fillStyle = '#8b949e';
    ctx.font = '10px "JetBrains Mono", monospace';
    ctx.textAlign = 'left';
    ctx.fillText('▲ Live Elapsed Time (s, log scale)', padLeft, padTop - 12);
    ctx.textAlign = 'right';
    ctx.fillText('Turn Sequence (Chronological) ►', width - padRight, height - padBottom + 45);
}

function renderSwarmTokenChart(runs) {
    window._lastDelegationRuns = runs;
    const canvas = document.getElementById('swarm-token-chart');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;
    const width = canvas.width;
    const height = canvas.height;
    ctx.fillStyle = '#0d1117';
    ctx.fillRect(0, 0, width, height);
    const classify = (r) => {
        const mode = String(r.mode || '').toLowerCase();
        const tier = String(r.tier || '').toUpperCase();
        if (mode === 'local' || tier.includes('LOCAL')) return 'local';
        if (mode === 'agy' || tier.includes('AGY') || tier.includes('PRIMARY')) return 'agy';
        if (mode === 'cloud' || mode === 'oracle' || tier.includes('CLOUD') || tier.includes('ORACLE') || tier.includes('HYBRID')) return 'cloud_oracle';
        return null;
    };
    const agg = {};
    const newSprint = (s) => (agg[s] = { local: { cert: 0, esc: 0 }, agy: { cert: 0, esc: 0 }, cloud_oracle: { cert: 0, esc: 0 } });
    (Array.isArray(runs) ? runs : []).forEach(r => {
        const rawS = (r.sprint && String(r.sprint).trim()) ? String(r.sprint).trim() : '';
        const cleanS = rawS.replace(/^SPR_/i, '').trim();
        if (!cleanS || !/^\d+$/.test(cleanS) || Number(cleanS) < 10) return;
        const tierKey = classify(r);
        if (!tierKey) return;
        const state = classifySwarmStatus(r);
        if (state === 'ABORTED') return;
        const tok = Number((r.tokens && r.tokens.total) || 0);
        if (!agg[cleanS]) newSprint(cleanS);
        if (state === 'CERTIFIED') agg[cleanS][tierKey].cert += tok;
        else agg[cleanS][tierKey].esc += tok;
    });
    const sprints = Object.keys(agg).sort((a, b) => Number(a) - Number(b));
    if (!sprints.length) {
        ctx.fillStyle = '#8b949e';
        ctx.font = '12px "JetBrains Mono", monospace';
        ctx.textAlign = 'center';
        ctx.fillText('🐝 No swarm token telemetry recorded yet.', width / 2, height / 2);
        return;
    }
    const padLeft = 70, padRight = 50, padTop = 40, padBottom = 45;
    const chartW = width - padLeft - padRight;
    const chartH = height - padTop - padBottom;
    const fmt = (v) => v >= 1e6 ? (v / 1e6).toFixed(1) + 'M' : (v >= 1e3 ? (v / 1e3).toFixed(0) + 'K' : v.toFixed(0));
    const createHatchPattern = (color) => {
        const oc = document.createElement('canvas');
        oc.width = 8; oc.height = 8;
        const octx = oc.getContext('2d');
        octx.fillStyle = color;
        octx.fillRect(0, 0, 8, 8);
        octx.strokeStyle = 'rgba(13,17,23,0.65)';
        octx.lineWidth = 2;
        octx.beginPath();
        octx.moveTo(0, 8); octx.lineTo(8, 0);
        octx.moveTo(-4, 4); octx.lineTo(4, -4);
        octx.moveTo(4, 12); octx.lineTo(12, 4);
        octx.stroke();
        return ctx.createPattern(oc, 'repeat');
    };
    const tiers = [
        { key: 'local', color: '#3fb950' },
        { key: 'cloud_oracle', color: '#f778ba' },
        { key: 'agy', color: '#bc8cff' }
    ];
    tiers.forEach(t => { t.certFill = t.color; t.escFill = createHatchPattern(t.color); });
    const totals = sprints.map(s => {
        let t = 0;
        tiers.forEach(tier => { t += agg[s][tier.key].cert + agg[s][tier.key].esc; });
        return t;
    });
    const maxVal = Math.max(1000, ...totals) * 1.15;
    const ySteps = 4;
    ctx.lineWidth = 1;
    for (let i = 0; i <= ySteps; i++) {
        const val = (maxVal / ySteps) * i;
        const y = padTop + chartH - (val / maxVal) * chartH;
        ctx.strokeStyle = '#1f242c';
        ctx.beginPath();
        ctx.moveTo(padLeft, y);
        ctx.lineTo(width - padRight, y);
        ctx.stroke();
        ctx.fillStyle = '#8b949e';
        ctx.font = '10px "JetBrains Mono", monospace';
        ctx.textAlign = 'right';
        ctx.fillText(fmt(val), padLeft - 10, y + 3);
    }
    const n = sprints.length;
    const slotW = chartW / n;
    const barW = Math.max(8, Math.min(26, slotW * 0.68));
    const baseY = padTop + chartH;
    canvas._swarmBarHits = [];
    sprints.forEach((s, idx) => {
        const x = padLeft + slotW * idx + (slotW - barW) / 2;
        let cursorY = baseY;
        const breakdown = {};
        tiers.forEach(tier => {
            const segs = [
                { key: tier.key + '.cert', val: agg[s][tier.key].cert, fill: tier.certFill },
                { key: tier.key + '.esc', val: agg[s][tier.key].esc, fill: tier.escFill }
            ];
            breakdown[tier.key] = { cert: agg[s][tier.key].cert, esc: agg[s][tier.key].esc };
            segs.forEach(seg => {
                if (seg.val <= 0) return;
                const h = (seg.val / maxVal) * chartH;
                cursorY -= h;
                ctx.fillStyle = seg.fill;
                ctx.fillRect(x, cursorY, barW, h);
                ctx.strokeStyle = '#0d1117';
                ctx.lineWidth = 0.5;
                ctx.strokeRect(x, cursorY, barW, h);
            });
        });
        const total = totals[idx];
        canvas._swarmBarHits.push({ x, y: cursorY, w: barW, h: baseY - cursorY, sprint: s, total, breakdown });
        ctx.fillStyle = '#c9d1d9';
        ctx.font = '10px "JetBrains Mono", monospace';
        ctx.textAlign = 'center';
        ctx.fillText(s, x + barW / 2, height - padBottom + 18);
        ctx.fillStyle = '#8b949e';
        ctx.font = '9px "JetBrains Mono", monospace';
        if (total > 0) ctx.fillText(fmt(total), x + barW / 2, cursorY - 4);
    });
    let tip = document.getElementById('swarm-token-tooltip');
    if (!tip) {
        tip = document.createElement('div');
        tip.id = 'swarm-token-tooltip';
        tip.style.cssText = 'position:fixed; z-index:9999; display:none; background:#161b22; border:1px solid #30363d; border-radius:6px; padding:8px 10px; font-family:"JetBrains Mono",monospace; font-size:11px; color:#e6edf3; pointer-events:none; box-shadow:0 4px 12px rgba(0,0,0,0.5);';
        document.body.appendChild(tip);
    }
    const TIER_LABELS = { local: 'Local Silicon', cloud_oracle: 'Opencode Cloud', agy: 'Fallback AGY' };
    canvas.onmousemove = (e) => {
        const rect = canvas.getBoundingClientRect();
        const mx = (e.clientX - rect.left) * (width / rect.width);
        const my = (e.clientY - rect.top) * (height / rect.height);
        const hit = (canvas._swarmBarHits || []).find(b => mx >= b.x && mx <= b.x + b.w && my >= b.y && my <= b.y + b.h);
        if (!hit) { tip.style.display = 'none'; return; }
        const b = hit.breakdown;
        tip.innerHTML = '<b>Sprint #' + hit.sprint + '</b><br>Total: ' + hit.total.toLocaleString() + ' tok<br>' +
            tiers.map(t => TIER_LABELS[t.key] + ': <span style="color:#3fb950">' + b[t.key].cert.toLocaleString() + ' cert</span> · <span style="color:#58a6ff">' + b[t.key].esc.toLocaleString() + ' esc</span>').join('<br>');
        tip.style.display = 'block';
        tip.style.left = Math.min(window.innerWidth - 260, e.clientX + 14) + 'px';
        tip.style.top = (e.clientY + 14) + 'px';
    };
    canvas.onmouseleave = () => { tip.style.display = 'none'; };
    ctx.fillStyle = '#8b949e';
    ctx.font = '10px "JetBrains Mono", monospace';
    ctx.textAlign = 'left';
    ctx.fillText('▲ Total Tokens per Sprint (Stacked by Tier)', padLeft, padTop - 12);
    ctx.textAlign = 'right';
    ctx.fillText('Sprint Sequence (Chronological) ►', width - padRight, height - padBottom + 34);
}

function renderSwarmReliabilityChart(runs) {
    const canvas = document.getElementById('swarm-reliability-chart');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;
    const width = canvas.width;
    const height = canvas.height;
    ctx.fillStyle = '#0d1117';
    ctx.fillRect(0, 0, width, height);
    const classify = (r) => {
        const mode = String(r.mode || '').toLowerCase();
        const tier = String(r.tier || '').toUpperCase();
        if (mode === 'local' || tier.includes('LOCAL')) return 'local';
        if (mode === 'agy' || tier.includes('AGY') || tier.includes('PRIMARY')) return 'agy';
        if (mode === 'cloud' || mode === 'oracle' || tier.includes('CLOUD') || tier.includes('ORACLE') || tier.includes('HYBRID')) return 'cloud_oracle';
        return null;
    };
    const tier = window.reliabilityTier || 'local';
    const agg = {};
    const newSprint = (s) => (agg[s] = { total: 0, cert: 0, esc: 0, abort: 0, wf: 0, raw: { dispatch_failed: 0, api_error: 0, other: 0 } });
    (Array.isArray(runs) ? runs : []).forEach(r => {
        const rawS = (r.sprint && String(r.sprint).trim()) ? String(r.sprint).trim() : '';
        const cleanS = rawS.replace(/^SPR_/i, '').trim();
        if (!cleanS || !/^\d+$/.test(cleanS) || Number(cleanS) < 10) return;
        const tierKey = classify(r);
        if (!tierKey) return;
        if (tier === 'local' && tierKey !== 'local') return;
        const state = classifySwarmStatus(r);
        if (!agg[cleanS]) newSprint(cleanS);
        const a = agg[cleanS];
        a.total += 1;
        const durS = Number(r.duration_s || 0);
        if (state === 'CERTIFIED') a.cert += 1;
        else if (state === 'ABORTED') {
            a.abort += 1;
            a.wf += durS / 60;
            const st = String(r.status || '').toUpperCase();
            if (st === 'DISPATCH_FAILED') a.raw.dispatch_failed += 1;
            else if (st === 'API_ERROR') a.raw.api_error += 1;
            else a.raw.other += 1;
        }
        else a.esc += 1;
    });
    const sprints = Object.keys(agg).sort((a, b) => Number(a) - Number(b));
    if (!sprints.length) {
        ctx.fillStyle = '#8b949e';
        ctx.font = '12px "JetBrains Mono", monospace';
        ctx.textAlign = 'center';
        ctx.fillText('🎯 No reliability telemetry recorded yet.', width / 2, height / 2);
        return;
    }
    const padLeft = 50, padRight = 24, padTop = 40, padBottom = 45;
    const chartW = width - padLeft - padRight;
    const chartH = height - padTop - padBottom;
    const maxCount = Math.max(1, ...sprints.map(s => agg[s].total));
    const n = sprints.length;
    const slotW = chartW / n;
    const barW = Math.max(8, Math.min(26, slotW * 0.68));
    const baseY = padTop + chartH;
    const yLeft = (v) => padTop + chartH - (v / maxCount) * chartH;
    ctx.lineWidth = 1;
    for (let i = 0; i <= 4; i++) {
        const c = (maxCount / 4) * i;
        const y = yLeft(c);
        ctx.strokeStyle = '#1f242c';
        ctx.beginPath();
        ctx.moveTo(padLeft, y);
        ctx.lineTo(width - padRight, y);
        ctx.stroke();
        ctx.fillStyle = '#8b949e';
        ctx.font = '10px "JetBrains Mono", monospace';
        ctx.textAlign = 'right';
        ctx.fillText(String(Math.round(c)), padLeft - 10, y + 3);
    }
    canvas._reliabilityHits = [];
    sprints.forEach((s, idx) => {
        const a = agg[s];
        const x = padLeft + slotW * idx + (slotW - barW) / 2;
        const cx = x + barW / 2;
        let cursorY = baseY;
        // Flame stack bottom -> top: Red Aborted -> Orange/Amber Escalated -> Green Certified
        const segs = [
            { key: 'abort', val: a.abort, color: '#f85149' },
            { key: 'esc', val: a.esc, color: '#d29922' },
            { key: 'cert', val: a.cert, color: '#3fb950' }
        ];
        segs.forEach(seg => {
            if (seg.val <= 0) return;
            const h = (seg.val / maxCount) * chartH;
            cursorY -= h;
            ctx.fillStyle = seg.color;
            ctx.fillRect(x, cursorY, barW, h);
            ctx.strokeStyle = '#0d1117';
            ctx.lineWidth = 0.5;
            ctx.strokeRect(x, cursorY, barW, h);
        });
        canvas._reliabilityHits.push({ x, y: cursorY, w: barW, h: baseY - cursorY, cx, sprint: s, a });
        ctx.fillStyle = '#c9d1d9';
        ctx.font = '10px "JetBrains Mono", monospace';
        ctx.textAlign = 'center';
        ctx.fillText(s, cx, height - padBottom + 18);
    });
    let tip = document.getElementById('swarm-reliability-tooltip');
    if (!tip) {
        tip = document.createElement('div');
        tip.id = 'swarm-reliability-tooltip';
        tip.style.cssText = 'position:fixed; z-index:9999; display:none; background:#161b22; border:1px solid #30363d; border-radius:6px; padding:8px 10px; font-family:"JetBrains Mono",monospace; font-size:11px; color:#e6edf3; pointer-events:none; box-shadow:0 4px 12px rgba(0,0,0,0.5);';
        document.body.appendChild(tip);
    }
    canvas.onmousemove = (e) => {
        const rect = canvas.getBoundingClientRect();
        const mx = (e.clientX - rect.left) * (width / rect.width);
        const my = (e.clientY - rect.top) * (height / rect.height);
        const hit = (canvas._reliabilityHits || []).find(b => mx >= b.x && mx <= b.x + b.w && my >= b.y && my <= b.y + b.h);
        if (!hit) { tip.style.display = 'none'; return; }
        const a = hit.a;
        tip.innerHTML = '<b>Sprint #' + hit.sprint + '</b> (' + a.total + ' runs)<br>Aborted: <span style="color:#f85149">' + a.abort + '</span> (DISPATCH_FAILED ' + a.raw.dispatch_failed + ' · API_ERROR ' + a.raw.api_error + (a.raw.other ? ' · other ' + a.raw.other : '') + ')<br>Escalated: <span style="color:#d29922">' + a.esc + '</span><br>Certified: <span style="color:#3fb950">' + a.cert + '</span><br>Wasted: <span style="color:#f85149">' + Math.floor(a.wf) + ' min wall</span>';
        tip.style.display = 'block';
        tip.style.left = Math.min(window.innerWidth - 300, e.clientX + 14) + 'px';
        tip.style.top = (e.clientY + 14) + 'px';
    };
    canvas.onmouseleave = () => { tip.style.display = 'none'; };
    ctx.fillStyle = '#8b949e';
    ctx.font = '10px "JetBrains Mono", monospace';
    ctx.textAlign = 'left';
    ctx.fillText('▲ Run Count (stacked: Aborted → Escalated → Certified)', padLeft, padTop - 12);
}

function formatTurnDate(ts, timeStr) {
    if (!ts) return timeStr || '';
    const d = new Date(ts > 1e11 ? ts : ts * 1000);
    if (isNaN(d.getTime())) return timeStr || '';
    const pad = n => String(n).padStart(2, '0');
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}`;
}

function renderBlackboardLedger(data) {
    const container = document.getElementById('blackboard-ledger-container');
    if (!container) return;

    container.innerHTML = '';
    const liveRecords = window.cachedLiveRecords || [];

    // [Item 11] Render latest turn first (reverse chronological)
    const reversedData = Array.isArray(data) ? data.slice().reverse() : [];
    reversedData.forEach((turn, idx) => {
        const checkpoints = turn.checkpoints_elapsed_s || turn.cumulative || {};
        const deltas = turn.deltas_elapsed_s || turn.deltas || {};
        const deltaSummary = `Δt1: ${((deltas.triage || 0) * 1000).toFixed(0)}ms (Triage) | Δt2: ${((deltas.pinky_stance || 0) * 1000).toFixed(0)}ms (Gatekeeper) | Δt3: ${((deltas.brain_arch || 0) * 1000).toFixed(0)}ms (Deep Thought) | Δt4: ${((deltas.oracle || 0) * 1000).toFixed(0)}ms (Pinky Voice) | Δt5: ${((deltas.pinky_judgment || 0) * 1000).toFixed(0)}ms (Sovereign Critic)`;
        const elapsedSummary = `t1: ${(checkpoints.triage || 0).toFixed(2)}s (Triage) → t2: ${(checkpoints.pinky_stance || 0).toFixed(2)}s (Gatekeeper) → t3: ${(checkpoints.brain_arch || 0).toFixed(2)}s (Deep Thought) → t4: ${(checkpoints.oracle || 0).toFixed(2)}s (Pinky Voice) → t5: ${(turn.total_elapsed_s || turn.total_s || 0).toFixed(2)}s (Sovereign Critic)`;

        // Find nested subagent dispatches for this turn
        const matchingDispatches = liveRecords.filter(r => r.turn === turn.turn || r.turn_id === turn.turn);
        let subagentTableHtml = '';
        if (matchingDispatches.length > 0) {
            subagentTableHtml = `
                <div style="margin-top: 10px; padding-top: 8px; border-top: 1px solid #1f242c;">
                    <span class="field-label" style="color:#bc8cff;">Nested Subagent Dispatches (Turn Workload Stream)</span>
                    <table class="live-stream-table" style="margin-top: 6px; font-size: 0.72rem;">
                        <thead>
                            <tr>
                                <th>Role / Agent</th>
                                <th>Seat</th>
                                <th>Model</th>
                                <th style="text-align:right;">Tokens</th>
                                <th style="text-align:right;">Duration</th>
                                <th style="text-align:right;">Tok/s</th>
                            </tr>
                        </thead>
                        <tbody>
                            ${matchingDispatches.map(d => `
                                <tr>
                                    <td style="font-weight:600; color:#58a6ff;">${d.agent || d.role || 'subagent'}</td>
                                    <td>${translateSeatName(d.seat || 'kender_4090')}</td>
                                    <td style="color:#d2a8ff;">${d.model || ''}</td>
                                    <td style="text-align:right;">${d.tokens_generated || 0}</td>
                                    <td style="text-align:right;">${d.duration_seconds || 0}s</td>
                                    <td style="text-align:right; font-weight:700; color:#3fb950;">${d.throughput_tok_s || 0} tok/s</td>
                                </tr>
                            `).join('')}
                        </tbody>
                    </table>
                </div>
            `;
        }

        const dateStr = formatTurnDate(turn.timestamp, turn.time_str);
        const durSec = ((turn.total_elapsed_s || turn.total_s || 0)).toFixed(2);
        const promptPreview = turn.user_prompt ? turn.user_prompt.slice(0, 75) + (turn.user_prompt.length > 75 ? '...' : '') : (turn.topic || 'ROUND_TABLE_DELIBERATION');
        const details = createExpandableDrawer({ id: `turn-${turn.turn}`, open: idx === 0, summaryStyle: 'style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;"', summaryHtml: `
                <span style="color:#8b949e; font-family:'JetBrains Mono',monospace; font-size:0.75rem;">${dateStr}</span>
                <span style="color:#58a6ff; font-family:'JetBrains Mono',monospace; font-weight:600; font-size:0.78rem;">TURN ${turn.turn}</span>
                <span style="color:#f0f3f6; font-weight:500; max-width:520px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;" title="${(turn.user_prompt || '').replace(/"/g, '&quot;')}">
                    💬 ${promptPreview}
                </span>
                <span style="color:#8b949e; font-size:0.75rem; margin-left:auto; font-family:'JetBrains Mono',monospace;">
                    <strong style="color:#3fb950;">${durSec}s</strong>
                </span>`, contentBorder: 'border-left: 3px solid #3fb950; ', contentHtml: `
                ${turn.user_prompt ? `
                <div style="margin-bottom: 10px; padding: 6px 12px; background: rgba(88, 166, 255, 0.08); border-left: 3px solid #58a6ff; border-radius: 4px;">
                    <span class="field-label" style="color:#58a6ff; font-size:0.68rem; text-transform:uppercase;">User Prompt</span>
                    <div style="color:#e6edf3; font-size:0.85rem; font-family:var(--font-stack); margin-top:2px;">${turn.user_prompt}</div>
                </div>` : ''}
                <div style="margin-bottom: 8px;">
                    <span class="field-label" style="color:#58a6ff;">Distillation Bullets</span>
                    <div class="feature-body">
                        <ul>
                            ${(turn.distillation_bullets || []).map(b => `<li>${b}</li>`).join('')}
                        </ul>
                    </div>
                </div>
                <div style="margin-bottom: 8px;">
                    <span class="field-label" style="color:#3fb950;">1-Line Consensus</span>
                    <div class="feature-body" style="color:#3fb950; font-weight: 500;">
                        <p>${turn.consensus_1liner || 'Consensus nominal.'}</p>
                    </div>
                </div>
                <div style="margin-top: 6px; padding-top: 6px; border-top: 1px dashed #1f242c;">
                    <span class="field-label" style="color:#8b949e;">Live Elapsed Checkpoints ($t_1 \\rightarrow t_5$)</span>
                    <div class="feature-body" style="font-size:0.75rem; color:#c9d1d9; font-family:'JetBrains Mono',monospace; margin-bottom: 4px;">
                        ${elapsedSummary}
                    </div>
                    <span class="field-label" style="color:#8b949e; font-size:0.7rem;">Isolated Stage Durations (&Delta;t)</span>
                    <div class="feature-body" style="font-size:0.75rem; color:#8b949e; font-family:'JetBrains Mono',monospace;">
                        ${deltaSummary} &bull; <strong>Total Turn Elapsed: ${((turn.total_elapsed_s || turn.total_s) * 1000).toFixed(0)}ms</strong> <span style="color:#3fb950; margin-left:6px;">(Full 5-Stage Silicon Deliberation)</span>
                    </div>
                </div>
                ${subagentTableHtml}
            `});
        container.appendChild(details);
    });

    // Render [BATCH] Card for non-interactive / background scans
    const batchRecords = liveRecords.filter(r => r.is_batch || (r.source && (r.source.includes('mass_scan') || r.source.includes('refine_gem') || r.source.includes('NIGHTLY_REFINEMENT'))));
    if (batchRecords.length > 0) {
        const batchDetails = createExpandableDrawer({ id: 'batch-scans-ledger', summaryHtml: `
                <span class="badge" style="background:#382714; color:#f78166; border:1px solid #bd561d; margin-right:8px;">[BATCH]</span>
                <span style="color:#f0f3f6; font-weight:600;">NIGHTLY_REFINEMENT & ARCHIVE SCANS</span>
                <span style="color:#8b949e; font-size:0.75rem; margin-left:auto; font-family:'JetBrains Mono',monospace;">
                    ${batchRecords.length} batch job(s)
                </span>`, contentBorder: 'border-left: 3px solid #f78166; ', contentHtml: `
                <table class="live-stream-table" style="margin-top: 6px; font-size: 0.72rem;">
                    <thead>
                        <tr>
                            <th>Job / Source</th>
                            <th>Seat</th>
                            <th>Model</th>
                            <th style="text-align:right;">Tokens</th>
                            <th style="text-align:right;">Duration</th>
                            <th style="text-align:right;">Tok/s</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${batchRecords.map(b => `
                            <tr>
                                <td style="font-weight:600; color:#f78166;">${b.source || b.task_title || 'NIGHTLY_REFINEMENT'}</td>
                                <td>${translateSeatName(b.seat || 'kender_4090')}</td>
                                <td style="color:#d2a8ff;">${b.model || ''}</td>
                                <td style="text-align:right;">${b.tokens_generated || 0}</td>
                                <td style="text-align:right;">${b.duration_seconds || 0}s</td>
                                <td style="text-align:right; font-weight:700; color:#3fb950;">${b.throughput_tok_s || 0} tok/s</td>
                            </tr>
                        `).join('')}
                    </tbody>
                </table>
            `});
        container.appendChild(batchDetails);
    }
}

async function initDeltaTView() {
    const data = await loadDeltaTData();
    renderDeltaTChart(data);
    renderBlackboardLedger(data);
}

// Attach initial page loader
window.addEventListener('DOMContentLoaded', loadBenchmarks);

// ===================== SWARM DELEGATION & SOVEREIGN GAINS (STORY 101.15) =====================
let delegationRuns = [];
let delegationFilter = 'all';

async function loadDelegationRuns() {
    try {
        const resp = await fetch('data/delegation_runs.json?t=' + Date.now());
        if (!resp.ok) throw new Error('HTTP ' + resp.status);
        const data = await resp.json();
        delegationRuns = data.runs || [];
        window.cachedDelegationRuns = delegationRuns;
        renderDelegationSummary(data.summary || {});
        renderDelegationFilters(delegationRuns);
        renderSwarmTokenChart(delegationRuns);
        renderSwarmReliabilityChart(delegationRuns);
        renderDelegationRuns(delegationRuns, delegationFilter);
    } catch (e) {
        console.warn('[Benchmarks] Delegation runs unreachable:', e);
        const tbody = document.getElementById('delegation-runs-tbody');
        if (tbody) tbody.innerHTML = '<tr><td colspan="8" style="text-align:center; color:#6a737d;">Delegation ledger offline (standby)</td></tr>';
    }
}

function renderDelegationSummary(s) {
    const tokensEl = document.getElementById('delg-tokens-val');
    const savingsEl = document.getElementById('delg-savings-val');
    const offloadEl = document.getElementById('delg-offload-val');
    const wallEl = document.getElementById('delg-walltime-val');
    if (tokensEl) tokensEl.textContent = (s.total_tokens_blended != null) ? Number(s.total_tokens_blended).toLocaleString() : '--';
    if (savingsEl) savingsEl.textContent = (s.net_savings_usd != null) ? '$' + Number(s.net_savings_usd).toFixed(2) : '--';
    if (offloadEl) offloadEl.textContent = (s.local_offload_ratio_pct != null) ? Number(s.local_offload_ratio_pct).toFixed(2) + '%' : '--';
    if (wallEl) wallEl.textContent = (s.total_wall_time_minutes != null) ? Number(s.total_wall_time_minutes).toFixed(0) + ' min' : '--';
}

function renderDelegationFilters(runs) {
    const row = document.getElementById('delegation-sprint-filter');
    if (!row) return;
    const sel = row.querySelector('select#delegation-sprint-select');
    if (!sel) return;
    const counts = {};
    runs.forEach(r => {
        const k = (r.sprint && r.sprint.trim()) ? r.sprint.trim() : '(none)';
        counts[k] = (counts[k] || 0) + 1;
    });
    const sprints = Object.keys(counts).sort((a, b) => b.localeCompare(a));
    let html = '<option value="all">All Sprints (' + runs.length + ')</option>';
    sprints.forEach(s => {
        const label = (s === '(none)') ? 'No Sprint' : ('Sprint ' + s);
        const val = (s === '(none)') ? '(none)' : s;
        html += '<option value="' + val + '">' + label + ' (' + counts[s] + ')</option>';
    });
    sel.innerHTML = html;
}

function filterDelegationRuns(sprint) {
    delegationFilter = (sprint === 'all') ? 'all' : sprint;
    renderDelegationFilters(delegationRuns);
    renderDelegationRuns(delegationRuns, delegationFilter);
}

function classifySwarmStatus(r) {
    const status = r.status || '';
    if (status === 'DISPATCH_FAILED' || status === 'API_ERROR' || status === 'FAILURE') return 'ABORTED';
    if (r.verification_passed === true) return 'CERTIFIED';
    if (status === 'VERIFICATION_FAILED' || status === 'COMPLETED_UNVERIFIED' || status === 'BLOCKER_HALT' || status === 'ESCALATED') return 'ESCALATED';
    return 'ESCALATED';
}
function statusBadge(status, run) {
    const state = classifySwarmStatus(run || { status: status, verification_passed: false });
    const lex = {
        'CERTIFIED': { c: '#3fb950', icon: '\u2714', label: 'CERTIFIED' },
        'ESCALATED': { c: '#58a6ff', icon: '\u2B06', label: 'ESCALATED' },
        'ABORTED':   { c: '#f85149', icon: '\u2718', label: 'ABORTED' }
    };
    const L = lex[state];
    return '<span style="color:' + L.c + '; font-family:\'JetBrains Mono\', monospace; font-size:0.75rem;">' + L.icon + ' ' + L.label + '</span>';
}

function formatTier(r) {
    const t = String(r.tier || r.mode || '—').toUpperCase();
    if (t.includes('LOCAL')) return '<span style="color:#3fb950; font-weight:600;">LOCAL</span>';
    if (t.includes('HYBRID')) return '<span style="color:#3fb950; font-weight:600;">HYBRID</span>';
    if (t.includes('AGY') || t.includes('PRIMARY')) return '<span style="color:#bc8cff; font-weight:600;">FALLBACK AGY</span>';
    if (t.includes('ORACLE') || t === 'ORACLE') return '<span style="color:#f778ba; font-weight:600;">ORACLE</span>';
    if (t.includes('CLOUD')) return '<span style="color:#58a6ff; font-weight:600;">CLOUD</span>';
    return '<span style="color:#8b949e;">' + (r.tier || r.mode || '—') + '</span>';
}

function renderDelegationRuns(runs, filter) {
    const tbody = document.getElementById('delegation-runs-tbody');
    if (!tbody) return;
    const filtered = (filter === 'all') ? runs : runs.filter(r => ((r.sprint && r.sprint.trim()) || '(none)') === filter);
    if (!filtered.length) {
        tbody.innerHTML = '<tr><td colspan="8" style="text-align:center; color:#6a737d;">No runs for this filter</td></tr>';
        return;
    }
    let html = '';
    filtered.forEach(r => {
        const idx = r;
        const t = r.tokens || {};
        const totalTok = (t.total != null) ? Number(t.total).toLocaleString() : '--';
        const dur = (r.duration_m != null && r.duration_m > 0) ? Number(r.duration_m).toFixed(1) + 'm' : ((r.duration_s != null) ? Number(r.duration_s).toFixed(0) + 's' : '--');
        const verified = r.verification_passed ? '<span style="color:#3fb950;">✔</span>' : '<span style="color:#f85149;">✘</span>';
        const title = r.title ? r.title : (r.story ? r.story : '—');
        const sprintCell = (r.sprint && r.sprint.trim()) ? r.sprint : '<span style="color:#6a737d;">—</span>';
        html += '<tr class="delegation-row" style="cursor:pointer; border-bottom:1px solid #1f242c;" onclick="toggleDelegationAccordion(this)">'
            + '<td class="col-chevron" style="color:#58a6ff;">▶</td>'
            + '<td class="col-sprint" style="font-family:\'JetBrains Mono\',monospace;">' + sprintCell + '</td>'
            + '<td class="col-title" style="max-width:340px;">' + title + '</td>'
            + '<td class="col-tier" style="font-family:\'JetBrains Mono\',monospace; font-size:0.75rem;">' + formatTier(r) + '</td>'
            + '<td class="col-status">' + statusBadge(r.status, r) + '</td>'
            + '<td class="col-tokens" style="font-family:\'JetBrains Mono\',monospace;">' + totalTok + '</td>'
            + '<td class="col-duration" style="font-family:\'JetBrains Mono\',monospace;">' + dur + '</td>'
            + '<td class="col-verified">' + verified + '</td>'
            + '</tr>';
        // Accordion detail row (hidden by default)
        const reflection = r.reflection ? r.reflection : '<span style="color:#6a737d;">(no reflection recorded)</span>';
        const swarmState = classifySwarmStatus(r);
        const verifMsg = swarmState === 'CERTIFIED'
            ? '<span style="color:#3fb950;">Verification PASSED \u2014 clean</span>'
            : (swarmState === 'ESCALATED'
                ? '<span style="color:#58a6ff;">Discrepancies found \u2014 handed over to L1 for strategic review</span>'
                : '<span style="color:#f85149;">Process or tool abort \u2014 no clean feedback</span>');
        const model = r.model ? r.model : '—';
        const ts = r.timestamp ? r.timestamp : '—';
        html += '<tr class="delegation-detail" style="display:none; background:#0d1117;">'
            + '<td class="col-chevron"></td>'
            + '<td colspan="7">'
            + '<div style="font-family:\'JetBrains Mono\',monospace; font-size:0.78rem; line-height:1.7; padding:8px 12px;">'
            + '<div><strong style="color:#8b949e;">REFLECTION:</strong> ' + reflection + '</div>'
            + '<div><strong style="color:#8b949e;">VERIFICATION:</strong> [' + swarmState + '] ' + verifMsg + '</div>'
            + '<div><strong style="color:#8b949e;">MODEL:</strong> ' + model + ' &nbsp;|&nbsp; <strong style="color:#8b949e;">TS:</strong> ' + ts + '</div>'
            + '<div><strong style="color:#8b949e;">L3 SUB-INFERENCE RECEIPTS:</strong> conductor=' + (t.conductor != null ? Number(t.conductor).toLocaleString() : '0')
            + ' | l3=' + (t.l3 != null ? Number(t.l3).toLocaleString() : '0')
            + ' | cache_read=' + (t.cache_read != null ? Number(t.cache_read).toLocaleString() : '0')
            + ' | total=' + (t.total != null ? Number(t.total).toLocaleString() : '0') + '</div>'
            + '</div></td></tr>';
    });
    tbody.innerHTML = html;
}

function toggleDelegationAccordion(row) {
    const detail = row.nextElementSibling;
    if (detail && detail.classList.contains('delegation-detail')) {
        detail.style.display = (detail.style.display === 'none') ? 'table-row' : 'none';
        row.cells[0].textContent = (detail.style.display === 'none') ? '▶' : '▼';
    }
}

async function loadRoundTableTelemetrySamples(forceRefresh) {
    try {
        if (!forceRefresh && Array.isArray(window.cachedRtTelemetrySamples)) {
            return window.cachedRtTelemetrySamples;
        }
        const isLocal = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1';
        const attendantBase = isLocal ? 'http://localhost:8765' : window.location.origin + '/attendant';
        const r = await fetch(attendantBase + '/telemetry_kpi?hours=168&t=' + Date.now(), { credentials: 'include' });
        if (!r.ok) return [];
        const payload = await r.json();
        const samples = Array.isArray(payload.samples) ? payload.samples : (Array.isArray(payload) ? payload : []);
        window.cachedRtTelemetrySamples = samples;
        return samples;
    } catch (e) {
        return [];
    }
}

async function renderRoundTableScatter(mode) {
    const canvas = document.getElementById('rt-scatter-chart');
    if (!canvas) return;
    canvas.width = 1000;
    canvas.height = 340;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    let tooltip = document.getElementById('rt-scatter-tooltip');
    if (!tooltip) {
        tooltip = document.createElement('div');
        tooltip.id = 'rt-scatter-tooltip';
        Object.assign(tooltip.style, {
            position: 'absolute', pointerEvents: 'none', display: 'none', padding: '6px 10px',
            borderRadius: '6px', background: 'rgba(15, 23, 42, 0.95)', border: '1px solid #30363d',
            color: '#e6edf3', fontSize: '12px', lineHeight: '1.35', zIndex: 50,
            fontFamily: 'JetBrains Mono, monospace'
        });
        document.body.appendChild(tooltip);
    }

    const meta = document.getElementById('rt-scatter-meta');
    if (meta) meta.textContent = 'Loading round-table telemetry...';

    const samples = Array.isArray(window.cachedRtTelemetrySamples)
        ? window.cachedRtTelemetrySamples
        : await loadRoundTableTelemetrySamples();

    const padLeft = 70, padRight = 50, padTop = 30, padBottom = 60;
    const width = canvas.width, height = canvas.height;

    ctx.fillStyle = '#0d1117';
    ctx.fillRect(0, 0, width, height);

    // Exact Δt1–Δt5 palette matching Live Elapsed Time chart (Blue -> Pink -> Red -> Purple -> Green)
    const palette = {
        lab: '#58a6ff',
        triage: '#58a6ff',
        brain: '#f778ba',
        thought: '#f85149',
        deep_thought: '#f85149',
        pinky: '#bc8cff',
        critic: '#3fb950',
        judge: '#3fb950',
        sovereign_critic: '#3fb950'
    };
    const fallback = '#8b949e';
    const nodeColor = (node) => palette[String(node || 'unknown').toLowerCase()] || fallback;

    let xLabel = 'Output Tokens ►';
    let yLabel = '▲ Total Energy (Joules)';

    const hasPromptTokens = (mode === 'ttft') && samples.some(s => Number(s.prompt_tokens) > 0 && Number(s.ttft_ms) > 0);
    if (mode === 'ttft') {
        const titleEl = document.getElementById('rt-chart-title');
        if (titleEl) {
            titleEl.textContent = hasPromptTokens
                ? '\u23F1\uFE0F Prefill Latency: TTFT (ms) vs. Prompt Tokens'
                : '\u23F1\uFE0F Latency vs. Output Volume: TTFT (ms) vs. Output Tokens';
        }
    }

    const pts = [];
    samples.forEach(s => {
        let x, y;
        if (mode === 'ttft') {
            x = hasPromptTokens ? Number(s.prompt_tokens) : Number(s.total_tokens);
            y = Number(s.ttft_ms);
            xLabel = hasPromptTokens ? 'Prompt Tokens (Input Context) ►' : 'Output Tokens (awaiting prompt_tokens) ►';
            yLabel = '▲ TTFT (ms)';
        } else { // joules
            x = Number(s.total_tokens);
            const jpt = Number(s.joules_per_token);
            y = (jpt > 0 && x > 0) ? jpt * x : (Number(s.gpu_power_w) * Number(s.duration_s));
            xLabel = 'Output Tokens ►'; yLabel = '▲ Total Energy (Joules)';
        }
        if (!isFinite(x) || !isFinite(y) || x <= 0 || y <= 0) return;
        pts.push({ x, y, s });
    });

    const percentile = (vals, p) => {
        if (!vals.length) return 0;
        const sv = vals.slice().sort((a, b) => a - b);
        const k = (p / 100) * (sv.length - 1);
        const f = Math.floor(k), c = Math.ceil(k);
        return f === c ? sv[f] : sv[f] + (k - f) * (sv[c] - sv[f]);
    };

    const xs = pts.map(p => p.x), ys = pts.map(p => p.y);
    let maxX, maxY;
    if (pts.length >= 15) {
        maxX = percentile(xs, 98) * 1.18;
        maxY = percentile(ys, 98) * 1.18;
    } else {
        maxX = Math.max(...xs) * 1.15 || 1;
        maxY = Math.max(...ys) * 1.15 || 1;
    }
    if (!isFinite(maxX) || maxX <= 0) maxX = 1;
    if (!isFinite(maxY) || maxY <= 0) maxY = 1;

    const chartW = width - padLeft - padRight;
    const chartH = height - padTop - padBottom;
    const clampX = (v) => Math.min(Math.max(v, 0), maxX);
    const clampY = (v) => Math.min(Math.max(v, 0), maxY);
    const px = (x) => padLeft + (clampX(x) / maxX) * chartW;
    const py = (y) => padTop + chartH - (clampY(y) / maxY) * chartH;
    const fmtTick = (v) => v >= 1000 ? (v / 1000).toFixed(1) + 'k' : (v >= 10 ? v.toFixed(0) : v.toFixed(1));

    ctx.strokeStyle = '#1f242c'; ctx.lineWidth = 1;
    ctx.font = '10px "JetBrains Mono", monospace';
    const ySteps = 5;
    for (let i = 0; i <= ySteps; i++) {
        const val = (maxY / ySteps) * i;
        const y = py(val);
        ctx.strokeStyle = '#1f242c';
        ctx.beginPath(); ctx.moveTo(padLeft, y); ctx.lineTo(width - padRight, y); ctx.stroke();
        ctx.fillStyle = '#8b949e'; ctx.textAlign = 'right';
        ctx.fillText(fmtTick(val), padLeft - 8, y + 3);
    }
    const xSteps = 6;
    for (let i = 0; i <= xSteps; i++) {
        const val = (maxX / xSteps) * i;
        const x = px(val);
        ctx.strokeStyle = '#161b22';
        ctx.beginPath(); ctx.moveTo(x, padTop); ctx.lineTo(x, height - padBottom); ctx.stroke();
        ctx.fillStyle = '#8b949e'; ctx.textAlign = 'center';
        ctx.fillText(fmtTick(val), x, height - padBottom + 16);
    }

    ctx.fillStyle = '#8b949e'; ctx.font = '10px "JetBrains Mono", monospace';
    ctx.textAlign = 'left'; ctx.fillText(yLabel, padLeft, padTop - 10);
    ctx.textAlign = 'right'; ctx.fillText(xLabel, width - padRight, height - padBottom + 36);

    pts.forEach(p => {
        const out = p.x > maxX || p.y > maxY;
        ctx.fillStyle = nodeColor(p.s.node);
        ctx.beginPath();
        ctx.arc(px(p.x), py(p.y), out ? 3.8 : 3.2, 0, Math.PI * 2);
        ctx.fill();
        ctx.strokeStyle = out ? '#f0f3f6' : 'rgba(13, 17, 23, 0.7)';
        ctx.lineWidth = out ? 1.3 : 0.7;
        ctx.stroke();
    });

    // Trend lines (same method family as Decode Generation Efficiency): outlier-resistant Theil-Sen.
    //  solid-dash = through-origin ray  y = median(y/x)·x      (cf. median tok/s ray on the decode chart)
    //  dotted     = Theil-Sen with intercept  y = a + b·x       (reveals fixed overhead, e.g. prefill floor)
    let trendNote = '';
    if (pts.length >= 8 && (mode === 'ttft' || mode === 'joules')) {
        const med = (arr) => { const t = arr.slice().sort((a, b) => a - b); const m = t.length >> 1; return t.length % 2 ? t[m] : (t[m - 1] + t[m]) / 2; };
        const unitX = (mode === 'ttft') ? (hasPromptTokens ? 'prompt tok' : 'output tok') : 'output tok';
        const unitY = (mode === 'ttft') ? 'ms' : 'J';
        const k0 = med(pts.map(p => p.y / p.x));
        const sample = pts.length > 500 ? pts.filter((_, i) => i % Math.ceil(pts.length / 500) === 0) : pts;
        const slopes = [];
        for (let i = 0; i < sample.length; i++) for (let j = i + 1; j < sample.length; j++) {
            const dx = sample[j].x - sample[i].x; if (Math.abs(dx) > 1e-9) slopes.push((sample[j].y - sample[i].y) / dx);
        }
        const b1 = slopes.length ? med(slopes) : k0;
        const a1 = med(pts.map(p => p.y - b1 * p.x));
        const drawLine = (y0, y1, color, dash, lw) => {
            // clip the segment x in [0,maxX] to y in [0,maxY]
            let xa = 0, ya = y0, xb = maxX, yb = y1;
            const slope = (yb - ya) / (xb - xa || 1);
            if (ya < 0) { xa = (0 - ya) / slope; ya = 0; }
            if (yb > maxY) { xb = xa + (maxY - ya) / slope; yb = maxY; }
            if (ya > maxY || xb <= xa) return;
            ctx.save(); ctx.setLineDash(dash); ctx.strokeStyle = color; ctx.lineWidth = lw;
            ctx.beginPath(); ctx.moveTo(px(xa), py(ya)); ctx.lineTo(px(xb), py(yb)); ctx.stroke(); ctx.restore();
            return { x: px(xb), y: py(yb) };
        };
        const e0 = drawLine(0, k0 * maxX, '#f0f6fc', [7, 5], 1.6);
        const e1 = drawLine(a1, a1 + b1 * maxX, '#ffa657', [2, 3], 1.8);
        ctx.font = '10px "JetBrains Mono", monospace'; ctx.textAlign = 'left';   // fixed legend top-left: no overlap with end-of-line points
        const lx = padLeft + 10, ly = padTop + 14;
        ctx.save(); ctx.setLineDash([7, 5]); ctx.strokeStyle = '#f0f6fc'; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.moveTo(lx, ly - 3); ctx.lineTo(lx + 22, ly - 3); ctx.stroke(); ctx.restore();
        ctx.fillStyle = '#f0f6fc'; ctx.fillText('median ' + k0.toFixed(k0 < 10 ? 2 : 1) + ' ' + unitY + '/' + unitX + ' (through origin)', lx + 28, ly);
        ctx.save(); ctx.setLineDash([2, 3]); ctx.strokeStyle = '#ffa657'; ctx.lineWidth = 1.8; ctx.beginPath(); ctx.moveTo(lx, ly + 13); ctx.lineTo(lx + 22, ly + 13); ctx.stroke(); ctx.restore();
        ctx.fillStyle = '#ffa657'; ctx.fillText('Theil-Sen fit: ' + a1.toFixed(0) + (b1 >= 0 ? ' + ' : ' - ') + Math.abs(b1).toFixed(b1 < 10 ? 2 : 1) + '·x', lx + 28, ly + 16);
        trendNote = ' · trend: median ' + k0.toFixed(2) + ' ' + unitY + '/' + unitX + ' (dashed), fit ' + a1.toFixed(1) + ' + ' + b1.toFixed(3) + '·x (dotted)';
    }

    if (meta) {
        if (pts.length) {
            meta.textContent = pts.length + ' samples · live 7-day telemetry' + trendNote;
        } else {
            meta.textContent = 'No telemetry samples — attendant endpoint unreachable or empty window.';
        }
    }

    canvas._rtScatterHits = pts.map(p => ({ sx: px(p.x), sy: py(p.y), x: p.x, y: p.y, s: p.s }));
    canvas._rtScatterAxis = { xLabel, yLabel };

    if (!canvas._rtHoverAttached) {
        canvas._rtHoverAttached = true;
        const showTip = (mx, my, pageX, pageY) => {
            const hits = canvas._rtScatterHits || [];
            let best = null, bestD = 14;
            hits.forEach(p => {
                const dx = p.sx - mx, dy = p.sy - my;
                const d = Math.sqrt(dx * dx + dy * dy);
                if (d < bestD) { bestD = d; best = p; }
            });
            if (!best) { tooltip.style.display = 'none'; return; }
            const s = best.s;
            const ts = Number.isFinite(s.timestamp) ? new Date(s.timestamp * 1000).toLocaleString([], { month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' }) : '—';
            tooltip.innerHTML =
                '<div style="font-family:JetBrains Mono,monospace; font-size:0.72rem; line-height:1.35;">' +
                '<div style="color:#f0f3f6; font-weight:700;">' + String(s.node || 'unknown') + '</div>' +
                '<div style="color:#8b949e;">TS: ' + ts + '</div>' +
                '<div>Model: ' + (s.model || '—') + '</div>' +
                '<div>X: ' + best.x.toFixed(2) + ' &nbsp; Y: ' + best.y.toFixed(2) + '</div>' +
                (Number(s.prompt_tokens) > 0 ? '<div>Prompt tok: ' + Number(s.prompt_tokens).toLocaleString() + '</div>' : '') +
                '<div>Output tok: ' + (Number.isFinite(s.total_tokens) ? s.total_tokens.toLocaleString() : '—') + '</div>' +
                '<div>J/tok: ' + (Number.isFinite(s.joules_per_token) ? s.joules_per_token.toFixed(4) : '—') + '</div>' +
                '<div>GPU W: ' + (Number.isFinite(s.gpu_power_w) ? s.gpu_power_w.toFixed(0) : '—') + '</div>' +
                '<div>TTFT ms: ' + (Number.isFinite(s.ttft_ms) ? s.ttft_ms.toFixed(0) : '—') + '</div>' +
                '</div>';
            tooltip.style.left = (pageX + 14) + 'px';
            tooltip.style.top = (pageY + 14) + 'px';
            tooltip.style.display = 'block';
        };
        canvas.addEventListener('mousemove', ev => {
            const rect = canvas.getBoundingClientRect();
            const scaleX = rect.width ? (canvas.width / rect.width) : 1;
            const scaleY = rect.height ? (canvas.height / rect.height) : 1;
            showTip((ev.clientX - rect.left) * scaleX, (ev.clientY - rect.top) * scaleY, ev.pageX, ev.pageY);
        });
        canvas.addEventListener('mouseleave', () => { tooltip.style.display = 'none'; });
    }

    if (pts.length === 0) {
        ctx.fillStyle = '#8b949e'; ctx.font = '12px "JetBrains Mono", monospace'; ctx.textAlign = 'center';
        ctx.fillText('No round-table telemetry points for ' + mode + ' mode.', width / 2, height / 2);
        if (meta) meta.textContent = 'No telemetry samples — endpoint unreachable or empty window.';
    }
}

window.loadRoundTableTelemetrySamples = loadRoundTableTelemetrySamples;
window.renderRoundTableScatter = renderRoundTableScatter;
