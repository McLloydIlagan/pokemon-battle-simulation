"""
Pokémon Battle Simulation
Author: Mc Lloyd Silverio Ilagan
GitHub: https://github.com/McLloydIlagan
"""

import copy
from pokemon import POKEMON_ROSTER, Pokemon
from battle import execute_turn, determine_first


def print_banner():
    print("=" * 50)
    print("      ⚡  POKÉMON BATTLE SIMULATION  ⚡")
    print("=" * 50)


def choose_pokemon(prompt: str) -> Pokemon:
    """Let the user pick a Pokémon from the roster."""
    roster = list(POKEMON_ROSTER.keys())
    print(f"\n{prompt}")
    for i, name in enumerate(roster, 1):
        p = POKEMON_ROSTER[name]
        print(f"  {i}. {name:12} | Type: {p.poke_type:8} | HP: {p.max_hp} | "
              f"ATK: {p.attack} | DEF: {p.defense} | SPD: {p.speed}")

    while True:
        try:
            choice = int(input("\nEnter number: "))
            if 1 <= choice <= len(roster):
                # Return a deep copy so stats reset each battle
                return copy.deepcopy(POKEMON_ROSTER[roster[choice - 1]])
            print(f"  Please enter a number between 1 and {len(roster)}.")
        except ValueError:
            print("  Invalid input. Enter a number.")


def player_choose_move(pokemon: Pokemon) -> int:
    """Prompt the player to choose a move index (0-based)."""
    pokemon.show_moves()
    while True:
        try:
            choice = int(input("\n  Choose move (number): ")) - 1
            if 0 <= choice < len(pokemon.moves):
                return choice
            print(f"  Enter a number between 1 and {len(pokemon.moves)}.")
        except ValueError:
            print("  Invalid input.")


def ai_choose_move(pokemon: Pokemon) -> int:
    """Simple AI: pick the highest-power move with PP remaining."""
    import random
    best = max(range(len(pokemon.moves)), key=lambda i: pokemon.moves[i].power)
    # 30% chance to pick randomly for variety
    if random.random() < 0.3:
        return random.randint(0, len(pokemon.moves) - 1)
    return best


def print_status(p1: Pokemon, p2: Pokemon):
    print(f"\n  {p1.status_bar()}")
    print(f"  {p2.status_bar()}")
    print()


def battle(player: Pokemon, opponent: Pokemon):
    """Main battle loop."""
    print(f"\n{'─'*50}")
    print(f"  ⚔  {player.name}  vs  {opponent.name}  ⚔")
    print(f"{'─'*50}")

    turn = 1
    while not player.is_fainted and not opponent.is_fainted:
        print(f"\n  ── Turn {turn} ──")
        print_status(player, opponent)

        # Player picks move
        move_idx = player_choose_move(player)
        player_move = player.moves[move_idx]

        # AI picks move
        ai_idx = ai_choose_move(opponent)
        ai_move = opponent.moves[ai_idx]

        # Determine turn order by speed
        first, second = determine_first(player, opponent)
        first_move  = player_move if first is player else ai_move
        second_move = ai_move     if first is player else player_move

        # First attacker
        print(f"\n{execute_turn(first, second, first_move)}")
        if second.is_fainted:
            break

        # Second attacker
        print(f"\n{execute_turn(second, first, second_move)}")
        turn += 1

    print(f"\n{'='*50}")
    if player.is_fainted and opponent.is_fainted:
        print("  It's a draw!")
    elif player.is_fainted:
        print(f"  {opponent.name} wins! Better luck next time.")
    else:
        print(f"  🏆  {player.name} wins! Congratulations!")
    print(f"{'='*50}\n")


def main():
    print_banner()

    while True:
        player_pokemon   = choose_pokemon("Choose YOUR Pokémon:")
        opponent_pokemon = choose_pokemon("Choose OPPONENT Pokémon:")

        battle(player_pokemon, opponent_pokemon)

        again = input("Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("\nThanks for playing! Gotta catch 'em all! 👋\n")
            break


if __name__ == "__main__":
    main()
