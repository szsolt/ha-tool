from datetime import datetime, timedelta

from ha_tool.timeline import Change, on_since, skip_restarts
from ha_tool.timeparse import parse_time


def changes(*rows: tuple[str, str]) -> list[Change]:
    return [Change(datetime.fromisoformat(f"2026-12-23T{at}+00:00"), s) for at, s in rows]


def states(rows: list[Change]) -> list[tuple[str, str]]:
    return [(f"{c.at:%H:%M:%S}", c.state) for c in rows]


def test_restarts_with_a_wrong_first_state_disappear():
    light = changes(
        ("06:53:21", "off"),
        ("21:05:17", "on"),
        ("21:43:02", "unavailable"),
        ("21:43:40", "off"),
        ("21:44:25", "on"),
        ("21:53:01", "unavailable"),
        ("21:53:26", "off"),
        ("21:54:05", "on"),
    )
    assert states(skip_restarts(light)) == [("06:53:21", "off"), ("21:05:17", "on")]


def test_a_long_outage_and_a_real_change_stay():
    light = changes(
        ("20:22:31", "on"),
        ("20:43:35", "unavailable"),
        ("23:27:34", "on"),
        ("23:40:00", "unavailable"),
        ("23:40:30", "off"),
    )
    assert skip_restarts(light) == light


def test_a_time_without_a_zone_is_local():
    parsed = parse_time("2026-12-24T07:30:00")
    assert parsed.utcoffset() == timedelta(0)
    assert parsed.astimezone().replace(tzinfo=None) == datetime(2026, 12, 24, 7, 30)


def test_on_since_spans_modes_and_restarts():
    ac = changes(
        ("06:00:00", "off"),
        ("07:00:00", "cool"),
        ("07:43:00", "unavailable"),
        ("07:43:30", "off"),
        ("07:44:00", "cool"),
        ("09:00:00", "dry"),
    )
    assert on_since(ac) == (ac[1].at, True)
    assert on_since(ac[1:]) == (ac[1].at, False)
    assert on_since(ac[:1]) is None
