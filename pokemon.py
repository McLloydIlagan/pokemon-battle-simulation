"""Pokémon class and starter definitions."""

import random
from moves import Move, MOVES


class Pokemon:
    def __init__(self, name: str, poke_type: str, hp: int, attack: int,
                 defense: int, speed: int, moves: list[str]):
        self.name = name
        self.poke_type = poke_type
        self.max_hp = hp
        self.hp = hp
        self.attack = attack
        self.defense = defense
        self.speed = speed
        # Store Move objects; filter out unknown move names
        self.moves: list[Move] = [MOVES[m] for m in moves if m in MOVES]

    @property
    def is_fainted(self) -> bool:
        return self.hp <= 0

    def take_damage(self, damage: int) -> int:
        """Apply damage and return actual damage dealt."""
        actual = min(damage, self.hp)
        self.hp = max(0, self.hp - damage)
        return actual

    def show_moves(self):
        print("\n  Available moves:")
        for i, move in enumerate(self.moves, 1):
            print(f"    {i}. {move}")

    def status_bar(self) -> str:
        filled = int((self.hp / self.max_hp) * 20)
        bar = "█" * filled + "░" * (20 - filled)
        return f"{self.name:12} [{bar}] {self.hp}/{self.max_hp} HP"

    def __str__(self):
        return f"{self.name} ({self.poke_type}) — HP: {self.hp}/{self.max_hp}"


# --- Starter roster ---
POKEMON_ROSTER = {
    "Charmander": Pokemon("Charmander", "Fire",    39, 52, 43, 65,
                          ["Scratch", "Ember", "Flamethrower"]),
    "Squirtle":   Pokemon("Squirtle",   "Water",   44, 48, 65, 43,
                          ["Tackle", "Water Gun", "Surf"]),
    "Bulbasaur":  Pokemon("Bulbasaur",  "Grass",   45, 49, 49, 45,
                          ["Tackle", "Vine Whip", "Solar Beam"]),
    "Pikachu":    Pokemon("Pikachu",    "Electric",35, 55, 40, 90,
                          ["Tackle", "Thunderbolt", "Thunder"]),
    "Lapras":     Pokemon("Lapras",     "Water",   130, 85, 80, 60,
                          ["Tackle", "Surf", "Ice Beam"]),
    "Dragonite":  Pokemon("Dragonite",  "Dragon",  91, 134, 95, 80,
                          ["Tackle", "Dragon Claw", "Thunderbolt"]),
}
