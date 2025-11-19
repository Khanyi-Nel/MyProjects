import random
import sys

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def determine_winner(player, computer):
    if player == computer:
        return "tie"
    if (
        (player == "rock" and computer == "scissors") or
        (player == "paper" and computer == "rock") or
        (player == "scissors" and computer == "paper")
    ):
        return "player"
    return "computer"

def rps_game():
    print("🎮 Rock, Paper, Scissors")
    print("Type 'q' to quit.\n")

    while True:
        player_choice = input("Choose rock, paper, or scissors: ").strip().lower()

        if player_choice == "q":
            print("Goodbye!")
            sys.exit()

        if player_choice not in ["rock", "paper", "scissors"]:
            print("Invalid choice. Try again.\n")
            continue

        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")

        result = determine_winner(player_choice, computer_choice)

        if result == "tie":
            print("🤝 It's a tie!\n")
        elif result == "player":
            print("🎉 You win!\n")
        else:
            print("💻 Computer wins!\n")

if __name__ == "__main__":
    rps_game()
    

