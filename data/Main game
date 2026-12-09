"""Under the Brewery Floor — Text-Based RPG."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any


# =====================================================================
# TEAMMATE 1 FUNCTIONS: Inventory, Combat & Character Summary
# =====================================================================

def update_inventory(inventory: list[str], item: str, action: str) -> list[str]:
    """Adds or removes items from the player's inventory."""
    if action == "add":
        if item not in inventory:
            inventory.append(item)
    elif action == "remove":
        if item in inventory:
            inventory.remove(item)
    return inventory


def calculate_combat_damage(attack_power: int, defense: int) -> int:
    """Calculates combat damage after defense reduction."""
    damage = attack_power - defense
    if damage < 0:
        damage = 0
    return damage


def generate_character_summary(player_hp: int, max_hp: int, inventory: list[str]) -> str:
    """Creates a summary of player statistics."""
    inventory_display = ", ".join(inventory) if inventory else "None"
    return (
        f"HP: {player_hp}/{max_hp}\n"
        f"Inventory: {inventory_display}"
    )


# =====================================================================
# TEAMMATE 2 FUNCTIONS: File I/O, Config & Save/Export
# =====================================================================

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
        except (OSError, json.JSONDecodeError):
            pass
    return config


def parse_save_file(save_path: str | Path = "data/save_game.json") -> dict[str, Any] | None:
    """Load saved game state from a JSON file, or return None if unavailable."""
    path = Path(save_path)
    if not path.exists():
        return None
    try:
        with path.open("r", encoding="utf-8") as handle:
            save_data = json.load(handle)
    except (OSError, json.JSONDecodeError):
        return None

    if not isinstance(save_data, dict):
        return None

    save_data.setdefault("current_node", "start")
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


# =====================================================================
# YOUR ENGINE FUNCTIONS: UI Bar, Screen Renderer, Input & Story Engine
# =====================================================================

def build_hp_bar(player_hp: int, max_hp: int) -> str:
    """Builds a visual 10-slot HP bar string."""
    bar_width = 10
    filled_char = "█"
    empty_char = "░"

    if max_hp <= 0:
        return f"[{empty_char * bar_width}] 0/0"

    if player_hp < 0:
        player_hp = 0
    elif player_hp > max_hp:
        player_hp = max_hp

    filled = (player_hp * bar_width) // max_hp
    empty = bar_width - filled
    return f"[{filled_char * filled}{empty_char * empty}] {player_hp}/{max_hp}"


def render_screen(
    current_node: list[Any],
    last_log: str,
    inventory: list[str],
    player_hp: int,
    max_hp: int,
) -> None:
    """Prints the current location, HP bar, inventory, log, and choices."""
    print("=" * 40)
    print(f"Location: {current_node[0]}")
    print(f"HP: {build_hp_bar(player_hp, max_hp)}")

    if len(inventory) > 0:
        print(f"Inventory: {', '.join(inventory)}")
    else:
        print("Inventory: empty")

    print("-" * 40)
    print(f"Last log: {last_log}")
    print("=" * 40)
    print(current_node[1])
    print()

    choices = current_node[2]
    for i in range(len(choices)):
        print(f"{i + 1}. {choices[i]}")
    print("=" * 40)


def get_valid_choice(choices: list[str]) -> int:
    """Prompts until the player enters a valid choice index (0-based)."""
    while True:
        raw = input(f"Enter your choice (1-{len(choices)}): ").strip()
        try:
            choice_num = int(raw)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if 1 <= choice_num <= len(choices):
            return choice_num - 1
        print(f"Please enter a number between 1 and {len(choices)}.")


