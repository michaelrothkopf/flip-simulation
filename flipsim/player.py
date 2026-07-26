import random

from .common import (
    ALL_CARDS,
    NUM_TOTAL_CARDS,
    DrawFunction,
    PlayerState,
    RoundState,
    TurnAction,
    TurnResult,
    TurnResultType,
)


class Hand:
    """Set wrapper class for cleanly managing a player's hand"""

    def __init__(self, other: "Hand | None" = None) -> None:
        # The cards in the hand
        self.cards: set[int] = set()
        if other is not None:
            self.cards = other.cards.copy()

    def take(self, card: int) -> bool:
        """Adds a card to the hand, if not a duplicate

        Args:
            card (int): The card to add

        Returns:
            bool: True if added, False if duplicate
        """
        if card in self.cards:
            return False
        self.cards.add(card)
        return True

    def reset(self) -> None:
        """Resets the hand (empties it)"""
        self.cards = set()

    def get_value(self) -> int:
        """Returns the total value of all cards in the hand

        Returns:
            int: The value of all cards combined
        """
        total_value = 0
        for card in self.cards:
            total_value += card
        return total_value

    def has(self, card: int) -> bool:
        """Checks if the card is in our hand

        Args:
            card (int): The card to check

        Returns:
            bool: True if has, False if does not have
        """
        return card in self.cards

    def get_cards(self) -> set[int]:
        """Gets the cards in the hand

        Returns:
            set[int]: All cards in the hand
        """
        return self.cards


class BasePlayer:
    """A reusable base agent to simulate a player

    Must implement choose_action in usable subclasses
    """

    def __init__(self) -> None:
        # Cumulative score across all rounds
        self.total_score: int = 0
        # Score this round
        self.current_score: int = 0
        # The state within this round
        self.state: PlayerState = PlayerState.IN
        # The cards we hold in this round
        self.hand: Hand = Hand()

    def choose_action(self, round_state: RoundState) -> TurnAction:
        """Chooses which action to perform in a given turn

        Args:
            round_state (RoundState): The state of the current round

        Returns:
            TurnAction: What action to take
        """
        return TurnAction.GO_OUT

    def do_turn(self, round_state: RoundState, draw: DrawFunction) -> TurnResult:
        """Executes a turn for the player

        Selects an action
        Performs the action
        Updates state
        Returns result

        Args:
            round_state (RoundState): The current tracked counts for the round
            draw (DrawFunction): A function to allow player to draw card

        Returns:
            TurnResult: Outcome of the turn
        """
        if self.state == PlayerState.IN:
            action = self.choose_action(round_state=round_state)
            if action == TurnAction.HIT:
                drawn_card = draw()
                success = self.hand.take(drawn_card)
                if success:
                    self.state = PlayerState.IN
                    self.current_score = self.hand.get_value()
                    return TurnResult(TurnResultType.IN, drawn_card=drawn_card)
                else:
                    self.state = PlayerState.BUSTED
                    self.current_score = 0
                    return TurnResult(TurnResultType.BUSTED, drawn_card=drawn_card)
            else:
                # if action == TurnAction.GO_OUT:
                self.state = PlayerState.OUT
                return TurnResult(TurnResultType.OUT)
        elif self.state == PlayerState.OUT:
            return TurnResult(TurnResultType.OUT)
        else:
            # elif self.state == PlayerState.BUSTED:
            return TurnResult(TurnResultType.BUSTED)

    def finish_round(self) -> int:
        """Posts a player's current round score to the total and resets the hand

        Returns:
            int: The total score after updating
        """
        self.total_score += self.current_score
        self.current_score = 0
        self.hand.reset()
        self.state = PlayerState.IN
        return self.total_score

    def get_total_score(self) -> int:
        """Returns the player's total score

        Returns:
            int: The total score
        """
        return self.total_score

    def get_name(self) -> str:
        return self.__class__.__name__

    def __str__(self) -> str:
        return f"{self.get_name()}[{self.get_total_score()}]"


class RandomPlayer(BasePlayer):
    """Player who selects hit or go out randomly

    Configuration name: "random"
    """

    def choose_action(self, round_state: RoundState) -> TurnAction:
        should_hit: bool = random.choice([True, False])
        if should_hit:
            return TurnAction.HIT
        else:
            return TurnAction.GO_OUT


class SingleRoundStrategicPlayer(BasePlayer):
    """Player who selects hit or go out based on a single round approximation

    Configuration name: "single"
    """

    def choose_action(self, round_state: RoundState) -> TurnAction:
        value_safe = 0
        for card in ALL_CARDS:
            if not self.hand.has(card):
                value_safe += (card) * (card - round_state.out_counts[card])
        value_bust = 0
        for card in self.hand.get_cards():
            value_bust += (self.current_score) * (card - round_state.out_counts[card])
        return TurnAction.HIT if value_safe > value_bust else TurnAction.GO_OUT


class DeepStrategicPlayer(BasePlayer):
    """Player who selects hit or go out based on a deep computation

    Configuration name: "deep.N", where N is the depth
    """

    def __init__(self, depth: int = 4) -> None:
        self.depth = depth
        super().__init__()

    def _expected_value(
        self, out_counts: dict[int, int], hand: Hand | None = None, depth: int = -1
    ) -> float:
        """Computes the expected final score obtainable from this state, looking ahead at most self.depth rounds

        Internal method

        Args:
            state (RoundState): The out counts for the current round
            depth (int): The depth to search to. Sentinel -1 by default to use self.depth

        Returns:
            float: The expected final score
        """

        # Initialize sentinels
        if depth == -1:
            depth = self.depth
        if hand is None:
            hand = self.hand

        score = hand.get_value()

        # Base case
        if depth == 0:
            return score

        all_cards_in_deck = NUM_TOTAL_CARDS - sum(out_counts.values())
        if all_cards_in_deck == 0:
            return score

        draw_value = 0.0

        for card in ALL_CARDS:
            this_card_in_deck = card * 1.0 - out_counts[card]

            if this_card_in_deck <= 0:
                continue

            probability = this_card_in_deck / all_cards_in_deck

            # Bust case
            contribution = 0.0
            # Safe draw case
            if not hand.has(card):
                new_hand = Hand(hand)
                new_hand.take(card)

                new_out_counts = out_counts.copy()
                new_out_counts[card] += 1

                contribution = self._expected_value(
                    hand=new_hand, out_counts=new_out_counts, depth=depth - 1
                )

            draw_value += probability * contribution

        # Choose to stop if drawing is worse
        return max(score, draw_value)

    def choose_action(self, round_state: RoundState) -> TurnAction:
        out_value = self.current_score
        draw_value = self._expected_value(out_counts=round_state.out_counts)
        if draw_value > out_value:
            return TurnAction.HIT
        else:
            return TurnAction.GO_OUT

    def get_name(self) -> str:
        return super().get_name() + f".{self.depth}"
