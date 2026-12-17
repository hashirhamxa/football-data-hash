"""
wikipedia_adapter.py
Adapter for fetching upcoming and live fixtures from English Wikipedia competition
pages via MediaWiki's public parse API (used for competitions unavailable on ESPN,
such as ASEAN Club Championship).
"""

import json
import logging
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional, Tuple

from .base_adapter import BaseFixtureAdapter

logger = logging.getLogger("wikipedia_adapter")

USER_AGENT = "FootballEventsPipeline/1.0 (https://github.com/hashirhamxa/football-data-hash)"


def _iter_template_blocks(wikitext: str, template_name: str = "football box") -> List[Tuple[int, str]]:
    """Extracts balanced {{football box ... }} blocks with their character offsets."""
    results: List[Tuple[int, str]] = []
    pattern = re.compile(r"\{\{\s*" + re.escape(template_name) + r"\b", re.IGNORECASE)
    pos = 0
    n = len(wikitext)
    while pos < n:
        m = pattern.search(wikitext, pos)
        if not m:
            break
        start = m.start()
        depth = 0
        i = start
        end = -1
        while i < n - 1:
            two = wikitext[i:i + 2]
            if two == "{{":
                depth += 1
                i += 2
            elif two == "}}":
                depth -= 1
                i += 2
                if depth == 0:
                    end = i
                    break
            else:
                i += 1
        if end != -1:
            results.append((start, wikitext[start:end]))
            pos = end
        else:
            pos = m.end()
    return results


def _parse_template_params(block: str) -> Dict[str, str]:
    """Parses top-level |key = value pairs inside a MediaWiki template block."""
    inner = block[2:-2]
    params: Dict[str, str] = {}
    depth_braces = 0
    depth_brackets = 0
    parts: List[str] = []
    current: List[str] = []
    i = 0
    n = len(inner)
    while i < n:
        two = inner[i:i + 2]
        if two == "{{":
            depth_braces += 1
            current.append(two)
            i += 2
        elif two == "}}":
            depth_braces = max(0, depth_braces - 1)
            current.append(two)
            i += 2
        elif two == "[[":
            depth_brackets += 1
            current.append(two)
            i += 2
        elif two == "]]":
            depth_brackets = max(0, depth_brackets - 1)
            current.append(two)
            i += 2
        elif inner[i] == "|" and depth_braces == 0 and depth_brackets == 0:
            parts.append("".join(current))
            current = []
            i += 1
        else:
            current.append(inner[i])
            i += 1
    if current:
        parts.append("".join(current))

    for part in parts[1:]:
        if "=" not in part:
            continue
        k, v = part.split("=", 1)
        params[k.strip().lower()] = v.strip()
    return params


