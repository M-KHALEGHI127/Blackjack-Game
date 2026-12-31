import random




SUITS = ["♠", "♥", "♦", "♣"]
RANKS = {
    1: "A",
    11: "J",
    12: "Q",
    13: "K",
}


def card_name(card):
    """Return a readable name for a card."""
    rank, suit = card

    if rank in RANKS:
        rank_text = RANKS[rank]
    else:
        rank_text = str(rank)

    return f"{rank_text}{suit}"


def create_deck():
    """Create a standard 52-card deck and shuffle it."""
    deck = []

    for suit in SUITS:
        for rank in range(1, 14):
            deck.append((rank, suit))

    random.shuffle(deck)
    return deck




class BlackjackGame:
    def __init__(self):
        self.deck = create_deck()
        self.player_hand = []
        self.dealer_hand = []

    def draw_card(self, hand):
        """Draw one card from the deck and add it to a hand."""
        if not self.deck:
            raise RuntimeError("The deck is empty.")

        card = self.deck.pop()
        hand.append(card)

    @staticmethod
    def calculate_score(hand):
        """Calculate a hand's score, handling Aces as 1 or 11."""
        score = 0
        aces = 0

        for rank, _ in hand:
            if rank == 1:
                score += 11
                aces += 1
            elif rank >= 10:
                score += 10
            else:
                score += rank

        # If the score is over 21, turn Aces from 11 into 1.
        while score > 21 and aces > 0:
            score -= 10
            aces -= 1

        return score

    @staticmethod
    def show_hand(owner, hand, hide_first=False):
        """Display a hand. Optionally hide the dealer's first card."""
        if hide_first:
            visible_cards = ["??"] + [
                card_name(card) for card in hand[1:]
            ]
            print(f"{owner}: {' | '.join(visible_cards)}")
            return

        cards_text = " | ".join(card_name(card) for card in hand)
        score = BlackjackGame.calculate_score(hand)
        print(f"{owner}: {cards_text}  (Score: {score})")

    def deal_initial_cards(self):
        """Give two cards to the player and the dealer."""
        for _ in range(2):
            self.draw_card(self.player_hand)
            self.draw_card(self.dealer_hand)

    def player_turn(self):
        """Let the player hit or stand."""
        while True:
            player_score = self.calculate_score(self.player_hand)

            self.show_hand("Your hand", self.player_hand)
            self.show_hand("Dealer", self.dealer_hand, hide_first=True)

            if player_score > 21:
                print("You went over 21!")
                return

            if player_score == 21:
                print("You have 21.")
                return

            choice = input("1: Hit  |  2: Stand: ").strip()

            if choice == "1":
                self.draw_card(self.player_hand)
            elif choice == "2":
                return
            else:
                print("Please enter 1 or 2.")

    def dealer_turn(self):
        """Dealer draws until reaching at least 17."""
        print("\nDealer's turn:")

        while self.calculate_score(self.dealer_hand) < 17:
            self.draw_card(self.dealer_hand)
            self.show_hand("Dealer", self.dealer_hand)

    def show_result(self):
        """Compare final scores and announce the result."""
        player_score = self.calculate_score(self.player_hand)
        dealer_score = self.calculate_score(self.dealer_hand)

        print("\n--- Final hands ---")
        self.show_hand("You", self.player_hand)
        self.show_hand("Dealer", self.dealer_hand)

        # A natural Blackjack is 21 with the first two cards.
        player_blackjack = len(self.player_hand) == 2 and player_score == 21
        dealer_blackjack = len(self.dealer_hand) == 2 and dealer_score == 21

        print("\n--- Result ---")

        if player_blackjack and dealer_blackjack:
            print("Both have Blackjack. It's a tie!")
        elif player_blackjack:
            print("Blackjack! You win!")
        elif dealer_blackjack:
            print("Dealer has Blackjack. Dealer wins!")
        elif player_score > 21:
            print("You went bust. Dealer wins!")
        elif dealer_score > 21:
            print("Dealer went bust. You win!")
        elif player_score > dealer_score:
            print("You win!")
        elif dealer_score > player_score:
            print("Dealer wins!")
        else:
            print("It's a tie!")

    def play(self):
        """Run one complete round."""
        print("\n========== BLACKJACK ==========")
        self.deal_initial_cards()

        player_score = self.calculate_score(self.player_hand)
        dealer_score = self.calculate_score(self.dealer_hand)

        # Check for Blackjack immediately after the initial deal.
        if player_score == 21 or dealer_score == 21:
            self.show_result()
            return

        self.player_turn()

        if self.calculate_score(self.player_hand) <= 21:
            self.dealer_turn()

        self.show_result()


def main():
    """Start rounds until the player chooses to quit."""
    while True:
        game = BlackjackGame()
        game.play()

        again = input("\nPlay another round? (y/n): ").strip().lower()

        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
