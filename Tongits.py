import random

# Creates a deck of cards and shuffles it
deck = [f"{rank} {suit}" for rank in range(1, 14) for suit in ['Hearts', 'Diamonds', 'Clubs', 'Spades']]
random.shuffle(deck)

# Input value for number of players, and creates a list of players using the input value
numPlayers = int(input("How many players? "))
players = [f"Player {i + 1}" for i in range(numPlayers)]
print(f"Players: {', '.join(players)}")

# Input value to deal a specified number of cards to each player, and creates a dictionary to hold each player's hand
numCards = int(input("How many cards to deal to each player? "))
hand = {player: [deck.pop() for _ in range(numCards)] for player in players}

# Function to display current player's hand
def show_hand(player):
    return f"{player}'s hand: {hand[player]}"

# Function to track the current turn
# Parameter: players -> list, currentTurn -> integer (Index of current player)
# Return val: currentTurn -> string
def turn_tracker(players, currentTurn):
    return f"It is {players[currentTurn]}'s turn"
