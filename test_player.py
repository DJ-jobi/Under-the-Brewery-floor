from modules.player import (
    update_inventory,
    calculate_combat_damage,
    generate_character_summary
)


def test_update_inventory_add():
    inventory = ["Dagger"]

    result = update_inventory(
        inventory,
        "Potion",
        "add"
    )

    assert "Potion" in result


def test_calculate_combat_damage():
    assert calculate_combat_damage(
        10,
        3
    ) == 7


def test_generate_character_summary():
    summary = generate_character_summary(
        20,
        20,
        ["Dagger"]
    )

    assert "20/20" in summary
