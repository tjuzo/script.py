import random
# Function to create a deck of cards
def create_deck():
    deck = [f"{rank} {suit}" for rank in range(1, 14) for suit in ['Hearts', 'Diamonds', 'Clubs', 'Spades']]
    random.shuffle(deck)
    return deck

