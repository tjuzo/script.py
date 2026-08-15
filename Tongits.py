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
def startGame(numPlayers, numCards):
    newGame = Deck()
    newGame.create_deck()
    newGame.add_player(numPlayers)
    newGame.deal_cards(numCards)
    return newGame

# Function that creates a for loop to input card played by current player and append it to the discard pile
# Parameter: game -> object (Instance of Deck class)
# Return val: discardPile -> list
def playTongits(numPlayers, numCards):
    game = startGame(numPlayers, numCards)
    discardPile = []
    house = {}
    play = True
    while play == True:
        for player in game.players:
            print(f"{player}'s turn")
            if len(discardPile) == 0:
                print("Discard pile is empty")
            elif len(discardPile) > 0:
                print(f"Discard pile: {discardPile[-1]}")
            if len(game.hand[player]) == 0:
                play = False
                print(f"{player} wins!") 
            elif len(game.hand[player]) > 0:
                print(f"{player}'s hand: {game.hand[player]}")
                def houseCheck():
                    houseCheck = input("Do you have a house? ")
                    print(houseCheck)
                    if houseCheck == "Yes":
                        playerHouse = (input(f"{player}, what cards would you like to put down? "))
                        print(playerHouse)
                        for card in playerHouse.split(','):
                            if card in game.hand[player]:
                                game.hand[player].pop(game.hand[player].index(card))
                                house[player] = playerHouse.split(', ')
                        return house
                    elif houseCheck == "No":
                        return "{player} has no house".format(player=player)
                def addToHouse():
                    addCheck = input("Can you add to a house? ")
                    print(addCheck)
                    if addCheck == "Yes":
                        playerAdd = input("What cards would you like to add?  ")
                        houseAdd = input("What house would you like to add to? ")
                        print(playerAdd)
                        print(houseAdd)
                        for card in playerAdd.split(', '):
                            if card in game.hand[player]:
                                game.hand[player].pop(game.hand[player].index(card))
                                house[houseAdd].append(card)
                        return house
                    elif addCheck == "No":
                        return "{player} has no cards to add".format(player=player)
                print(houseCheck())
                print(addToHouse())
                pickUp = game.deck.pop(game.deck[-1])
                cardPlayed = input(f"{player}, what card would you like to play? ")
                discardPile.append(game.hand[player].pop(game.hand[player].index(cardPlayed)))
                print(f"{player} played {cardPlayed} \nDiscard pile: {discardPile}")
                
        
# Testing methods
print(playTongits(2, 12))