"""Security score thresholds must reject bool (issue #983).

``bool`` is a subclass of ``int``, so ``0 <= True <= 100`` passed and
``float(True)`` stored ``1.0``. Numeric thresholds are unchanged.
"""

from __future__ import annotations

import pytest

from snagline.security_scoring import SecurityScoringEngine


@pytest.mark.parametrize("bad", [True, False])
def test_bool_score_knobs_are_rejected(bad: bool) -> None:
    with pytest.raises(ValueError, match="ask_threshold"):
        SecurityScoringEngine(ask_threshold=bad)
    with pytest.raises(ValueError, match="deny_threshold"):
        SecurityScoringEngine(deny_threshold=bad)
    with pytest.raises(ValueError, match="unknown_tool_sensitivity"):
        SecurityScoringEngine(unknown_tool_sensitivity=bad)
    with pytest.raises(ValueError, match="tool_sensitivities"):
        SecurityScoringEngine(tool_sensitivities={"bash": bad})


def test_numeric_thresholds_still_construct_and_evaluate() -> None:
    engine = SecurityScoringEngine(ask_threshold=40, deny_threshold=75)
    assert engine.ask_threshold == 40.0
    assert engine.deny_threshold == 75.0
    result = engine.evaluate(tool_name="Read")
    assert result.score == 5.0
    assert result.decision == "allow"
    assert SecurityScoringEngine().evaluate(tool_name="Bash").score == 35.0
