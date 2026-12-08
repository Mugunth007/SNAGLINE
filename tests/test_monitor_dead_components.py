"""Monitor and MLOrchestrator reject dead detectors and sinks (issue #982).

A ``None`` element or an object without a callable ``observe`` / ``emit`` used
to be stored. Ingest then failed inside the fail-open path and dropped the
event. MagicMocks and any object that defines the method still construct.
"""

from __future__ import annotations

from unittest.mock import MagicMock

import pytest

from snagline.detectors.loop import LoopDetector
from snagline.detectors.ml_ensemble import MLOrchestrator
from snagline.monitor import Monitor


class _Detector:
    @staticmethod
    def observe(event: object) -> None:
        return None


class _Sink:
    @staticmethod
    def emit(risk: object) -> None:
        return None


def test_callable_components_and_real_detector_construct() -> None:
    monitor = Monitor([_Detector(), LoopDetector()], [_Sink()])
    assert len(monitor._detectors) == 2
    assert len(monitor._sinks) == 1
    MLOrchestrator([_Detector(), LoopDetector()])
    # MagicMock grows observe/emit on access and must stay valid.
    Monitor([MagicMock()], [MagicMock()])
    MLOrchestrator([MagicMock()])


def test_monitor_rejects_none_detector_and_non_callable_sink() -> None:
    with pytest.raises(ValueError, match="detectors"):
        Monitor([None], [])
    with pytest.raises(ValueError, match="sinks"):
        Monitor([], [object()])


def test_monitor_still_rejects_none_sink_element() -> None:
    with pytest.raises(ValueError, match="sinks"):
        Monitor([_Detector()], [None])  # type: ignore[list-item]


def test_ml_orchestrator_rejects_none_and_non_callable() -> None:
    with pytest.raises(ValueError, match="detectors"):
        MLOrchestrator([None])
    with pytest.raises(ValueError, match="detectors"):
        MLOrchestrator([object()])