def build_story_data() -> tuple[dict[str, list[Any]], dict[str, dict[str, Any]]]:
    """Builds the story nodes and action outcome definitions."""
    nodes: dict[str, list[Any]] = {
        "start": [
            "Ironvat Alehouse — Cinderford",
            (
                "A lingering illness is slowly sapping the strength of Cinderford's "
                "townspeople, leaving them weaker day by day until they fade away. "
                "Most locals gather at Ironvat Alehouse, where you—a former adventurer "
                "turned tap-keeper—guard the casks and manage inventory. Today, you "
                "spot a pried-open trapdoor leading down into a grim, dark corridor."
            ),
            [
                "Drink a potion from the supply chest, grab your gear, and descend",
                "Grab your old adventuring gear and descend without using a potion",
            ],
            ["descend_potion", "descend_plain"],
        ],
        "sigil_corridor": [
            "The Ancient Sigil Passage",
            (
                "The corridor feels eerily familiar from your past dungeon runs. "
                "Along the way, you find notes bearing a familiar sigil of an old, "
                "powerful ruler. Ahead, wall torches flare to life as you pass and "
                "extinguish behind you."
            ),
            [
                "Follow the self-lighting torches into a damp grain storeroom",
            ],
            ["enter_rat_cellar"],
        ],
        "rat_cellar": [
            "The Grain Vault Ambush",
            (
                "Burst grain sacks line the damp stone floor—and a mangy Giant Cellar "
                "Rat lunges from behind the sacks with bared teeth! Beyond the room "
                "lies a chamber covered in carved wall markings."
            ),
            [
                "Fight off the Giant Cellar Rat's bite and enter the marked chamber",
                "Sidestep the Giant Cellar Rat cleanly and slip into the marked chamber",
            ],
            ["rat_fight", "rat_dodge"],
        ],
        "skeleton_chamber": [
            "Chamber of Rising Bones",
            (
                "You recognize the wall symbols and step closer. They flare with light "
                "and summon two skeleton minions—a Skeleton Swordsman and a Skeleton "
                "Shieldbearer—who seize rusted blades and shields and attack! Once "
                "they fall, a deeper path opens toward a grand hall."
            ),
            [
                "Go back to report to the head brewmaster so he can follow you deeper",
                "Press straight ahead into the deeper dungeon alone",
            ],
            ["to_arena_brewmaster", "to_arena_alone"],
        ],
        "arena_with_brewmaster": [
            "The Throne Arena",
            (
                "With the head brewmaster following behind, the hall opens into a vast "
                "arena with a throne and crown at the far end. Banners tell of an old "
                "ruler twisted into a lich by a warlock pact. When you lift the crown, "
                "it blazes and flies onto the head brewmaster—he was the lich-king all "
                "along, draining Cinderford's townsfolk to sustain his undead life!"
            ),
            [
                "Face the lich brewmaster in the final showdown",
            ],
            ["fight_lich_with_ally"],
        ],
        "arena_alone": [
            "The Throne Arena",
            (
                "The hall opens into a vast arena with a throne and crown at the far "
                "end, flanked by banners of an old ruler turned lich through a warlock "
                "pact. As you inspect the enchanted crown, it tears free into the dark "
                "hall behind you—revealing the head brewmaster as the ancient lich-king "
                "feeding on the townspeople's life force!"
            ),
            [
                "Lunge into the final showdown to end the lich's rule",
            ],
            ["fight_lich_alone"],
        ],
        "ending_win": [
            "Dawn Over Cinderford",
            (
                "Defeating the lich, you emerge victorious from beneath the brewery "
                "floor and alert the town guard. Over the days that follow, the dark "
                "grip lifts and life slowly returns to the town of Cinderford."
            ),
            [],
            [],
        ],
        "ending_lose": [
            "Fallen Beneath the Floor",
            "Your strength gives out in the dark beneath Ironvat Alehouse.",
            [],
            [],
        ],
    }

    outcomes: dict[str, dict[str, Any]] = {
        "descend_potion": {
            "next_node": "sigil_corridor",
            "attack_power": 0,
            "defense": 0,
            "heal": 5,
            "add_items": ["Health Potion", "Adventurer Gear"],
            "remove_items": [],
            "log": "You drink a tonic (+5 HP), pack a Health Potion, and descend.",
        },
        "descend_plain": {
            "next_node": "sigil_corridor",
            "attack_power": 0,
            "defense": 0,
            "heal": 0,
            "add_items": ["Adventurer Gear"],
            "remove_items": [],
            "log": "You grab your old adventuring gear and descend into the dark.",
        },
        "enter_rat_cellar": {
            "next_node": "rat_cellar",
            "attack_power": 0,
            "defense": 0,
            "heal": 0,
            "add_items": ["Ancient Sigil Note"],
            "remove_items": [],
            "log": "You pocket a sigil-marked note and follow the torches.",
        },
        "rat_fight": {
            "next_node": "skeleton_chamber",
            "attack_power": 5,
            "defense": 2,
            "heal": 0,
            "add_items": [],
            "remove_items": [],
            "log": "You slay the Giant Cellar Rat, taking a shallow bite (-3 HP).",
        },
        "rat_dodge": {
            "next_node": "skeleton_chamber",
            "attack_power": 0,
            "defense": 0,
            "heal": 0,
            "add_items": [],
            "remove_items": [],
            "log": "You sidestep the Giant Cellar Rat cleanly and slip past.",
        },
        "to_arena_brewmaster": {
            "next_node": "arena_with_brewmaster",
            "attack_power": 6,
            "defense": 2,
            "heal": 0,
            "add_items": [],
            "remove_items": [],
            "log": "You shatter the two skeleton minions (-4 HP) and fetch the brewmaster.",
        },
        "to_arena_alone": {
            "next_node": "arena_alone",
            "attack_power": 6,
            "defense": 2,
            "heal": 0,
            "add_items": [],
            "remove_items": [],
            "log": "You shatter the two skeleton minions (-4 HP) and press on alone.",
        },
        "fight_lich_with_ally": {
            "next_node": "ending_win",
            "attack_power": 8,
            "defense": 3,
            "heal": 0,
            "add_items": ["Lich's Crown"],
            "remove_items": [],
            "log": "You strike down the Lich Brewmaster (-5 HP) and claim the crown!",
        },
        "fight_lich_alone": {
            "next_node": "ending_win",
            "attack_power": 10,
            "defense": 3,
            "heal": 0,
            "add_items": ["Lich's Crown"],
            "remove_items": [],
            "log": "In a fierce duel, you defeat the Lich Brewmaster (-7 HP)!",
        },
    }

    return nodes, outcomes


