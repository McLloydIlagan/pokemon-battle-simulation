"""Battle logic and damage calculation."""

import random
from pokemon import Pokemon
from moves import Move
from type_chart import get_effectiveness


def calculate_damage(attacker: Pokemon, defender: Pokemon, move: Move) -> tuple[int, float]:
    """
    Calculate damage using a simplified Gen-1 formula.
    Returns (damage, effectiveness_multiplier).
    """
    if move.power == 0:
        return 0, 1.0

    # Miss check
    if random.randint(1, 100) > move.accuracy:
        return -1, 1.0  # -1 signals a miss

    # Type effectiveness
    effectiveness = get_effectiveness(move.move_type, defender.poke_type)

    # Critical hit (1/16 chance)
    critical = 2.0 if random.randint(1, 16) == 1 else 1.0

    # Random factor 0.85–1.00
    rand_factor = random.uniform(0.85, 1.00)

    # Simplified damage formula
    damage = (
        (((2 * 50 / 5 + 2) * move.power * attacker.attack / defender.defense) / 50 + 2)
        * effectiveness * critical * rand_factor
    )

    return max(1, int(damage)), effectiveness


def execute_turn(attacker: Pokemon, defender: Pokemon, move: Move) -> str:
    """Execute one attack turn and return a description string."""
    lines = []
    damage, effectiveness = calculate_damage(attacker, defender, move)

    if damage == -1:
        return f"  {attacker.name} used {move.name}... but it missed!"

    actual = defender.take_damage(damage)
    lines.append(f"  {attacker.name} used {move.name}!")

    if effectiveness == 0.0:
        lines.append("  It had no effect...")
    elif effectiveness >= 2.0:
        lines.append("  It's super effective!")
    elif effectiveness <= 0.5:
        lines.append("  It's not very effective...")

    if damage > actual * 1.5:
        lines.append("  A critical hit!")

    lines.append(f"  {defender.name} took {actual} damage.")
    return "\n".join(lines)


def determine_first(p1: Pokemon, p2: Pokemon) -> tuple[Pokemon, Pokemon]:
    """Return (faster, slower) based on speed stat."""
    if p1.speed >= p2.speed:
        return p1, p2
    return p2, p1
