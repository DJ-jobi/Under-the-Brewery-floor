"""Pytest unit tests for project.py."""

import json
from project import (
    apply_outcome,
    build_hp_bar,
    build_story_data,
    calculate_combat_damage,
    export_game_session,
    generate_character_summary,
    get_valid_choice,
    load_game_config,
    parse_save_file,
    render_screen,
    update_inventory,
)


def test_update_inventory():
    inv = ["Dagger"]
    assert update_inventory(inv, "Health Potion", "add") == ["Dagger", "Health Potion"]
    assert update_inventory(inv, "Health Potion", "add") == ["Dagger", "Health Potion"]
    assert update_inventory(inv, "Dagger", "remove") == ["Health Potion"]


def test_calculate_combat_damage():
    assert calculate_combat_damage(8, 3) == 5
    assert calculate_combat_damage(2, 5) == 0


def test_generate_character_summary():
    result = generate_character_summary(15, 20, ["Dagger", "Health Potion"])
    assert "HP: 15/20" in result
    assert "Inventory: Dagger, Health Potion" in result


def test_load_game_config(tmp_path):
    r_file = tmp_path / "rooms.json"
    m_file = tmp_path / "monsters.json"
    i_file = tmp_path / "items.json"
    r_file.write_text(json.dumps({"taproom": {"name": "Taproom"}}), encoding="utf-8")
    m_file.write_text(json.dumps({"cellar_rat": {"name": "Giant Cellar Rat"}}), encoding="utf-8")
    i_file.write_text(json.dumps({"dagger": {"name": "Dagger"}}), encoding="utf-8")

    cfg = load_game_config(r_file, m_file, i_file)
    assert cfg["rooms"]["taproom"]["name"] == "Taproom"
    assert cfg["monsters"]["cellar_rat"]["name"] == "Giant Cellar Rat"


def test_parse_save_file(tmp_path):
    assert parse_save_file(tmp_path / "missing.json") is None
    save_file = tmp_path / "save.json"
    save_file.write_text(json.dumps({"current_node": "rat_cellar", "player_hp": 17}), encoding="utf-8")
    data = parse_save_file(save_file)
    assert data is not None
    assert data["current_node"] == "rat_cellar"
    assert data["player_hp"] == 17


def test_export_game_session(tmp_path):
    out = tmp_path / "summary.txt"
    export_game_session(
        {
            "current_node": "ending_win",
            "player_hp": 12,
            "max_hp": 20,
            "inventory": ["Dagger", "Lich's Crown"],
            "event_log": ["Defeated the Lich Brewmaster"],
        },
        output_path=out,
    )
    text = out.read_text(encoding="utf-8")
    assert "Final Location: ending_win" in text
    assert "Final HP: 12/20" in text


def test_build_hp_bar():
    assert build_hp_bar(20, 20) == "[██████████] 20/20"
    assert build_hp_bar(10, 20) == "[█████░░░░░] 10/20"
    assert build_hp_bar(0, 20) == "[░░░░░░░░░░] 0/20"


def test_render_screen(capsys):
    node = ["Test Room", "A dark room.", ["Go north"], ["north"]]
    render_screen(node, "Entered room", ["Dagger"], 18, 20)
    captured = capsys.readouterr().out
    assert "Location: Test Room" in captured
    assert "1. Go north" in captured


def test_get_valid_choice(monkeypatch):
    inputs = iter(["abc", "5", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert get_valid_choice(["Option A", "Option B"]) == 1


def test_build_story_data():
    nodes, outcomes = build_story_data()
    assert "start" in nodes
    assert "rat_cellar" in nodes
    assert "skeleton_chamber" in nodes
    assert "rat_fight" in outcomes


def test_apply_outcome():
    _, outcomes = build_story_data()
    inv = ["Dagger"]
    next_node, hp, log = apply_outcome(
        "rat_fight", "rat_cellar", "", inv, 20, 20, outcomes
    )
    assert next_node == "skeleton_chamber"
    assert hp == 17  # 20 - (5 - 2)
    assert "Giant Cellar Rat" in log
