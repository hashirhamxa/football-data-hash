"""
livescore_adapter.py
Adapter for fetching upcoming and live fixtures from LiveScore's public schedule API
(used for competitions not available on ESPN, such as Egyptian Premier League).
Endpoint:
- https://prod-public-api.livescore.com/v1/api/app/date/soccer/{YYYYMMDD}/0?countryCode=US&locale=en
"""

import json
import logging
import threading
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional

from .base_adapter import BaseFixtureAdapter

logger = logging.getLogger("livescore_adapter")

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
FINISHED_OR_CANCELLED_STATUSES = {"FT", "AP", "AET", "POSTP.", "CANC.", "ABAND.", "WO", "AWD"}


class LiveScoreFixtureAdapter(BaseFixtureAdapter):
    """
    Ingests upcoming and live football fixtures from LiveScore's public schedule API.
    Caches fetched daily payloads per instance to avoid duplicate network calls.
    """

    def __init__(self, timeout: int = 12, max_workers: int = 8):
        super().__init__(name="LiveScore Public API")
        self.timeout = timeout
        self.max_workers = max_workers
        self.base_url = "https://prod-public-api.livescore.com/v1/api/app/date/soccer"
        self.logo_cdn_base = "https://lsm-static-prod.livescore.com/high"
        self._date_cache: Dict[str, List[Dict[str, Any]]] = {}
        self._cache_lock = threading.Lock()

    def fetch_date_stages(self, date_yyyymmdd: str, max_retries: int = 3) -> List[Dict[str, Any]]:
        with self._cache_lock:
            if date_yyyymmdd in self._date_cache:
                return self._date_cache[date_yyyymmdd]

        url = f"{self.base_url}/{date_yyyymmdd}/0?countryCode=US&locale=en"
        stages: List[Dict[str, Any]] = []
        for attempt in range(max_retries):
            req = urllib.request.Request(
                url,
                headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
            )
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    stages = data.get("Stages") or []
                    break
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    break
                logger.debug(f"HTTP {e.code} fetching LiveScore date {date_yyyymmdd} (attempt {attempt + 1}/{max_retries})")
            except Exception as e:
                logger.debug(f"Error fetching LiveScore date {date_yyyymmdd}: {e} (attempt {attempt + 1}/{max_retries})")

        with self._cache_lock:
            self._date_cache[date_yyyymmdd] = stages
        return stages

    def _build_team_logo_url(self, img_path: Optional[str]) -> Optional[str]:
        if not img_path or not isinstance(img_path, str):
            return None
        clean = img_path.strip().lstrip("/")
        if not clean:
            return None
        if clean.startswith("http://") or clean.startswith("https://"):
            return clean
        return f"{self.logo_cdn_base}/{clean}"

    @staticmethod
    def _matches_stage(stage: Dict[str, Any], competition: Dict[str, Any]) -> bool:
        target_country = (competition.get("livescore_country_code") or "").strip().lower()
        target_comp_id = str(competition.get("livescore_comp_id") or "").strip()
        target_slugs = {s.strip().lower() for s in (competition.get("livescore_stage_slugs") or []) if s}

        stage_country = (stage.get("Ccd") or stage.get("Cnm") or "").strip().lower()
        if target_country and stage_country != target_country:
            return False

        stage_comp_id = str(stage.get("CompId") or "").strip()
        if target_comp_id and stage_comp_id == target_comp_id:
            return True

        stage_slug = (stage.get("CompUrlName") or stage.get("Scd") or "").strip().lower()
        if target_slugs and stage_slug in target_slugs:
            return True

        return False

    def parse_livescore_event(self, event: Dict[str, Any], stage: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        epr = event.get("Epr")
        eps = str(event.get("Eps") or "").strip()
        if epr == 2 or eps.upper() in FINISHED_OR_CANCELLED_STATUSES:
            return None

        esd = event.get("Esd")
        if not esd:
            return None
        esd_str = str(esd)
        if len(esd_str) < 12:
            return None

        try:
            dt_utc = datetime.strptime(esd_str[:14].ljust(14, "0"), "%Y%m%d%H%M%S").replace(tzinfo=timezone.utc)
        except ValueError:
            return None

        t1 = (event.get("T1") or [{}])[0]
        t2 = (event.get("T2") or [{}])[0]
        home_name = (t1.get("Nm") or "").strip()
        away_name = (t2.get("Nm") or "").strip()
        if not home_name or not away_name:
            return None

        ern = str(event.get("ErnInf") or "").strip()
        if ern.isdigit():
            round_name = f"Round {ern}"
        elif ern:
            round_name = ern
        else:
            round_name = stage.get("Snm") or "Regular Fixture"

        return {
            "source_provider": "LiveScore",
            "livescore_id": str(event.get("Eid") or ""),
            "event_name": f"{home_name} vs {away_name}",
            "iso_utc": dt_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "time_status": "confirmed",
            "round": round_name,
            "home_team": {
                "name": home_name,
                "abbreviation": t1.get("Abr"),
                "logo_url": self._build_team_logo_url(t1.get("Img")),
            },
            "away_team": {
                "name": away_name,
                "abbreviation": t2.get("Abr"),
                "logo_url": self._build_team_logo_url(t2.get("Img")),
            },
            "venue": None,
            "raw_data": event,
        }

    def fetch_fixtures_for_competition(
        self,
        competition: Dict[str, Any],
        start_date: datetime,
        days_ahead: int = 30,
    ) -> Dict[str, Any]:
        comp_id = competition["id"]
        comp_name = competition["name"]
        has_config = bool(competition.get("livescore_comp_id") or competition.get("livescore_stage_slugs"))

        if not has_config or not competition.get("enabled", True):
            return {
                "status": {
                    "id": comp_id,
                    "name": comp_name,
                    "provider": "LiveScore",
                    "status": "disabled" if not competition.get("enabled", True) else "no_livescore_config",
                    "matches_count": 0,
                    "last_fetched": datetime.now(timezone.utc).isoformat(),
                },
                "matches": [],
            }

        date_keys = [(start_date + timedelta(days=i)).strftime("%Y%m%d") for i in range(days_ahead + 1)]
        stages_by_date: Dict[str, List[Dict[str, Any]]] = {}

        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            future_map = {executor.submit(self.fetch_date_stages, dk): dk for dk in date_keys}
            for future in as_completed(future_map):
                dk = future_map[future]
                try:
                    stages_by_date[dk] = future.result() or []
                except Exception as e:
                    logger.debug(f"LiveScore date {dk} failed: {e}")

        all_matches: List[Dict[str, Any]] = []
        seen_ids = set()

        for dk in date_keys:
            for stage in stages_by_date.get(dk, []):
                if not self._matches_stage(stage, competition):
                    continue
                for ev in stage.get("Events") or []:
                    parsed = self.parse_livescore_event(ev, stage)
                    if not parsed:
                        continue
                    lid = parsed.get("livescore_id") or f"{parsed['event_name']}-{parsed['iso_utc']}"
                    if lid not in seen_ids:
                        seen_ids.add(lid)
                        all_matches.append(parsed)

        logger.info(f"LiveScore Adapter fetched {len(all_matches)} upcoming matches for {comp_name}.")
        country_slug = (competition.get("livescore_country_code") or "soccer").lower()
        stage_slug = (competition.get("livescore_stage_slugs") or [comp_id])[0]
        return {
            "status": {
                "id": comp_id,
                "name": comp_name,
                "provider": "LiveScore",
                "source_url": f"https://www.livescore.com/en/football/{country_slug}/{stage_slug}/",
                "logo_url": competition.get("logo_url"),
                "status": "available" if all_matches else "no_fixtures_in_window",
                "matches_count": len(all_matches),
                "last_fetched": datetime.now(timezone.utc).isoformat(),
            },
            "matches": all_matches,
        }
