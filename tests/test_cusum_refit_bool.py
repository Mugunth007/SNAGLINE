"""cusum_refit_every must reject bool (issue #985).

``bool`` is a subclass of ``int``, so ``True >= 0`` used to pass and store a
refit interval of ``True``. ``0`` still disables refits.
"""

from __future__ import annotations

import pytest

from snagline.config import Config


def test_cusum_refit_every_rejects_bool() -> None:
    with pytest.raises(ValueError, match="cusum_refit_every"):
        Config(cusum_refit_every=True)
    with pytest.raises(ValueError, match="cusum_refit_every"):
        Config(cusum_refit_every=False)


def test_cusum_refit_every_zero_and_positive_construct() -> None:
    assert Config(cusum_refit_every=0).cusum_refit_every == 0
    assert Config(cusum_refit_every=10).cusum_refit_every == 10
