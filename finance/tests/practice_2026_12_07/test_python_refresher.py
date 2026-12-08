from dataclasses import is_dataclass
from types import MappingProxyType

import pytest

from finance.practice_2026_12_07.python_refresher import (
    PlanType,
    WalletDraft,
    format_customers,
    group_amounts,
    parse_plan,
    recent_ids,
    top_customers,
)


@pytest.mark.skip(reason="Enable when practicing dataclasses.")
def test_dataclass() -> None:
    assert is_dataclass(WalletDraft)
    draft = WalletDraft("ada")
    another = WalletDraft("ada")

    assert draft.user == "ada"
    assert draft.tags == []
    assert draft == another
    draft.tags.append("review")
    assert another.tags == []


@pytest.mark.skip(reason="Enable when practicing slicing.")
def test_slicing() -> None:
    ids = ["tx1", "tx2", "tx3"]
    recent = recent_ids(ids, 2)

    assert recent == ["tx3", "tx2"]
    assert recent_ids(ids, 0) == []
    assert recent_ids(ids, 10) == ["tx3", "tx2", "tx1"]
    assert recent_ids([], 2) == []
    recent.append("tx4")
    assert ids == ["tx1", "tx2", "tx3"]


@pytest.mark.skip(reason="Enable when practicing dictionary grouping.")
def test_grouping() -> None:
    rows = iter([("ada", 250), ("lin", 0), ("ada", -40)])
    assert group_amounts(rows) == {"ada": [250, -40], "lin": [0]}
    assert group_amounts([]) == {}


@pytest.mark.skip(reason="Enable when practicing tuple sort keys.")
def test_ranking() -> None:
    totals = MappingProxyType({"zoe": 300, "ada": 300, "lin": 100})

    assert top_customers(totals, 2) == [("ada", 300), ("zoe", 300)]
    assert top_customers(totals, 0) == []
    assert top_customers({}, 1) == []


@pytest.mark.skip(reason="Enable when practicing map().")
def test_map() -> None:
    rows = iter([("ada", 250), ("lin", -40)])
    assert format_customers(rows) == ["ada(250)", "lin(-40)"]
    assert format_customers([]) == []


@pytest.mark.skip(reason="Enable when practicing string enums.")
def test_enum() -> None:
    assert parse_plan("basic") is PlanType.BASIC
    assert parse_plan("pro") is PlanType("pro")
    assert parse_plan("PRO") is None
    assert parse_plan("enterprise") is None
