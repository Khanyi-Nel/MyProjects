import random

def roll_die():
    return random.randint(1, 6)

def pig_game(target_score=100):
    print("🎲 Welcome to the Dice Game: Pig!")
    print(f"First player to reach {target_score} points wins.\n")

    scores = [0, 0]
    player = 0

    while all(s < target_score for s in scores):
        print(f"\n--- Player {player + 1}'s Turn ---")
        turn_total = 0

        while True:
            print(f"Current scores — Player 1: {scores[0]}, Player 2: {scores[1]}")
            print(f"Turn total: {turn_total}")
            choice = input("Roll or Hold? (r/h): ").strip().lower()

            if choice == "r":
                roll = roll_die()
                print(f"🎲 You rolled a {roll}!")

                if roll == 1:
                    print("🐷 Oink! Rolled a 1 — turn over, no points added.")
                    turn_total = 0
                    break
                else:
                    turn_total += roll

            elif choice == "h":
                scores[player] += turn_total
                print(f"📥 Holding. Added {turn_total} points.")
                break
            else:
                print("Invalid input — type 'r' to roll or 'h' to hold.")

        player = 1 - player  # switch players

    winner = 1 if scores[0] >= target_score else 2
    print(f"\n🏆 Player {winner} wins! Final scores: {scores}")

if __name__ == "__main__":
    pig_game()
