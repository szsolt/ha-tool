import pytest

from ha_tool.cli import match_todo_items, pick_todo_list

STATES = [{"entity_id": "todo.shopping"}, {"entity_id": "light.x"}]


def test_the_only_list_needs_no_name():
    assert pick_todo_list(STATES, None) == "todo.shopping"
    assert pick_todo_list(STATES, "shopping") == "todo.shopping"
    with pytest.raises(RuntimeError, match="No to-do list"):
        pick_todo_list(STATES, "chores")
    with pytest.raises(RuntimeError, match="--list"):
        pick_todo_list([*STATES, {"entity_id": "todo.chores"}], None)


def test_a_name_means_the_open_item_before_a_done_one():
    items = [
        {"summary": "Milk", "uid": "old", "status": "completed"},
        {"summary": "Milk", "uid": "new", "status": "needs_action"},
    ]
    assert match_todo_items(items, ["milk"])[0]["uid"] == "new"
    assert match_todo_items(items, ["old"])[0]["uid"] == "old"
    with pytest.raises(RuntimeError, match="Not on the list: eggs"):
        match_todo_items(items, ["milk", "eggs"])
