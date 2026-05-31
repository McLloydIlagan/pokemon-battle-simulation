"""Move definitions for the Pokémon Battle Simulation."""

from dataclasses import dataclass


@dataclass
class Move:
    name: str
    move_type: str
    power: int
    accuracy: int  # percentage 0-100
    pp: int        # power points (uses remaining)

    def __str__(self):
        return f"{self.name} (Type: {self.move_type}, Power: {self.power}, PP: {self.pp})"


# --- Move pool ---
MOVES = {
    "Tackle":       Move("Tackle",       "Normal",   40, 100, 35),
    "Scratch":      Move("Scratch",      "Normal",   40, 100, 35),
    "Ember":        Move("Ember",        "Fire",     40,  100, 25),
    "Flamethrower": Move("Flamethrower", "Fire",     90,  100, 15),
    "Water Gun":    Move("Water Gun",    "Water",    40,  100, 25),
    "Surf":         Move("Surf",         "Water",    90,  100, 15),
    "Vine Whip":    Move("Vine Whip",    "Grass",    45,  100, 25),
    "Solar Beam":   Move("Solar Beam",   "Grass",   120,  100, 10),
    "Thunderbolt":  Move("Thunderbolt",  "Electric", 90,  100, 15),
    "Thunder":      Move("Thunder",      "Electric",110,   70, 10),
    "Ice Beam":     Move("Ice Beam",     "Ice",      90,  100, 10),
    "Psychic":      Move("Psychic",      "Psychic",  90,  100, 10),
    "Dragon Claw":  Move("Dragon Claw",  "Dragon",   80,  100, 15),
}
