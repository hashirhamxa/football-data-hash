import os
import sys
import unittest
from datetime import datetime, timezone
from unittest.mock import patch

sys.path.insert(0, os.path.abspath("scripts"))

from fetch_fixtures import fetch_all_fixtures


class TestFetchFixtures(unittest.TestCase):

    @patch("fetch_fixtures.ESPNFixtureAdapter")
    @patch("fetch_fixtures.LiveFeedAdapter")
    @patch("fetch_fixtures.load_json_file")
    def test_disabled_competition_events_are_not_dynamically_added(
        self,
        mock_load_json,
        mock_live_adapter,
        mock_espn_adapter
    ):
        competitions = [
            {"id": "hidden-by-id", "name": "First Cup", "enabled": False},
            {"id": "custom-hidden-id", "name": "Hidden Cup", "enabled": False},
            {"id": "visible-cup", "name": "Visible Cup", "enabled": True}
        ]
        settings = {"data_sources": {"priority_fixtures": {}}}
        mock_load_json.side_effect = [competitions, settings]

        live_adapter = mock_live_adapter.return_value
        live_adapter.fetch_fixtures_for_competition.return_value = {"matches": [], "status": {}}
        live_adapter.get_all_football_events.return_value = [
            {
                "comp_id": "hidden-by-id",
                "custom_tournament_name": "Different Cup Name",
                "date_str": "2026-12-01",
                "home_team": {"name": "Home A"},
                "away_team": {"name": "Away A"}
            },
            {
                "comp_id": None,
                "custom_tournament_name": "Hidden Cup",
                "date_str": "2026-12-01",
                "home_team": {"name": "Home B"},
                "away_team": {"name": "Away B"}
            },
            {
                "comp_id": "visible-cup",
                "custom_tournament_name": "Visible Cup",
                "date_str": "2026-12-01",
                "home_team": {"name": "Home C"},
                "away_team": {"name": "Away C"}
            }
        ]
        mock_espn_adapter.return_value.fetch_fixtures_for_competition.return_value = {
            "matches": [],
            "status": {}
        }

        result = fetch_all_fixtures(
            start_date=datetime(2026, 11, 30, tzinfo=timezone.utc)
        )

        self.assertNotIn("hidden-by-id", result["raw_fixtures"])
        self.assertNotIn("custom-hidden-id", result["raw_fixtures"])
        self.assertIn("visible-cup", result["raw_fixtures"])


if __name__ == "__main__":
    unittest.main()
