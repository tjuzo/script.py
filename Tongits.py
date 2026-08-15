import random
# Class to start game
class Deck:
    def __init__(self):
        self.deck = []
        self.players = []
        self.hand = {}
    
# Method to create a deck of cards and shuffle it
# Return val: deck -> list
    def create_deck(self):
        self.deck = [f"{rank} {suit}" for rank in range(1, 14) for suit in ['Hearts', 'Diamonds', 'Clubs', 'Spades']]
        random.shuffle(self.deck)
        return self.deck

# Function to add players to the game
# Parameters: numPlayers -> integer (Num of players added to the game)
# Return val: players -> list
    def add_player(self, numPlayers):
        for i in range(numPlayers):
            self.players.append(input(f"What is your name? "))
        return self.players

# Function to deal a specified number of cards to each player, and creates a dictionary to hold each player's hand
# Parameters: numCards -> integer (Num of cards to deal to each player)
    def deal_cards(self, numCards):
        self.hand = {player: [self.deck.pop() for _ in range(numCards)] for player in self.players}

# Function to instantiate a new game of Tongits
def startGame():
    newGame = Deck()
    newGame.create_deck()
    newGame.add_player(2)
    newGame.deal_cards(12)
    return newGame

# Function that creates a for loop to input card played by current player and append it to the discard pile
# Parameter: game -> object (Instance of Deck class)
# Return val: discardPile -> list
def playTongits():
    game = startGame()
    discardPile = []
    for player in game.players:
        if len(game.hand[player]) > 0:
            print(f"{player}'s hand: {game.hand[player]}")
            cardPlayed = input(f"{player}, what card would you like to play? ")
            discardPile.append(game.hand[player].remove(cardPlayed))
            return f"{player} played {cardPlayed} \nDiscard pile: {discardPile}"
        else:
            return f"{player} wins!"

# Testing methods
print(playTongits())