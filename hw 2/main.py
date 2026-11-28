
import random

# Function to get the player's move
def get_player_move():
    move = input("Enter rock, paper or scissors: ").lower()

    while move not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Try again.")
        move = input("Enter rock, paper or scissors: ").lower()

    return move


# Function to get the AI's move
def get_AI_move():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)


# Function to decide the winner
def determine_winner(player, AI):

    print("You chose:", player)
    print("AI chose:", AI)

    if player == AI:
        print("It's a tie!")

    elif (player == "rock" and AI == "scissors") or \
         (player == "paper" and AI == "rock") or \
         (player == "scissors" and AI == "paper"):
        print("You win!")

        return "player"

    else:
        print("AI wins!")
        return "AI"


# Function to play the game
def play_game():

    player_score = 0
    AI_score = 0

    while True:

        player = get_player_move()
        AI = get_AI_move()

        winner = determine_winner(player, AI)

        if winner == "player":
            player_score = player_score + 1

        elif winner == "AI":
            AI_score = AI_score + 1

        print("Your score:", player_score)
        print("AI score:", AI_score)

        again = input("Do you want to play again? (yes/no): ").lower()

        if again != "yes":
            break

    print("Final Score:")
    print("You:", player_score)
    print("AI:", AI_score)
    print("Thanks for playing!")


# Start the game
play_game()

import random

# Function to get the player's move
def get_player_move():
    move = input("Enter rock, paper or scissors: ").lower()

    while move not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Try again.")
        move = input("Enter rock, paper or scissors: ").lower()

    return move


# Function to get the AI's move
def get_AI_move():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)


# Function to decide the winner
def determine_winner(player, AI):

    print("You chose:", player)
    print("AI chose:", AI)

    if player == AI:
        print("It's a tie!")

    elif (player == "rock" and AI == "scissors") or \
         (player == "paper" and AI == "rock") or \
         (player == "scissors" and AI == "paper"):
        print("You win!")

        return "player"

    else:
        print("AI wins!")
        return "AI"


# Function to play the game
def play_game():

    player_score = 0
    AI_score = 0

    while True:

        player = get_player_move()
        AI = get_AI_move()

        winner = determine_winner(player, AI)

        if winner == "player":
            player_score = player_score + 1

        elif winner == "AI":
            AI_score = AI_score + 1

        print("Your score:", player_score)
        print("AI score:", AI_score)

        again = input("Do you want to play again? (yes/no): ").lower()

        if again != "yes":
            break

    print("Final Score:")
    print("You:", player_score)
    print("AI:", AI_score)
    print("Thanks for playing!")


# Start the game
play_game()

import random

# Function to get the player's move
def get_player_move():
    move = input("Enter rock, paper or scissors: ").lower()

    while move not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Try again.")
        move = input("Enter rock, paper or scissors: ").lower()

    return move


# Function to get the AI's move
def get_AI_move():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)


# Function to decide the winner
def determine_winner(player, AI):

    print("You chose:", player)
    print("AI chose:", AI)

    if player == AI:
        print("It's a tie!")

    elif (player == "rock" and AI == "scissors") or \
         (player == "paper" and AI == "rock") or \
         (player == "scissors" and AI == "paper"):
        print("You win!")

        return "player"

    else:
        print("AI wins!")
        return "AI"


# Function to play the game
def play_game():

    player_score = 0
    AI_score = 0

    while True:

        player = get_player_move()
        AI = get_AI_move()

        winner = determine_winner(player, AI)

        if winner == "player":
            player_score = player_score + 1

        elif winner == "AI":
            AI_score = AI_score + 1

        print("Your score:", player_score)
        print("AI score:", AI_score)

        again = input("Do you want to play again? (yes/no): ").lower()

        if again != "yes":
            break

    print("Final Score:")
    print("You:", player_score)
    print("AI:", AI_score)
    print("Thanks for playing!")


# Start the game
play_game()
