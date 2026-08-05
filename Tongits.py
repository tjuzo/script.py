import random

# Function to create a deck of cards
# Return val: deck -> list
deck = [f"{rank} {suit}" for rank in range(1, 14) for suit in ['Hearts', 'Diamonds', 'Clubs', 'Spades']]
random.shuffle(deck)

# Input value for the number of players
# Parameter: numPlayers -> integer (Amount of players)
# Return val: players -> list
numPlayers = int(input("How many players? "))
players = [f"Player {i + 1}" for i in range(numPlayers)]
print(f"Players: {', '.join(players)}")

# Function to deal a specified number of cards to each player
# Parameter: deck -> list, players -> list, numCards -> integer (Amount of cards being dealt)
# Return val: hands -> dictionary (Key: value -> player: cardsDrawn)
def deal_cards(deck, players, numCards):
    hand = {player: [deck.pop() for _ in range(numCards)] for player in players}
    return hand

# Function to track the current turn
# Parameter: players -> list, currentTurn -> integer (Index of current player)
# Return val: currentTurn -> string
def turn_tracker(players, currentTurn):
    return players[currentTurn]
