def update_inventory(inventory, item, action):
    """Adds or removes items from the player's inventory."""

    if action == "add":
        if item not in inventory:
            inventory.append(item)

    elif action == "remove":
        if item in inventory:
            inventory.remove(item)

    return inventory


def calculate_combat_damage(attack_power, defense):
    """Calculates combat damage after defense reduction."""

    damage = attack_power - defense

    if damage < 0:
        damage = 0

    return damage


def generate_character_summary(player_hp, max_hp, inventory):
    """Creates a summary of player statistics."""

    return (
        f"HP: {player_hp}/{max_hp}\n"
        f"Inventory: {', '.join(inventory)}"
    )
