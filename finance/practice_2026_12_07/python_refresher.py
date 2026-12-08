"""Small Python drills based on the wallet and subscription practice runs."""

from collections.abc import Iterable, Mapping
from enum import StrEnum


class WalletDraft:
    """Make this a dataclass with a required user and fresh tags for each wallet."""

    user: str
    tags: list[str]

    def __init__(self, user: str) -> None:
        """Replace this placeholder with the dataclass-generated initializer."""
        raise NotImplementedError


def recent_ids(ids: list[str], count: int) -> list[str]:
    """Return up to count IDs, newest first, from an oldest-first list.

    Count is nonnegative. Return a new list and leave ids in its original order.
    """
    raise NotImplementedError


def group_amounts(rows: Iterable[tuple[str, int]]) -> dict[str, list[int]]:
    """Group signed cents by user with defaultdict, keeping each user's row order."""
    raise NotImplementedError


def top_customers(totals: Mapping[str, int], k: int) -> list[tuple[str, int]]:
    """Return up to k (user, cents) pairs, highest total first.

    Break ties by user name in ascending order. Assume k is nonnegative.
    """
    raise NotImplementedError


def format_customers(rows: Iterable[tuple[str, int]]) -> list[str]:
    """Use map() to return labels such as 'ada(250)' in the input order."""
    raise NotImplementedError


class PlanType(StrEnum):
    """Add the pro plan alongside basic."""

    BASIC = "basic"


def parse_plan(raw: str) -> PlanType | None:
    """Parse basic or pro exactly as spelled, or return None for unknown names."""
    raise NotImplementedError
