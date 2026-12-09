"""Tests for configuration loading, room formatting, and save/export helpers."""

import json
from modules.world_io import (
    export_game_session,
    format_room_description,
    load_game_config,
    parse_save_file,
)


def test_load_and_format_room(tmp_path):
    rooms_file = tmp_path / "rooms.json"
    monsters_file = tmp_path / "monsters.json"
    items_file = tmp_path / "items.json"

    rooms_file.write_text(
        json.dumps({
            "cellar": {
                "name": "Sub-Brewery Cellar",
                "description": "Dark and damp.",
                "exits": {"up": "taproom"},
                "items": ["ale_flask"],
                "monsters": ["rat"],
            }
        }),
        encoding="utf-8",
    )
    monsters_file.write_text(
        json.dumps({"rat": {"name": "Cellar Rat"}}),
        encoding="utf-8",
    )
    items_file.write_text(
        json.dumps({"ale_flask": {"name": "Stale Ale Flask"}}),
        encoding="utf-8",
    )

    cfg = load_game_config(rooms_file, monsters_file, items_file)
    formatted = format_room_description(
        "cellar", cfg["rooms"], cfg["items"], cfg["monsters"]
    )

    assert "Sub-Brewery Cellar" in formatted
    assert "Stale Ale Flask" in formatted
    assert "Cellar Rat" in formatted
    assert "up -> taproom" in formatted


def test_parse_missing_save_and_export_session(tmp_path):
    assert parse_save_file(tmp_path / "does_not_exist.json") is None

    out_file = export_game_session(
        {
            "current_node": "cellar",
            "player_hp": 15,
            "max_hp": 20,
            "inventory": ["Dagger"],
            "event_log": ["Entered cellar", "Defeated rat"],
        },
        output_path=tmp_path / "summary.txt",
    )

    content = out_file.read_text(encoding="utf-8")
    assert "Final HP: 15/20" in content
    assert "Defeated rat" in content
