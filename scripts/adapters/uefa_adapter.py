"""
uefa_adapter.py
Adapter for fetching upcoming and live fixtures from UEFA's official public Match API
(used for competitions not available on ESPN, such as UEFA Youth League).
Endpoint:
- https://match.uefa.com/v5/matches?competitionId={id}&offset=0&limit=100&status=UPCOMING,LIVE
"""

import json
import logging
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional

from .base_adapter import BaseFixtureAdapter

logger = logging.getLogger("uefa_adapter")

UEFA_USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15",
]


class UEFAFixtureAdapter(BaseFixtureAdapter):
    """
    Ingests upcoming and live football fixtures from UEFA's public match API.
    """

    def __init__(self, timeout: int = 12):
        super().__init__(name="UEFA Public API")
        self.timeout = timeout
        self.base_url = "https://match.uefa.com/v5/matches"

    def fetch_matches_page(self, url: str, max_retries: int = 3) -> Optional[List[Dict[str, Any]]]:
        """Fetches a page of matches from UEFA v5 API with retries."""
        for attempt in range(max_retries):
            ua = UEFA_USER_AGENTS[attempt % len(UEFA_USER_AGENTS)]
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": ua,
                    "Accept": "application/json, text/plain, */*",
                },
            )
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    if isinstance(data, list):
                        return data
                    return []
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    return []
                logger.debug(f"HTTP {e.code} fetching {url} (attempt {attempt + 1}/{max_retries})")
            except Exception as e:
                logger.debug(f"Error fetching {url}: {e} (attempt {attempt + 1}/{max_retries})")
        return None

    @staticmethod
    def _extract_team_name(team: Dict[str, Any]) -> Optional[str]:
        translations = team.get("translations") or {}
        for key in ("displayOfficialName", "displayName", "shortName"):
            name = (translations.get(key) or {}).get("EN")
            if name and str(name).strip():
                return str(name).strip()
        intl = team.get("internationalName")
        return str(intl).strip() if intl and str(intl).strip() else None

    def parse_uefa_match(self, match: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Parses a single UEFA v5 match JSON object into the intermediate fixture format."""
        status = (match.get("status") or "").upper()
        if status in ("FINISHED", "CANCELLED", "POSTPONED", "SUSPENDED"):
            return None

        kickoff = match.get("kickOffTime") or {}
        iso_utc = kickoff.get("dateTime")
        if not iso_utc:
            return None

        home_raw = match.get("homeTeam") or {}
        away_raw = match.get("awayTeam") or {}

        home_name = self._extract_team_name(home_raw)
        away_name = self._extract_team_name(away_raw)
        if not home_name or not away_name:
            return None

        round_info = match.get("round") or {}
        round_name = (
            (round_info.get("metaData") or {}).get("name")
            or round_info.get("type")
            or "Regular Fixture"
        )
        if not round_name:
            round_name = "Regular Fixture"

        # Leave logo_url unset so LogoResolver resolves via local indexed GitHub crests
        # rather than img.uefa.com URLs (which frequently time out).
        return {
            "source_provider": "UEFA",
            "uefa_id": match.get("id"),
            "event_name": f"{home_name} vs {away_name}",
            "iso_utc": iso_utc,
            "time_status": "confirmed",
            "round": round_name,
            "home_team": {
                "name": home_name,
                "logo_url": None,
            },
            "away_team": {
                "name": away_name,
                "logo_url": None,
            },
            "venue": (match.get("stadium") or {}).get("translations", {}).get("name", {}).get("EN"),
            "raw_data": match,
        }

    def fetch_fixtures_for_competition(
        self,
        competition: Dict[str, Any],
        start_date: datetime,
        days_ahead: int = 30
    ) -> Dict[str, Any]:
        """Fetches upcoming/live fixtures for a UEFA competition across the date window."""
        uefa_id = competition.get("uefa_competition_id")
        comp_id = competition["id"]
        comp_name = competition["name"]

        if not uefa_id or not competition.get("enabled", True):
            return {
                "status": {
                    "id": comp_id,
                    "name": comp_name,
                    "provider": "UEFA",
                    "status": "disabled" if not competition.get("enabled", True) else "no_uefa_id",
                    "matches_count": 0,
                    "last_fetched": datetime.now(timezone.utc).isoformat(),
                },
                "matches": [],
            }

        from_str = start_date.strftime("%Y-%m-%d")
        to_str = (start_date + timedelta(days=days_ahead)).strftime("%Y-%m-%d")

        all_matches: List[Dict[str, Any]] = []
        seen_ids = set()
        page_size = 100

        for page in range(5):
            offset = page * page_size
            url = (
                f"{self.base_url}?competitionId={uefa_id}"
                f"&offset={offset}&limit={page_size}&status=UPCOMING,LIVE"
                f"&fromDate={from_str}&toDate={to_str}"
            )
            batch = self.fetch_matches_page(url)
            if not batch:
                break

            for raw_match in batch:
                parsed = self.parse_uefa_match(raw_match)
                if not parsed:
                    continue
                mid = parsed.get("uefa_id")
                if mid and mid in seen_ids:
                    continue
                if mid:
                    seen_ids.add(mid)
                all_matches.append(parsed)

            if len(batch) < page_size:
                break

        logger.info(f"UEFA Adapter fetched {len(all_matches)} upcoming matches for {comp_name} (competitionId={uefa_id}).")

        return {
            "status": {
                "id": comp_id,
                "name": comp_name,
                "provider": "UEFA",
                "uefa_competition_id": str(uefa_id),
                "source_url": f"{self.base_url}?competitionId={uefa_id}",
                "logo_url": competition.get("logo_url"),
                "status": "available" if all_matches else "no_fixtures_in_window",
                "matches_count": len(all_matches),
                "last_fetched": datetime.now(timezone.utc).isoformat(),
            },
            "matches": all_matches,
        }
