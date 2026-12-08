"""Small Python drills based on the wallet and subscription practice runs."""

from collections import defaultdict
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from enum import StrEnum


@dataclass
class WalletDraft:
    """Make this a dataclass with a required user and fresh tags for each wallet."""

    user: str
    tags: list[str] = field(default_factory=list)
    # REMEMBER dataclass automatically makes a constructor, readable rep, and field based equality


def recent_ids(ids: list[str], count: int) -> list[str]:
    """Return up to count IDs, newest first, from an oldest-first list.

    Count is nonnegative. Return a new list and leave ids in its original order.
    """
    trim = len(ids) - count
    result = ids[trim:]
    result.reverse()
    return result


def group_amounts(rows: Iterable[tuple[str, int]]) -> dict[str, list[int]]:
    """Group signed cents by user with defaultdict, keeping each user's row order."""
    user_amount = defaultdict[str, list[int]](list)
    for row in rows:
        user_amount[row[0]].append(row[1])
    return user_amount


def top_customers(totals: Mapping[str, int], k: int) -> list[tuple[str, int]]:
    """Return up to k (user, cents) pairs, highest total first.

    Break ties by user name in ascending order. Assume k is nonnegative.
    """
    temp = [(key, value) for key, value in totals.items()]
    temp.sort(key=lambda x: x[0], reverse=False)
    temp.sort(key=lambda x: x[1], reverse=True)
    return temp[:k]


def format_customers(rows: Iterable[tuple[str, int]]) -> list[str]:
    """Use map() to return labels such as 'ada(250)' in the input order."""
    return list(map(lambda x: f"{x[0]}({x[1]})", rows))


class PlanType(StrEnum):
    """Add the pro plan alongside basic."""

    BASIC = "basic"
    PRO = "pro"


def parse_plan(raw: str) -> PlanType | None:
    """Parse basic or pro exactly as spelled, or return None for unknown names."""
    if raw not in PlanType:
        return None
    match PlanType(raw):
        case PlanType.BASIC:
            return PlanType.BASIC
        case PlanType.PRO:
            return PlanType.PRO
        case _:
            return None
