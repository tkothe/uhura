"""Uhura: place phone calls through an AI voice agent, with guardrails and human steering."""

from importlib.metadata import PackageNotFoundError, version

try:
    # The version lives in pyproject.toml only; a release raises it there.
    __version__ = version("uhura")
except PackageNotFoundError:  # running from a source tree that was never installed
    __version__ = "0.0.0"
