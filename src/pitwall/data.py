"""Data loading utilities for FastF1 sessions."""

from pathlib import Path

import fastf1
from fastf1.core import Session

DEFAULT_CACHE_DIR = Path(".cache/fastf1")


def load_session(
    year: int,
    gp: str | int,
    identifier: str = "R",
    cache_dir: Path = DEFAULT_CACHE_DIR,
) -> Session:
    """Load a FastF1 session, ensuring the local cache is configured.
    `identifier` is FastF1's session code: "R" race, "Q" qualifying,
    "S" sprint, "FP1"/"FP2"/"FP3" practice.
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    fastf1.Cache.enable_cache(str(cache_dir))
    session = fastf1.get_session(year, gp, identifier)
    session.load()
    return session
