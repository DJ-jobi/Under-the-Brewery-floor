# Under the Brewery Floor

#### Interactive app: https://ai.studio/apps/ac75dd56-3e42-404e-bdf0-307035cc4b45

## Team Members
- Janith Arandara
- Tawananyasha Jonga
- Sachini Weerakoon

## Description
*Under the Brewery Floor* is a choice-driven text RPG set in the town of Cinderford. Playing as a former adventurer turned tap-keeper at Ironvat Alehouse, you investigate a mysterious wasting illness afflicting the townsfolk by descending through a hidden trapdoor beneath the brewery floor.

Along the way, you navigate torch-lit passages, fend off a Giant Cellar Rat and summoned skeleton minions, manage health and inventory, and uncover the truth behind the Head Brewmaster—an ancient ruler turned lich draining the life force of Cinderford's residents.

## How to Run Locally
1. Ensure Python 3.10 or newer is installed.
2. (Optional) Install dependencies from `requirements.txt` (standard library only):
   ```bash
   pip install -r requirements.txt
Run the game from the top-level directory:

Bash
python project.py
Run the automated test suite with pytest:

Bash
pytest

# Project Structure
project.py — Main entry point (main) and 11 top-level functions handling story progression, combat damage, inventory management, UI rendering, input validation, and file I/O.

test_project.py — pytest unit tests covering the top-level functions in project.py.

requirements.txt — Dependency file (uses Python's standard library only).

README.md — Project documentation and interactive web app link.

# Design & Function Breakdown
Inventory, Combat & Character Summary: update_inventory, calculate_combat_damage, generate_character_summary

File I/O, Configuration & Session Export: load_game_config, parse_save_file, export_game_session

UI Rendering, Input Validation & Story Engine: build_hp_bar, render_screen, get_valid_choice, build_story_data, apply_outcome, main

# Sources
Narrative premise inspired by the tabletop D&D oneshot A Most Potent Brew.

The interactive web application was generated with Google AI Studio directly from project.py with no manual edits to the generated web code.
