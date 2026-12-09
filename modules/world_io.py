"""File I/O helpers for configuration loading, room display, and save/export."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any


def load_game_config(
    rooms_path: str | Path = "data/rooms.json",
    monsters_path: str | Path = "data/monsters.json",
    items_path: str | Path = "data/items.json",
) -> dict[str, dict[str, Any]]:
    """Load room, monster, and item configuration data from JSON files."""
    config: dict[str, dict[str, Any]] = {
        "rooms": {},
        "monsters": {},
        "items": {},
    }

    sources = {
        "rooms": Path(rooms_path),
        "monsters": Path(monsters_path),
        "items": Path(items_path),
    }

    for key, file_path in sources.items():
        try:
            with file_path.open("r", encoding="utf-8") as handle:
                data = json.load(handle)
            if isinstance(data, dict):
                config[key] = data
        except (OSError, json.JSONDecodeError) as exc:
            print(f"Warning: Could not load {key} from '{file_path}' ({exc}).")

    return config


def format_room_description(
    room_id: str,
    rooms_data: dict[str, dict[str, Any]],
    items_data: dict[str, dict[str, Any]] | None = None,
    monsters_data: dict[str, dict[str, Any]] | None = None,
) -> str:
    """Format a room's description, items, enemies, and exits for display."""
    room = rooms_data.get(room_id)
    if not room:
        return f"[Unknown location: '{room_id}']"

    items_catalog = items_data or {}
    monsters_catalog = monsters_data or {}

    name = room.get("name", room_id.replace("_", " ").title())
    description = room.get("description", "Nothing notable can be seen here.")
    exits = room.get("exits", {})
    room_items = room.get("items", [])
    room_monsters = room.get("monsters", [])

    lines = [
        f"=== {name} ===",
        description,
    ]

    if room_items:
        item_names = [
            items_catalog.get(item_id, {}).get("name", item_id)
            for item_id in room_items
        ]
        lines.append(f"Items here: {', '.join(item_names)}")

    if room_monsters:
        monster_names = [
            monsters_catalog.get(mon_id, {}).get("name", mon_id)
            for mon_id in room_monsters
        ]
        lines.append(f"Enemies spotted: {', '.join(monster_names)}")

    if exits:
        exit_items = [f"{direction} -> {dest}" for direction, dest in exits.items()]
        lines.append(f"Exits: {', '.join(exit_items)}")
    else:
        lines.append("Exits: None")

    return "\n".join(lines)


def parse_save_file(
    save_path: str | Path = "data/save_game.json",
) -> dict[str, Any] | None:
    """Load saved game state from a JSON file, or return None if unavailable."""
    path = Path(save_path)
    if not path.exists():
        return None

    try:
        with path.open("r", encoding="utf-8") as handle:
            save_data = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Warning: Failed to read save file '{path}' ({exc}).")
        return None

    if not isinstance(save_data, dict):
        print(f"Warning: Invalid save file format in '{path}'.")
        return None

    save_data.setdefault("current_node", "taproom")
    save_data.setdefault("player_hp", 20)
    save_data.setdefault("max_hp", 20)
    save_data.setdefault("inventory", [])
    save_data.setdefault("event_log", [])

    return save_data


