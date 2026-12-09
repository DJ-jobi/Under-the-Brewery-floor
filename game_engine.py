player_hp = 20
max_hp = 20
#player_hp <= max_hp
inventory = ["health potion", "Dagger"]
current_node = "cellar"
last_log = 'you found a space underneath the foundation and decided to explore it'
def build_hp_bar(player_hp, max_hp):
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

def render_screen(current_node, last_log, inventory, player_hp, max_hp):
    print("=" * 40)
    print(f"location: {current_node[0]}")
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

test_node = [
    "Brewery Cellar",
    "Dim light spills down the steps onto damp stone and wooden casks.",
    ["Inspect the casks", "Check the workbench", "Head back up"],
    ["casks", "workbench", "stairs"],
]

render_screen(test_node, last_log, inventory, player_hp, max_hp)

def get_valid_choice(choices):
    while True:
        raw = input(f"Enter your choice (1-{len(choices)}):").strip()
        try:
            choice_num = int(raw)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if 1 <= choice_num <= len(choices):
            return choice_num - 1
        print(f"Please enter a number between 1 and {len(choices)}.")

nodes = {
    "cellar": test_node,
}

def apply_outcome(tag, current_node, last_log, inventory, player_hp, max_hp, nodes):
    outcomes ={
        "casks": {
            "next_node": current_node,
            "damage": 0,
            "add_items": ["Rusty key"],
            "remove_items": [],
            "log": "you rummage through the casks and find a Rusty key hidden behind some barrels.",
        },
        "workbench": {
            "next_node": current_node,
            "damage": 3,
            "add_items": [],
            "remove_items": [],
            "log": "A Spring trap snaps on your fingers (- 3 HP). You manage to escape but the workbench is empty.",
        },
        "stairs": {
            "next_node": "cellar",
            "damage": 0,
            "add_items": [],
            "remove_items": [],
            "log": "You head back up the stairs to the cellar.",
        },
    }

    effect = outcomes.get(tag)
    if effect is None:
        return current_node,player_hp, f"Nothing happens for tag ' {tag}'."
    player_hp = max(0, player_hp - effect ["damage"])

    for item in effect["add_items"]:
        if item not in inventory:
            inventory.append(item)
    next_node = effect["next_node"] if effect["next_node"] is not None else current_node
    return next_node, player_hp, effect["log"]

current_node_id = "cellar"
ending_nodes = {"ending_win", "ending_lose"}

while True:
    current_nodes = nodes[current_node_id]
    render_screen(current_nodes, last_log, inventory, player_hp, max_hp)

    if player_hp <= 0:
        print("\nYou collapsed before finishing the adventure. Game over!.")
        break
    if current_node_id in ending_nodes:
        print("\nYou have reached the end of the adventure. Congratulations and thank you for playing!")
        break
    idx = get_valid_choice(current_nodes[2])
    tag = current_nodes[3][idx]

    current_node_id, player_hp, last_log = apply_outcome(tag, current_node_id, last_log, inventory, player_hp, max_hp, nodes)
