"""Check the figures the deck relies on."""
import pytest

from build_deck import load


def test_data_and_findings():
    d, lic = load()
    week = d.groupby("week_start_utc").credits.sum()
    runs = d[d.workflow_id == "WF-027"].groupby("week_start_utc").execution_id.nunique()
    w118 = d[d.workflow_id == "WF-118"].groupby("week_start_utc").credits.sum()
    assert len(d) == 52070 and d.team.notna().all() and len(lic) == 1072
    assert d.credits.sum() == pytest.approx(2739724.96, abs=0.01)
    assert round(week["2026-09-14"] / 1000) == 347
    assert runs["2026-09-14"] == 672 and runs["2026-09-21"] == 5
    assert w118["2026-09-07"] / w118["2026-08-31"] == pytest.approx(3.0, abs=0.01)