def export_game_session(
    session_data: dict[str, Any],
    output_path: str | Path = "data/adventure_summary.txt",
) -> Path:
    """Write the completed adventure summary and event log to a text file."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    player_hp = session_data.get("player_hp", 0)
    max_hp = session_data.get("max_hp", 20)
    current_node = session_data.get("current_node", "unknown")
    inventory = session_data.get("inventory", [])
    events = session_data.get("event_log", [])

    inv_text = ", ".join(inventory) if inventory else "Empty"

    lines = [
        "UNDER THE BREWERY FLOOR - ADVENTURE SUMMARY",
        f"Exported: {timestamp}",
        "-" * 44,
        f"Final Location: {current_node}",
        f"Final HP: {player_hp}/{max_hp}",
        f"Inventory: {inv_text}",
        "-" * 44,
        "Adventure & Combat Log:",
    ]

    if events:
        for idx, entry in enumerate(events, start=1):
            lines.append(f"  {idx}. {entry}")
    else:
        lines.append("  (No events recorded.)")

    with path.open("w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")

    return path

    for key, file_path in sources.items():
        try:
            with file_path.open("r", encoding="utf-8") as handle:
                data = json.load(handle)
            if isinstance(data, dict):
                config[key] = data
        except (OSError, json.JSONDecodeError) as exc:
            print(f"Warning: Could not load {key} from '{file_path}' ({exc}).")

    return config


def format_room_description(
    room_id: str,
    rooms_data: dict[str, dict[str, Any]],
    items_data: dict[str, dict[str, Any]] | None = None,
    monsters_data: dict[str, dict[str, Any]] | None = None,
) -> str:
    """Format room descriptions, items, enemies, and exits for display."""
    room = rooms_data.get(room_id)
    if not room:
        return f"[Unknown location: '{room_id}']"

    items_catalog = items_data or {}
    monsters_catalog = monsters_data or {}

    name = room.get("name", room_id.replace("_", " ").title())
    description = room.get("description", "Nothing notable can be seen here.")
    exits = room.get("exits", {})
    room_items = room.get("items", [])
    room_monsters = room.get("monsters", [])

    lines = [
        f"=== {name} ===",
        description,
    ]

    if room_items:
        formatted_items = [
            items_catalog.get(item_id, {}).get("name", item_id)
            for item_id in room_items
        ]
        lines.append(f"Items here: {', '.join(formatted_items)}")

    if room_monsters:
        formatted_monsters = [
            monsters_catalog.get(mon_id, {}).get("name", mon_id)
            for mon_id in room_monsters
        ]
        lines.append(f"Enemies spotted: {', '.join(formatted_monsters)}")

    if exits:
        exit_list = [f"{direction} -> {dest}" for direction, dest in exits.items()]
        lines.append(f"Exits: {', '.join(exit_list)}")
    else:
        lines.append("Exits: None")

    return "\n".join(lines)


def parse_save_file(save_path: str | Path = "data/save_game.json") -> dict[str, Any] | None:
    """Load saved game data from a file."""
    path = Path(save_path)
    if not path.exists():
        return None

    try:
        with path.open("r", encoding="utf-8") as handle:
            save_data = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Warning: Failed to read save file '{path}' ({exc}).")
        return None

    if not isinstance(save_data, dict):
        print(f"Warning: Invalid save file format in '{path}'.")
        return None

    save_data.setdefault("current_node", "taproom")
    save_data.setdefault("player_hp", 20)
    save_data.setdefault("max_hp", 20)
    save_data.setdefault("inventory", [])
    save_data.setdefault("event_log", [])

    return save_data


def export_game_session(
    session_data: dict[str, Any],
    output_path: str | Path = "data/adventure_summary.txt",
) -> Path:
    """Save the completed adventure summary and event log to a file."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    player_hp = session_data.get("player_hp", 0)
    max_hp = session_data.get("max_hp", 20)
    current_node = session_data.get("current_node", "unknown")
    inventory = session_data.get("inventory", [])
    events = session_data.get("event_log", [])

    inv_text = ", ".join(inventory) if inventory else "Empty"

    lines = [
        "UNDER THE BREWERY FLOOR - ADVENTURE SUMMARY",
        f"Exported: {timestamp}",
        "-" * 44,
        f"Final Location: {current_node}",
        f"Final HP: {player_hp}/{max_hp}",
        f"Inventory: {inv_text}",
        "-" * 44,
        "Adventure & Combat Log:",
    ]

    if events:
        for idx, entry in enumerate(events, start=1):
            lines.append(f"  {idx}. {entry}")
    else:
        lines.append("  (No events recorded.)")

    with path.open("w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")

    return path
