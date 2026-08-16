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

# Function that creates a new game. It includes the game logic, and will add a specified number of players and deal a specified number of cards to each player. It then uses a for loop with a condition to run through the game logic until the condition is met and the game is finished.
# Parameter: numPlayers -> # of players, numCards -> # of cards
# Return val: discardPile -> list, house -> dict, playerHand -> dict, strings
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
                print(f"{player}'s hand: {game.hand[player]}")
            if len(game.hand[player]) == 0:
                play = False
                print(f"{player} wins!") 
            elif len(game.hand[player]) > 0:
                pickUp = input("Would you like to pick up from the discard pile? ")
                print(pickUp)
                if pickUp == "Yes":
                    game.hand[player].append(discardPile.pop(-1))
                elif pickUp == "No":
                    game.hand[player].append(game.deck.pop(-1))
                print(f"{player}'s hand: {game.hand[player]}")
# Function to check for a house in players hand, or if a player can add to a house
# Return val: strings, house -> dict, playerHand -> dict
                def houseCheck():
                    count = 0
                    houseCheck = input("Do you have a house? ")
                    print(houseCheck)
                    if houseCheck == "Yes":
                        count += 1
                        playerHouse = (input(f"{player}, what cards would you like to put down? "))
                        print(playerHouse)
                        for card in playerHouse.split(', '):
                            if card in game.hand[player]:
                                game.hand[player].pop(game.hand[player].index(card))
                                house[count] = playerHouse.split(', ')
                        return house
                    elif houseCheck == "No":
                        print("{player} doesn't have a house".format(player=player))
                        addCheck = input("Can you add to a house? ")
                        print(addCheck)
                        if addCheck == "Yes":
                            playerAdd = input("What cards would you like to add?  ")
                            houseAdd = input("What house would you like to add to? ")
                            print(playerAdd)
                            print(houseAdd)
                            for card in playerAdd.split(', '):
                                if card in game.hand[player]:
                                    game.hand[player].pop(card)
                                    house[houseAdd].append(card)
                        return house
                    elif addCheck == "No":
                        return "{player} has no cards to add".format(player=player)
                print(houseCheck())
                print(f"{player}'s hand: {game.hand[player]}")
                cardPlayed = input(f"{player}, what card would you like to play? ")
                discardPile.append(game.hand[player].pop(game.hand[player].index(cardPlayed)))
                print(f"{player} played {cardPlayed}")
                
        
# Testing methods
print(playTongits(2, 12))