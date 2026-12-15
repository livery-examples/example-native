"""macOS-routed test exercising ``[[ci.test-routes]]``."""

from __future__ import annotations

import sys


def test_runs_on_macos_only() -> None:
    assert sys.platform == "darwin"
