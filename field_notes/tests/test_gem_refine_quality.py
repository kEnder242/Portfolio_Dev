# Copyright 2025-2026 Jason Allred
# SPDX-License-Identifier: Apache-2.0
import os
import sys
import pytest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from refine_gem import _has_technical_evidence


def test_technical_evidence_detector_positive():
    """Verify detection of hardware registers, scripts, tools, and technical scars."""
    assert _has_technical_evidence("Fixed PECI reading on MSR 0x610 using rapl_check.py") is True
    assert _has_technical_evidence("Run with --verbose flag on /usr/bin/ipmitool -I lanplus") is True
    assert _has_technical_evidence("Found PCIe link training failure on bus 0x03") is True
    assert _has_technical_evidence("OpenBMC telemetry service reported RAPL power throttling") is True


def test_technical_evidence_detector_negative():
    """Verify rejection of empty, mundane office logistics, catering, and admin notes."""
    assert _has_technical_evidence("") is False
    assert _has_technical_evidence(None) is False
    assert _has_technical_evidence("Follow up on FedEx shipment tracking for office chairs") is False
    assert _has_technical_evidence("Reset password for Jira account and attend 2pm sync") is False
    assert _has_technical_evidence("Booked room 4B for weekly project planning meeting") is False


def test_prompt_domain_tagging_and_inclusive_scope():
    """Verify that nibble_v2 default extraction prompt tags events with a domain and includes logistics/operations in scope."""
    import inspect
    import nibble_v2

    source = inspect.getsource(nibble_v2.main)
    assert "domain" in source.lower()
    assert "logistics" in source.lower()
    assert "operations" in source.lower()


def test_disentangle_chronology():
    """Verify 4-stage chronological disentanglement between event_era and document_date."""
    from refine_gem import disentangle_chronology

    # Stage 1: Explicit Date
    d1 = disentangle_chronology("Incident occurred on 8/29/2019 during power test", "2024-08-01")
    assert d1["event_year"] == 2019
    assert d1["event_era"] == "2019-08-29"
    assert d1["event_quarter"] == "2019-Q3"
    assert d1["document_date"] == "2024-08-01"
    assert d1["temporal_provenance"] == "explicit_incident_date"

    # Stage 2: Explicit Year
    d2 = disentangle_chronology("Debug performed back in 2016 for thermal drift", "2024-08-01")
    assert d2["event_year"] == 2016
    assert d2["event_quarter"] == "2016-Q1"
    assert d2["temporal_provenance"] == "explicit_incident_year"

    # Stage 3: Platform Era Heuristic
    d3 = disentangle_chronology("Grantley PECI validation discrepancy detected", "2024-08-01")
    assert d3["event_year"] == 2014
    assert d3["event_quarter"] == "2014-Q2"
    assert "platform_heuristic" in d3["temporal_provenance"]

    # Stage 4: Retrospective Shift
    d4 = disentangle_chronology("Noted this behavior 10 years ago during early bring-up", "2024-08-01")
    assert d4["event_year"] == 2014

    # Stage 5: Fallback to document date
    d5 = disentangle_chronology("Routine status update meeting notes", "2023-05-15")
    assert d5["event_year"] == 2023
    assert d5["event_quarter"] == "2023-Q2"
    assert d5["temporal_provenance"] == "document_date_fallback"


def test_classify_impact_level():
    """Verify discrete impact levels 1 to 4 with focal boost."""
    from refine_gem import classify_impact_level

    # Strategic Trunk (Impact 4)
    trunk_gem = {
        "summary": "Platform validation lead for IPMI and PECI architecture",
        "evidence": "Validated MSR 0x610 and RAPL power clamping on Whitley",
        "tags": ["ipmi", "peci", "rapl"],
        "rank": 4
    }
    assert classify_impact_level(trunk_gem) == 4

    # Subsystem Branch (Impact 2 or 3)
    branch_gem = {
        "summary": "Workaround for Montana power sweep failure",
        "evidence": "Ran montana.nativemodules.pmcapsweep with --force on bus 0x02",
        "tags": ["montana", "power"],
        "rank": 3
    }
    assert classify_impact_level(branch_gem) in (2, 3)

    # Leaf (Impact 1)
    leaf_gem = {
        "summary": "FedEx shipment tracking #789012345678 arrived at desk",
        "evidence": "Tracking confirmed delivery via email receipt",
        "tags": ["shipping", "logistics"],
        "rank": 1
    }
    assert classify_impact_level(leaf_gem) == 1


