"""Память между запусками: отправленный дайджест и его строки.

Дневной список хранится целиком, а не пересобирается из календаря: как только
серия выходит, Shikimori переводит тайтл на следующую, и к вечеру список тает
прямо на глазах. Команде «сегодня» и поиску раздач он нужен весь день.
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

from .shikimori import Episode, News
from .torrents import Release

log = logging.getLogger(__name__)


@dataclass
class Watched:
    """Строка дневного списка: серия и найденные к ней раздачи."""

    key: str
    day: date
    title: str
    romaji: str
    episode: int
    aired: datetime
    url: str
    releases: list[Release]
    total: int = 0
    # Раздачи предыдущей серии: их показываем, пока к свежей ничего нет.
    previous: list[Release] = field(default_factory=list)
    previous_episode: int = 0

    @property
    def titles(self) -> list[str]:
        return [name for name in (self.romaji, self.title) if name]

    @property
    def anime_id(self) -> str:
        """Тайтл без номера серии — по нему ищется предыдущая серия."""
        return self.key.split(":")[0]

    @property
    def kinds(self) -> set[str]:
        return {release.kind for release in self.releases}

    def to_episode(self) -> Episode:
        """Обратно в Episode — чтобы дайджест собирался одним и тем же кодом."""
        anime_id = int(self.key.split(":")[0]) if self.key.split(":")[0].isdigit() else 0
        return Episode(anime_id, self.title, self.episode, self.aired,
                       0.0, self.url, self.romaji, self.total)

    def as_dict(self) -> dict:
        return {
            "day": self.day.isoformat(),
            "title": self.title,
            "romaji": self.romaji,
            "episode": self.episode,
            "aired": self.aired.isoformat(),
            "url": self.url,
            "total": self.total,
            "releases": [release.as_dict() for release in self.releases],
            "previous": [release.as_dict() for release in self.previous],
            "previous_episode": self.previous_episode,
        }


class State:
    def __init__(self, path: str | Path):
        self._path = Path(path)
        self._data: dict = {}
        if self._path.exists():
            try:
                self._data = json.loads(self._path.read_text(encoding="utf-8"))
            except (OSError, ValueError) as exc:
                # Битый файл не повод падать: хуже дубля дайджеста только
                # бот, который не запускается вообще.
                log.warning("Состояние не прочиталось (%s), начинаем с нуля", exc)
        if not isinstance(self._data.get("watch"), dict):
            self._data["watch"] = {}

    # --- дайджест ---

    @property
    def last_digest(self) -> date | None:
        raw = self._data.get("last_digest")
        try:
            return date.fromisoformat(raw) if raw else None
        except ValueError:
            return None

    def _today_digest(self) -> dict:
        """Снимок последнего дайджеста, если он относится к нему же.

        После смены дня старый снимок нам чужой: править вчерашнее сообщение
        уже нельзя, и подставлять из него блоки в новое — тем более.
        """
        digest = self._data.get("digest") or {}
        day = self.last_digest.isoformat() if self.last_digest else None
        return digest if digest.get("day") == day else {}

    @property
    def digest_news(self) -> list[News]:
        """Новости того же снимка: при правке сообщения они меняться не должны."""
        out = []
        for raw in self._today_digest().get("news", []):
            try:
                out.append(News.from_dict(raw))
            except (KeyError, TypeError, ValueError):
                continue
        return out

    @property
    def digest_season(self) -> str:
        """Сезонный блок того же снимка — он тоже не должен меняться в правках."""
        return str(self._today_digest().get("season") or "")

    def digest_stage(self, day: date) -> int:
        """Этап ежедневной отправки: 0 — не начинали, 1–3 — посты отправлены."""
        progress = self._data.get("digest_progress") or {}
        if not isinstance(progress, dict) or progress.get("day") != day.isoformat():
            return 0
        try:
            return max(0, min(3, int(progress.get("stage", 0))))
        except (TypeError, ValueError):
            return 0

    def digest_progress_content(self, day: date) -> tuple[list[News], str]:
        progress = self._data.get("digest_progress") or {}
        if not isinstance(progress, dict) or progress.get("day") != day.isoformat():
            return [], ""
        news = []
        for raw in progress.get("news") or []:
            try:
                news.append(News.from_dict(raw))
            except (KeyError, TypeError, ValueError):
                continue
        return news, str(progress.get("season") or "")

    def digest_profiles_sent(self, day: date) -> int:
        progress = self._data.get("digest_progress") or {}
        if not isinstance(progress, dict) or progress.get("day") != day.isoformat():
            return 0
        try:
            return max(0, int(progress.get("profiles_sent", 0)))
        except (TypeError, ValueError):
            return 0

    def mark_digest_progress(
        self, day: date, stage: int, news: list[News] | None = None, season: str = "",
        profiles_sent: int = 0,
    ) -> None:
        self._data["digest_progress"] = {
            "day": day.isoformat(),
            "stage": stage,
            "news": [item.as_dict() for item in (news or [])],
            "season": season,
            "profiles_sent": profiles_sent,
        }

    def mark_digest(self, day: date, news: list[News] | None = None, season: str = "") -> None:
        self._data["last_digest"] = day.isoformat()
        self._data["digest"] = {
            "day": day.isoformat(),
            "news": [item.as_dict() for item in (news or [])],
            "season": season,
        }
        self._data.pop("digest_progress", None)

    # --- строки дневного списка ---

    def watching(self, day: date | None = None) -> list[Watched]:
        out = []
        for key, raw in dict(self._data["watch"]).items():
            try:
                out.append(Watched(
                    key=key,
                    day=date.fromisoformat(raw["day"]),
                    title=raw["title"],
                    romaji=raw.get("romaji", ""),
                    episode=int(raw["episode"]),
                    aired=datetime.fromisoformat(raw["aired"]),
                    url=raw.get("url", ""),
                    total=int(raw.get("total") or 0),
                    releases=[Release.from_dict(item) for item in raw.get("releases", [])],
                    previous=[Release.from_dict(item) for item in raw.get("previous", [])],
                    previous_episode=int(raw.get("previous_episode") or 0),
                ))
            except (KeyError, TypeError, ValueError):
                log.warning("Выбрасываю непонятную запись слежения: %s", key)
                self._data["watch"].pop(key, None)

        if day is not None:
            out = [item for item in out if item.day == day]
        out.sort(key=lambda item: item.aired)
        return out

    def watch(self, episode: Episode, day: date) -> bool:
        """Ставит серию в дневной список. False — такая уже есть."""
        if episode.key in self._data["watch"]:
            return False
        self._data["watch"][episode.key] = Watched(
            key=episode.key, day=day, title=episode.title, romaji=episode.romaji,
            episode=episode.episode, aired=episode.at, url=episode.url,
            total=episode.total, releases=[],
        ).as_dict()
        return True

    def add_release(self, key: str, release: Release) -> None:
        entry = self._data["watch"].get(key)
        if entry is None:
            return
        found = entry.setdefault("releases", [])
        if all(item.get("kind") != release.kind for item in found):
            found.append(release.as_dict())

    def set_previous(self, key: str, episode: int, releases: list[Release]) -> None:
        """Запоминает раздачи предыдущей серии — как замену, пока нет свежих."""
        entry = self._data["watch"].get(key)
        if entry is None:
            return
        entry["previous"] = [release.as_dict() for release in releases]
        entry["previous_episode"] = episode

    def unwatch(self, key: str) -> None:
        self._data["watch"].pop(key, None)

    # --- вышедшие из беседы ---
    #
    # Список нужен на случай, если ВКонтакте всё же пустит вышедшего обратно:
    # тогда бот узнает своего и исключит повторно. Приглашённого админом
    # из списка убираем — его вернули намеренно.

    def mark_left(self, user_id: int, when: datetime) -> None:
        self._data.setdefault("left", {})[str(user_id)] = when.isoformat()

    def has_left(self, user_id: int) -> bool:
        return str(user_id) in (self._data.get("left") or {})

    def forget_left(self, user_id: int) -> None:
        (self._data.get("left") or {}).pop(str(user_id), None)

    def save(self) -> None:
        try:
            self._path.parent.mkdir(parents=True, exist_ok=True)
            self._path.write_text(
                json.dumps(self._data, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
        except OSError as exc:
            log.warning("Состояние не сохранилось: %s", exc)
