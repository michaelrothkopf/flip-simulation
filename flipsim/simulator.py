import random
import time

from .common import ALL_CARDS, PlayerState, RoundState
from .player import (
    BasePlayer,
    DeepStrategicPlayer,
    RandomPlayer,
    SingleRoundStrategicPlayer,
)


class Deck:
    def __init__(self) -> None:
        self.cards = []
        self.reset()

    def reset(self) -> None:
        self.cards = []
        for card in ALL_CARDS:
            for _ in range(card):
                self.cards.append(card)
        random.shuffle(self.cards)

    def draw(self) -> int | None:
        if len(self.cards) <= 0:
            return None
        return self.cards.pop()

    def is_empty(self) -> bool:
        return len(self.cards) <= 0


class Simulator:
    def __init__(self) -> None:
        self.players: list[BasePlayer] = []
        self.round_state: RoundState = RoundState({})
        self.deck = Deck()

    def add_player(self, player: BasePlayer) -> None:
        """Adds a player to the simulation

        Args:
            player (BasePlayer): The player to add
        """
        self.players.append(player)

    def initialize_round_state(self) -> None:
        """Resets all counts to zero for the current round"""
        self.round_state.out_counts = {}
        for card in ALL_CARDS:
            self.round_state.out_counts[card] = 0
        self.deck.reset()

    def draw(self) -> int:
        """Draws the top card from the deck

        Reshuffles the deck if no cards present

        Returns:
            int: The card
        """
        if self.deck.is_empty():
            self.initialize_round_state()
        card = self.deck.draw()
        return card or -1  # deck is reset, will always return card

    def is_round_over(self) -> bool:
        """Checks if there are still players in the round

        Returns:
            bool: True if round is over (all out or busted), False if ongoing
        """
        for player in self.players:
            if player.state == PlayerState.IN:
                return False
        return True

    def simulate_round(self) -> None:
        """Simulates a round of play"""
        self.initialize_round_state()
        while not self.is_round_over():
            for player in self.players:
                result = player.do_turn(self.round_state, self.draw)
                if result.drawn_card != -1:
                    self.round_state.out_counts[result.drawn_card] += 1
        for player in self.players:
            player.finish_round()

    def simulate_n_rounds(self, n: int) -> None:
        """Simulates n rounds of play

        Args:
            n (int): The number of rounds to simulate
        """
        last_time = round(time.time() * 1000)
        initial_time = last_time
        for i in range(n):
            if i % 100 == 0:
                current_time = round(time.time() * 1000)
                difference = current_time - last_time
                last_time = current_time
                print(f"[{i}/{n}] {difference}ms ({difference / 1000.0}s)")
            self.simulate_round()
        final_time = round(time.time() * 1000)
        difference = final_time - initial_time
        print(f"Complete! Took {difference}ms ({difference / 1000.0}s)")

    def display_results(self) -> None:
        print("Simulation results:")
        print(f"Total players: {len(self.players)}")
        mean_score = (
            sum([player.get_total_score() for player in self.players])
            * 1.0
            / len(self.players)
        )
        print(f"Mean Score: {mean_score}")
        print(f"Individual scores: {[str(player) for player in self.players]}")

    def get_score_table(self) -> list[tuple[str, int]]:
        score_table = []
        for player in self.players:
            score_table.append((player.get_name(), player.get_total_score()))
        return score_table


class SimulatorFactory:
    @staticmethod
    def create(schema: dict[str, int]) -> Simulator:
        """Creates a new simulator with the specified counts of each player type

        For example, to create a simulation with 2 single strategic, 1 deep (2), 1 deep (4), and 1 random player:
        schema = {
            "single": 2,
            "deep.2": 1,
            "deep.4": 1,
            "random": 1,
        }

        Args:
            schema (dict[str, int]): The schema for the simulation

        Returns:
            Simulator: The created simulator
        """
        simulator = Simulator()
        for player_type, count in schema.items():
            if player_type.startswith("deep"):
                for _ in range(count):
                    simulator.add_player(DeepStrategicPlayer(int(player_type[5:])))
                continue
            if player_type.startswith("single"):
                constructor = SingleRoundStrategicPlayer
            elif player_type.startswith("random"):
                constructor = RandomPlayer
            else:
                raise ValueError(f'Invalid player type "{player_type}"')
            for _ in range(count):
                simulator.add_player(constructor())
        return simulator
