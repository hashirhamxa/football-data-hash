"""
scripts/adapters package
Provides modular data source adapters for fetching football fixtures.
"""
from .base_adapter import BaseFixtureAdapter
from .espn_adapter import ESPNFixtureAdapter
from .openfootball_adapter import OpenFootballFixtureAdapter
from .live_feed_adapter import LiveFeedAdapter
from .uefa_adapter import UEFAFixtureAdapter
from .wikipedia_adapter import WikipediaFixtureAdapter
from .livescore_adapter import LiveScoreFixtureAdapter

__all__ = ["BaseFixtureAdapter", "ESPNFixtureAdapter", "OpenFootballFixtureAdapter", "LiveFeedAdapter", "UEFAFixtureAdapter", "WikipediaFixtureAdapter", "LiveScoreFixtureAdapter"]
