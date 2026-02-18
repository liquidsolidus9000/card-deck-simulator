from random import shuffle

class Card:
	allowed_suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
	allowed_values = ["A","2","3","4","5","6","7","8","9","10","J","Q","K"]
	def __init__(self,suit,value):
		if suit not in Card.allowed_suits:
			raise ValueError(f"{suit} is not a valid suit.")
		if value not in Card.allowed_values:
			raise ValueError(f"{value} is not a valid value")
		self.suit = suit
		self.value = value
	def __repr__(self):
		return f"{self.value} of {self.suit}"

	@classmethod
	def create_deck(cls):
		deck = []
		for suit in cls.allowed_suits:
			for value in cls.allowed_values:
				deck.append(cls(suit, value))
		return deck

deck = Card.create_deck()


class Deck:
	def __init__(self):
		self.cards = Card.create_deck()
	def count(self):
		return len(self.cards)
	def __repr__(self):
		return f"Deck of {self.count()} cards"
	def _deal(self,num):
		if self.count() == 0:
			raise ValueError("All cards have been dealt")
		self.cards = self.cards[num:]
	def shuffle(self):
		if self.count() < 52:
			raise ValueError("Only full decks can be shuffled")
		shuffle(self.cards)
	def deal_card(self):
		card = self.cards[-1]
		self._deal(1)
		return card
	def deal_hand(self,num):
		return self:_deal(num)


my_deck = Deck()
print(my_deck)
my_deck.shuffle()
card = my_deck.deal_card()
print(card)
hand = my_deck.deal_hand(5)
print(hand)
print(my_deck)