def _clean_wiki_text(raw: str) -> str:
    """Strips comments, inline templates, and wikilinks into plain display text."""
    if not raw:
        return ""
    text = re.sub(r"<!--[\s\S]*?-->", "", raw)
    text = re.sub(r"<ref[^>]*>[\s\S]*?</ref>|<ref[^/>]*/\s*>", "", text)
    # Iteratively remove nested helper templates like {{flagicon|THA}} or {{fbaicon|VIE}}
    for _ in range(3):
        text = re.sub(r"\{\{[^{}]*\}\}", "", text)
    # Replace [[Page|Label]] -> Label and [[Page]] -> Page
    text = re.sub(r"\[\[[^|\]]+\|([^\]]+)\]\]", r"\1", text)
    text = re.sub(r"\[\[([^\]]+)\]\]", r"\1", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _parse_start_date(date_val: str) -> Optional[Tuple[int, int, int]]:
    m = re.search(r"\{\{\s*Start date\s*\|\s*(\d{4})\s*\|\s*(\d{1,2})\s*\|\s*(\d{1,2})", date_val, re.IGNORECASE)
    if m:
        return (int(m.group(1)), int(m.group(2)), int(m.group(3)))
    return None


def _parse_utz_time(time_val: str) -> Optional[Tuple[int, int, int]]:
    """
    Parses {{UTZ|HH:MM|offset}} into (hour, minute, utc_offset_minutes).
    Supports integer offsets (e.g. '7', '+8', '-3') and half-hour offsets ('6:30').
    """
    m = re.search(r"\{\{\s*UTZ\s*\|\s*(\d{1,2}:\d{2})\s*\|\s*([^|}]+?)\s*(?:\||\}\})", time_val, re.IGNORECASE)
    if not m:
        return None
    hhmm = m.group(1).strip()
    offset_str = m.group(2).strip().replace("UTC", "").replace("+", "").strip()
    if not hhmm or not offset_str:
        return None
    try:
        h_str, min_str = hhmm.split(":", 1)
        hour, minute = int(h_str), int(min_str)
        sign = -1 if offset_str.startswith("-") else 1
        offset_abs = offset_str.lstrip("-")
        if ":" in offset_abs:
            oh, om = offset_abs.split(":", 1)
            offset_mins = sign * (int(oh) * 60 + int(om))
        else:
            offset_mins = sign * int(float(offset_abs) * 60)
        return (hour, minute, offset_mins)
    except Exception:
        return None


def _is_placeholder_team(name: str) -> bool:
    low = name.lower()
    placeholders = (
        "group a ", "group b ", "group c ", "group d ",
        "winner ", "runner-up", "third place", "fourth place",
        "loser ", "tbd", "tba",
    )
    return not name or any(low.startswith(p) or p.strip() in ("tbd", "tba") and low == p.strip() for p in placeholders)


class WikipediaFixtureAdapter(BaseFixtureAdapter):
    """
    Ingests upcoming and live fixtures from configured Wikipedia competition pages.
    """

    def __init__(self, timeout: int = 12):
        super().__init__(name="Wikipedia Public API")
        self.timeout = timeout
        self.api_url = "https://en.wikipedia.org/w/api.php"

    def fetch_page_wikitext(self, page_title: str, max_retries: int = 3) -> Optional[str]:
        query = urllib.parse.urlencode({
            "action": "parse",
            "page": page_title,
            "prop": "wikitext",
            "format": "json",
        })
        url = f"{self.api_url}?{query}"
        for attempt in range(max_retries):
            req = urllib.request.Request(
                url,
                headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
            )
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    wikitext = (data.get("parse") or {}).get("wikitext", {}).get("*")
                    return wikitext
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    return None
                logger.debug(f"HTTP {e.code} fetching Wikipedia page '{page_title}' (attempt {attempt + 1}/{max_retries})")
            except Exception as e:
                logger.debug(f"Error fetching Wikipedia page '{page_title}': {e} (attempt {attempt + 1}/{max_retries})")
        return None

    @staticmethod
    def _extract_heading_context(wikitext: str, offset: int) -> Tuple[str, Optional[str]]:
        """Derives nearest round/group headings preceding offset."""
        prefix = wikitext[:offset]
        headings = re.findall(r"^(={2,4})\s*([^=\n]+?)\s*\1\s*$", prefix, re.MULTILINE)
        round_name = "Group Stage"
        group_name: Optional[str] = None
        for level, title in headings:
            clean = _clean_wiki_text(title)
            low = clean.lower()
            if "group " in low:
                group_name = clean
                round_name = clean
            elif any(k in low for k in ("quarter-final", "semi-final", "final", "round", "matchday", "play-off")):
                round_name = clean
                group_name = None
        return round_name, group_name

    def parse_page_fixtures(
        self,
        wikitext: str,
        page_title: str,
        comp_id: str,
    ) -> List[Dict[str, Any]]:
        matches: List[Dict[str, Any]] = []
        default_round = "Knockout Stage" if "knockout" in page_title.lower() else "Group Stage"

        for offset, block in _iter_template_blocks(wikitext, "football box"):
            params = _parse_template_params(block)
            score_raw = _clean_wiki_text(params.get("score", ""))
            if re.search(r"\d+\s*[–\-−]\s*\d+", score_raw):
                continue

            ymd = _parse_start_date(params.get("date", ""))
            if not ymd:
                continue

            home_name = _clean_wiki_text(params.get("team1", ""))
            away_name = _clean_wiki_text(params.get("team2", ""))
            if _is_placeholder_team(home_name) or _is_placeholder_team(away_name):
                continue

            round_name, group_name = self._extract_heading_context(wikitext, offset)
            if not round_name:
                round_name = default_round

            utz = _parse_utz_time(params.get("time", ""))
            iso_utc = None
            date_str = f"{ymd[0]:04d}-{ymd[1]:02d}-{ymd[2]:02d}"
            time_status = "confirmed"

            if utz:
                hour, minute, offset_mins = utz
                dt_local = datetime(ymd[0], ymd[1], ymd[2], hour, minute, tzinfo=timezone.utc)
                dt_utc = dt_local - timedelta(minutes=offset_mins)
                iso_utc = dt_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
            else:
                time_status = "tbd"

            venue = _clean_wiki_text(params.get("stadium", "")) or None

            matches.append({
                "source_provider": "Wikipedia",
                "wiki_id": params.get("id") or f"{comp_id}-{date_str}-{home_name}-{away_name}",
                "event_name": f"{home_name} vs {away_name}",
                "iso_utc": iso_utc,
                "date_str": date_str,
                "time_status": time_status,
                "round": round_name,
                "group": group_name,
                "home_team": {"name": home_name, "logo_url": None},
                "away_team": {"name": away_name, "logo_url": None},
                "venue": venue,
            })

        return matches

    def fetch_fixtures_for_competition(
        self,
        competition: Dict[str, Any],
        start_date: datetime,
        days_ahead: int = 30,
    ) -> Dict[str, Any]:
        comp_id = competition["id"]
        comp_name = competition["name"]
        pages = competition.get("wikipedia_pages") or []

        if not pages or not competition.get("enabled", True):
            return {
                "status": {
                    "id": comp_id,
                    "name": comp_name,
                    "provider": "Wikipedia",
                    "status": "disabled" if not competition.get("enabled", True) else "no_wikipedia_pages",
                    "matches_count": 0,
                    "last_fetched": datetime.now(timezone.utc).isoformat(),
                },
                "matches": [],
            }

        window_start = start_date - timedelta(hours=4)
        window_end = start_date + timedelta(days=days_ahead + 1)

        all_matches: List[Dict[str, Any]] = []
        seen_keys = set()

        for page in pages:
            wikitext = self.fetch_page_wikitext(page)
            if not wikitext:
                continue
            for parsed in self.parse_page_fixtures(wikitext, page, comp_id):
                iso_utc = parsed.get("iso_utc")
                d_str = parsed.get("date_str")
                try:
                    if iso_utc:
                        dt = datetime.fromisoformat(iso_utc.replace("Z", "+00:00"))
                        if dt < window_start or dt > window_end:
                            continue
                    elif d_str:
                        d_obj = datetime.fromisoformat(d_str).replace(tzinfo=timezone.utc)
                        if d_obj.date() < start_date.date() or d_obj > window_end:
                            continue
                except Exception:
                    continue

                dedup_key = (
                    parsed["home_team"]["name"].lower(),
                    parsed["away_team"]["name"].lower(),
                    d_str,
                )
                if dedup_key not in seen_keys:
                    seen_keys.add(dedup_key)
                    all_matches.append(parsed)

        logger.info(f"Wikipedia Adapter fetched {len(all_matches)} upcoming matches for {comp_name}.")
        first_page_encoded = urllib.parse.quote(pages[0].replace(" ", "_"))
        return {
            "status": {
                "id": comp_id,
                "name": comp_name,
                "provider": "Wikipedia",
                "source_url": f"https://en.wikipedia.org/wiki/{first_page_encoded}",
                "logo_url": competition.get("logo_url"),
                "status": "available" if all_matches else "no_fixtures_in_window",
                "matches_count": len(all_matches),
                "last_fetched": datetime.now(timezone.utc).isoformat(),
            },
            "matches": all_matches,
        }