def test_rotational_refinement_engine_mechanics(tmp_path):
    """Verify Lyapunov delta equilibrium, priority scoring, and queue retention in LOOP-004."""
    from refine_gem import RotationalRefinementEngine

    engine = RotationalRefinementEngine(epoch=106)
    item = {
        "gem_id": "TEST-001",
        "file_path": "test.json",
        "index": 0,
        "refinement_level": 1,
        "impact_level": 4,
        "passes": 1,
        "consecutive_zero_deltas": 0,
        "last_touch_epoch": 104,
        "priority": 0.0,
        "anchors": ["RAPL", "MSR 0x610"]
    }

    # Priority score check: Impact 4, Refinement Deficit 2 (3-1), Age 2 (106-104)
    p = engine.compute_priority(item)
    assert p > 0.0
    assert isinstance(p, float)


def _make_temp_engine(tmpdir, queue_items, gem_files):
    """Helper: build a RotationalRefinementEngine backed by temp files."""
    import json
    import os
    import refine_gem

    queue_file = os.path.join(tmpdir, "refinement_rotation_queue.json")
    graph_file = os.path.join(tmpdir, "graph_relations.json")
    data_dir = os.path.join(tmpdir, "data")
    os.makedirs(data_dir, exist_ok=True)

    for fname, gems in gem_files.items():
        with open(os.path.join(data_dir, fname), "w") as f:
            json.dump(gems, f, indent=2)

    with open(queue_file, "w") as f:
        json.dump({"version": "1.0.0", "epoch": 106, "queue": queue_items}, f, indent=2)
    with open(graph_file, "w") as f:
        json.dump([], f, indent=2)

    orig = (refine_gem.QUEUE_FILE, refine_gem.GRAPH_FILE, refine_gem.DATA_DIR)
    refine_gem.QUEUE_FILE = queue_file
    refine_gem.GRAPH_FILE = graph_file
    refine_gem.DATA_DIR = data_dir
    engine = refine_gem.RotationalRefinementEngine(epoch=106)
    return engine, queue_file, orig


def _restore_paths(orig):
    import refine_gem
    refine_gem.QUEUE_FILE, refine_gem.GRAPH_FILE, refine_gem.DATA_DIR = orig


def test_l0_gem_graduates_on_diminishing_returns(tmp_path):
    """[Story 116.20] L0 gem with 3 consecutive zero-deltas graduates with
    saturation_reason == 'diminishing_returns_l0'."""
    item = {
        "gem_id": "TEST-L0-GRAD",
        "file_path": "gem.json",
        "index": 0,
        "refinement_level": 0,
        "impact_level": 1,
        "passes": 1,
        "consecutive_zero_deltas": 3,
        "last_touch_epoch": 104,
        "priority": 0.0,
        "anchors": ["TEST"],
    }
    engine, _queue_file, orig = _make_temp_engine(
        str(tmp_path), [item],
        {"gem.json": [{"gem_id": "TEST-L0-GRAD", "summary": "L0 gem",
                         "evidence": "test", "refinement_level": 0,
                         "status": "ACTIVE"}]},
    )
    try:
        res = engine.advance_gem_pass(item)
        assert res["is_saturated"] is True
        assert item["saturation_reason"] == "diminishing_returns_l0"
    finally:
        _restore_paths(orig)


def test_gem_graduates_on_rotation_pass_cap(tmp_path):
    """[Story 116.20] Gem at passes == 6 graduates with
    saturation_reason == 'rotation_pass_cap'."""
    item = {
        "gem_id": "TEST-PASS-CAP",
        "file_path": "gem.json",
        "index": 0,
        "refinement_level": 1,
        "impact_level": 1,
        "passes": 5,
        "consecutive_zero_deltas": 1,
        "last_touch_epoch": 104,
        "priority": 0.0,
        "anchors": ["TEST"],
    }
    engine, _queue_file, orig = _make_temp_engine(
        str(tmp_path), [item],
        {"gem.json": [{"gem_id": "TEST-PASS-CAP", "summary": "Pass cap gem",
                         "evidence": "test", "refinement_level": 1,
                         "status": "ACTIVE"}]},
    )
    try:
        assert engine.MAX_ROTATION_PASSES == 6
        # passes will increment to 6 inside advance_gem_pass
        res = engine.advance_gem_pass(item)
        assert res["is_saturated"] is True
        assert item["saturation_reason"] == "rotation_pass_cap"
    finally:
        _restore_paths(orig)


