"""Pytest test suite for world configuration, formatting, and save/export."""

import json
from pathlib import Path

from modules.world_io import (
    export_game_session,
    format_room_description,
    load_game_config,
    parse_save_file,
)


def test_load_game_config(tmp_path: Path) -> None:
    """Verify rooms, monsters, and items load properly from JSON files."""
    rooms_file = tmp_path / "rooms.json"
    monsters_file = tmp_path / "monsters.json"
    items_file = tmp_path / "items.json"

    rooms_file.write_text(
        json.dumps({"taproom": {"name": "Taproom", "description": "Old room."}}),
        encoding="utf-8",
    )
    monsters_file.write_text(
        json.dumps({"rat": {"name": "Cellar Rat"}}),
        encoding="utf-8",
    )
    items_file.write_text(
        json.dumps({"ale_flask": {"name": "Ale Flask"}}),
        encoding="utf-8",
    )

    cfg = load_game_config(rooms_file, monsters_file, items_file)
    assert cfg["rooms"]["taproom"]["name"] == "Taproom"
    assert cfg["monsters"]["rat"]["name"] == "Cellar Rat"
    assert cfg["items"]["ale_flask"]["name"] == "Ale Flask"


def test_format_room_description() -> None:
    """Verify room formatting includes title, description, items, enemies, and exits."""
    rooms = {
        "cellar": {
            "name": "Sub-Brewery Cellar",
            "description": "Damp stone floor.",
            "exits": {"up": "taproom"},
            "items": ["ale_flask"],
            "monsters": ["rat"],
        }
    }
    items = {"ale_flask": {"name": "Stale Ale Flask"}}
    monsters = {"rat": {"name": "Giant Cellar Rat"}}

    output = format_room_description("cellar", rooms, items, monsters)
    assert "Sub-Brewery Cellar" in output
    assert "Damp stone floor." in output
    assert "Stale Ale Flask" in output
    assert "Giant Cellar Rat" in output
    assert "up -> taproom" in output


def test_parse_save_file(tmp_path: Path) -> None:
    """Verify missing save files return None and valid save files load state."""
    missing = tmp_path / "missing.json"
    assert parse_save_file(missing) is None

    save_file = tmp_path / "save.json"
    save_file.write_text(
        json.dumps({"current_node": "vault", "player_hp": 14}),
        encoding="utf-8",
    )
    loaded = parse_save_file(save_file)
    assert loaded is not None
    assert loaded["current_node"] == "vault"
    assert loaded["player_hp"] == 14
    assert loaded["max_hp"] == 20


def test_export_game_session(tmp_path: Path) -> None:
    """Verify session summary text file is created with expected details."""
    out_file = tmp_path / "summary.txt"
    session = {
        "current_node": "cellar",
        "player_hp": 18,
        "max_hp": 20,
        "inventory": ["Dagger"],
        "event_log": ["Entered cellar"],
    }

    written_path = export_game_session(session, output_path=out_file)
    text = written_path.read_text(encoding="utf-8")
    assert "Final Location: cellar" in text
    assert "Final HP: 18/20" in text
    assert "Dagger" in text
    assert "Entered cellar" in text