def apply_outcome(
    tag: str,
    current_node: str,
    last_log: str,
    inventory: list[str],
    player_hp: int,
    max_hp: int,
    outcomes: dict[str, dict[str, Any]],
) -> tuple[str, int, str]:
    """Applies damage, healing, inventory changes, and node transitions for a tag."""
    effect = outcomes.get(tag)
    if effect is None:
        return current_node, player_hp, f"Nothing happens for tag '{tag}'."

    damage = calculate_combat_damage(
        effect.get("attack_power", 0),
        effect.get("defense", 0),
    )
    heal = effect.get("heal", 0)
    player_hp = min(max_hp, max(0, player_hp - damage + heal))

    for item in effect.get("add_items", []):
        update_inventory(inventory, item, "add")

    for item in effect.get("remove_items", []):
        update_inventory(inventory, item, "remove")

    next_node = effect["next_node"] if effect["next_node"] is not None else current_node
    return next_node, player_hp, effect["log"]


def main() -> None:
    """Runs the main game loop for Under the Brewery Floor."""
    player_hp = 20
    max_hp = 20
    inventory: list[str] = ["Dagger"]
    current_node_id = "start"
    last_log = "You found a trapdoor beneath the brewery floor and decided to explore."
    event_log: list[str] = [last_log]

    nodes, outcomes = build_story_data()
    ending_nodes = {"ending_win", "ending_lose"}

    while True:
        current_node = nodes[current_node_id]
        render_screen(current_node, last_log, inventory, player_hp, max_hp)

        if player_hp <= 0:
            print("\nYou collapsed before finishing the adventure. Game over!")
            print(generate_character_summary(player_hp, max_hp, inventory))
            break

        if current_node_id in ending_nodes:
            print("\nYou have reached the end of the adventure. Congratulations and thank you for playing!")
            print(generate_character_summary(player_hp, max_hp, inventory))
            export_game_session(
                {
                    "current_node": current_node_id,
                    "player_hp": player_hp,
                    "max_hp": max_hp,
                    "inventory": inventory,
                    "event_log": event_log,
                }
            )
            break

        idx = get_valid_choice(current_node[2])
        tag = current_node[3][idx]
        current_node_id, player_hp, last_log = apply_outcome(
            tag,
            current_node_id,
            last_log,
            inventory,
            player_hp,
            max_hp,
            outcomes,
        )
        event_log.append(last_log)


if __name__ == "__main__":
    main()
