"""Loop cycle periods must be integers >= 1 when cycle mode is on (issue #986).

``0``, negatives, bools, and fractions used to be stored. With cycle mode on,
a zero minimum also slipped past ``window < 2 * min_period`` because the
default window is 12. Cycle mode off keeps today's values. A zero *window*
is still a documented disable and is not rejected here. Defaults remain
min 2 and max 6.
"""

from __future__ import annotations

import pytest

from snagline.config import Config


def test_default_cycle_periods_construct() -> None:
    cfg = Config()
    assert cfg.loop_cycle_min_period == 2
    assert cfg.loop_cycle_max_period == 6
    assert cfg.loop_cycle_enabled is False


def test_enabled_cycle_accepts_a_real_period_range() -> None:
    cfg = Config(
        loop_cycle_enabled=True,
        loop_cycle_window_size=12,
        loop_cycle_min_period=2,
        loop_cycle_max_period=4,
    )
    assert cfg.loop_cycle_min_period == 2
    assert cfg.loop_cycle_max_period == 4


@pytest.mark.parametrize("bad", [0, -1, True, False, 1.5])
def test_enabled_cycle_rejects_bad_min_period(bad: object) -> None:
    with pytest.raises(ValueError, match="loop_cycle_min_period"):
        Config(
            loop_cycle_enabled=True,
            loop_cycle_window_size=12,
            loop_cycle_min_period=bad,  # type: ignore[arg-type]
        )


@pytest.mark.parametrize("bad", [0, -1, True, False, 1.5])
def test_enabled_cycle_rejects_bad_max_period(bad: object) -> None:
    with pytest.raises(ValueError, match="loop_cycle_max_period"):
        Config(
            loop_cycle_enabled=True,
            loop_cycle_window_size=12,
            loop_cycle_max_period=bad,  # type: ignore[arg-type]
        )


def test_disabled_cycle_keeps_today_period_values() -> None:
    cfg = Config(loop_cycle_enabled=False, loop_cycle_min_period=0)
    assert cfg.loop_cycle_enabled is False
    assert cfg.loop_cycle_min_period == 0


def test_zero_windows_still_disable_without_raising() -> None:
    cfg = Config(loop_window_size=0, cascade_window_size=0)
    assert cfg.loop_window_size == 0
    assert cfg.cascade_window_size == 0
