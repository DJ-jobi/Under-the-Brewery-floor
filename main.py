"""Entry point for Under the Brewery Floor."""

from modules.world_io import (
    export_game_session,
    format_room_description,
    load_game_config,
    parse_save_file,
)


def main() -> None:
    print("Welcome to Under the Brewery Floor!")

    config = load_game_config()
    saved_state = parse_save_file()

    if saved_state:
        print("Saved game found! Resuming session...")
        state = saved_state
    else:
        state = {
            "current_node": "cellar",
            "player_hp": 20,
            "max_hp": 20,
            "inventory": ["health potion", "Dagger"],
            "event_log": ["Entered the dungeon beneath the brewery."],
        }

    room_text = format_room_description(
        state["current_node"],
        config["rooms"],
        config["items"],
        config["monsters"],
    )
    print("\n" + room_text)

    export_path = export_game_session(state)
    print(f"\nSession summary exported to: {export_path}")


if __name__ == "__main__":
    main()