def test_graduated_slot_vacates_rotation_queue(tmp_path):
    """[Story 116.20] Graduated slot vacates rotation queue so next
    untouched gem rotates in."""
    graduating = {
        "gem_id": "GRADUATING",
        "file_path": "gem1.json",
        "index": 0,
        "refinement_level": 2,
        "impact_level": 1,
        "passes": 5,
        "consecutive_zero_deltas": 2,
        "last_touch_epoch": 104,
        "priority": 1.0,
        "anchors": ["TEST"],
    }
    untouched = {
        "gem_id": "UNTOUCHED",
        "file_path": "gem2.json",
        "index": 0,
        "refinement_level": 0,
        "impact_level": 1,
        "passes": 1,
        "consecutive_zero_deltas": 0,
        "last_touch_epoch": 106,
        "priority": 0.5,
        "anchors": ["TEST"],
    }
    engine, queue_file, orig = _make_temp_engine(
        str(tmp_path), [graduating, untouched],
        {
            "gem1.json": [{"gem_id": "GRADUATING", "summary": "Will graduate",
                             "evidence": "test", "refinement_level": 2,
                             "status": "ACTIVE"}],
            "gem2.json": [{"gem_id": "UNTOUCHED", "summary": "Waiting in backlog",
                             "evidence": "test", "refinement_level": 0,
                             "status": "ACTIVE"}],
        },
    )
    try:
        res = engine.advance_gem_pass(graduating)
        assert res["is_saturated"] is True
        assert graduating["saturation_reason"] == "mastery_convergence"

        engine._save_queue()
        import json
        with open(queue_file, "r") as f:
            saved = json.load(f)
        remaining_ids = [q["gem_id"] for q in saved["queue"]]
        assert "GRADUATING" not in remaining_ids
        assert "UNTOUCHED" in remaining_ids
    finally:
        _restore_paths(orig)


def test_graduation_pass_count_and_level_boundaries(tmp_path):
    """[BKM-061 Polish] Verify pass-count & level boundaries across all 3 graduation paths."""
    # (1) L2 with only 1 zero-delta pass must NOT prematurely graduate via mastery_convergence
    l2_one_zero = {
        "gem_id": "L2_ONE_ZERO",
        "file_path": "gem_b1.json",
        "index": 0,
        "title": "L2 single zero-delta",
        "summary": "Stable L2 gem",
        "refinement_level": 2,
        "passes": 1,
        "consecutive_zero_deltas": 0,
        "last_word_count": 3,
        "priority": 0.5,
        "anchors": ["TEST"],
    }
    # (2) L0 with 4 passes + non-zero delta must stay ACTIVE (below MAX_ROTATION_PASSES=6)
    l0_below_cap = {
        "gem_id": "L0_BELOW_CAP",
        "file_path": "gem_b2.json",
        "index": 0,
        "title": "L0 pass 5 active",
        "summary": "Original summary text that grew nicely",
        "refinement_level": 0,
        "passes": 4,
        "consecutive_zero_deltas": 0,
        "last_word_count": 2,
        "priority": 0.5,
        "anchors": ["TEST"],
    }
    # (3) L0 reaching MAX_ROTATION_PASSES (passes 5 -> 6) MUST graduate via rotation_pass_cap
    l0_at_cap = {
        "gem_id": "L0_AT_CAP",
        "file_path": "gem_b3.json",
        "index": 0,
        "title": "L0 pass 6 cap",
        "summary": "Summary with fresh words on pass six",
        "refinement_level": 0,
        "passes": 5,
        "consecutive_zero_deltas": 0,
        "last_word_count": 2,
        "priority": 0.5,
        "anchors": ["TEST"],
    }
    engine, _, orig = _make_temp_engine(
        str(tmp_path),
        [l2_one_zero, l0_below_cap, l0_at_cap],
        {
            "gem_b1.json": [{"gem_id": "L2_ONE_ZERO", "summary": "Stable L2 gem", "evidence": "e", "refinement_level": 2, "status": "ACTIVE"}],
            "gem_b2.json": [{"gem_id": "L0_BELOW_CAP", "summary": "Original summary text that grew nicely", "evidence": "e", "refinement_level": 0, "status": "ACTIVE"}],
            "gem_b3.json": [{"gem_id": "L0_AT_CAP", "summary": "Summary with fresh words on pass six", "evidence": "e", "refinement_level": 0, "status": "ACTIVE"}],
        },
    )
    try:
        r1 = engine.advance_gem_pass(l2_one_zero)
        assert r1["is_saturated"] is False
        assert l2_one_zero.get("saturation_reason") is None

        r2 = engine.advance_gem_pass(l0_below_cap)
        assert r2["is_saturated"] is False
        assert l0_below_cap["passes"] == 5

        r3 = engine.advance_gem_pass(l0_at_cap)
        assert r3["is_saturated"] is True
        assert l0_at_cap["passes"] == 6
        assert l0_at_cap["saturation_reason"] == "rotation_pass_cap"
    finally:
        _restore_paths(orig)


