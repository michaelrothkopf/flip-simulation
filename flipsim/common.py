import enum
from collections.abc import Callable
from dataclasses import dataclass

NUM_TOTAL_CARDS = 78
ALL_CARDS = set(range(1, 13, 1))


class PlayerState(enum.Enum):
    IN = enum.auto()
    OUT = enum.auto()
    BUSTED = enum.auto()


class TurnAction(enum.Enum):
    HIT = enum.auto()
    GO_OUT = enum.auto()


class TurnResultType(enum.Enum):
    IN = enum.auto()
    OUT = enum.auto()
    BUSTED = enum.auto()
    WON = enum.auto()


@dataclass
class TurnResult:
    result_type: TurnResultType
    drawn_card: int = -1


@dataclass
class RoundState:
    out_counts: dict[int, int]


type DrawFunction = Callable[[], int]
