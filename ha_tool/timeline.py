from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from datetime import datetime, timedelta

_GONE = {"unavailable", "unknown"}
# A restart brings entities back within minutes. A longer gap is a real outage and stays visible.
_MAX_GAP = timedelta(minutes=5)
# Integrations often report a wrong state first (a light is "off" before its group has loaded).
_SETTLE = timedelta(seconds=90)


@dataclass(frozen=True)
class Change:
    """An entity's state from `at` until the next change."""

    at: datetime
    state: str


def skip_restarts(changes: Iterable[Change]) -> list[Change]:
    """Drop short dropouts after which the entity settles back to the state it had before."""
    todo = list(changes)
    kept: list[Change] = []
    i = 0
    while i < len(todo):
        change = todo[i]
        if kept and change.state in _GONE:
            back = next((j for j in range(i, len(todo)) if todo[j].state not in _GONE), None)
            if back is not None and todo[back].at - change.at <= _MAX_GAP:
                settled = back
                while (
                    settled + 1 < len(todo)
                    and todo[settled + 1].state not in _GONE
                    and todo[settled + 1].at - todo[back].at <= _SETTLE
                ):
                    settled += 1
                if todo[settled].state == kept[-1].state:
                    i = settled + 1
                    continue
        if not kept or kept[-1].state != change.state:
            kept.append(change)
        i += 1
    return kept


def local_time(value: datetime | float | str) -> datetime:
    """A Home Assistant timestamp (epoch seconds or ISO 8601) in this machine's timezone."""
    if isinstance(value, int | float):
        return datetime.fromtimestamp(value).astimezone()
    if isinstance(value, str):
        value = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return value.astimezone()


_OFF = _GONE | {"off", "idle", "standby", "paused", "closed", "docked"}


def is_on(state: str) -> bool:
    """Whether a device in this state is doing something (a thermostat in "cool" is on)."""
    return state not in _OFF


def on_since(changes: Iterable[Change]) -> tuple[datetime, bool] | None:
    """When a device was last switched on, restarts ignored, or None if it is off.

    The flag is False when it was already on at the first change: then it has been on for longer.
    """
    kept = skip_restarts(changes)
    run = len(kept)
    while run and is_on(kept[run - 1].state):
        run -= 1
    return (kept[run].at, run > 0) if run < len(kept) else None
