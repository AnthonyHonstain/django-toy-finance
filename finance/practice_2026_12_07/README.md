# Python refresher

Six short drills in [`python_refresher.py`](python_refresher.py). Start with the first three for a 10-minute pass, or work through all six. Each drill has its own test and can be done in any order.

## Use the stubs

Remove the skip marker for one drill in [`test_python_refresher.py`](../tests/practice_2026_12_07/test_python_refresher.py). Run just that test from the repo root in the `django-finance` environment.

```sh
python -m pytest -q finance/tests/practice_2026_12_07/test_python_refresher.py -k dataclass
```

Use the test suffix to switch drills.

| Test suffix | Rep |
| --- | --- |
| `dataclass` | Build a dataclass with a list default. Make two instances, change one, and check the other. |
| `slicing` | Take the last `n` items and reverse their order. Include `n = 0` and a count bigger than the input. |
| `grouping` | Group signed amounts by user with `defaultdict` and keep each user's input order. |
| `ranking` | Sort a mapping by descending cents and ascending name on ties, then take the first `k`. |
| `map` | Format each pair from an iterator and return the resulting list. |
| `enum` | Add a `StrEnum` member and convert a string safely when its value may be unknown. |

## Repeat from a blank editor

Pick a green drill and recreate it from its test alone. For a second rep, rewrite the `map()` drill with a list comprehension, group amounts with a plain dictionary, or use a `deque` to take the first three IDs from a FIFO queue you populate yourself. For a quick REPL check, predict which changes after `copy_ids = ids[:]` when you append to `copy_ids`.

## Earlier examples

- The May wallet run used a dataclass and an enum for ledger entries. Your notes also record getting hung up on `map()` in the top-customer formatter. [Wallet implementation](../wallet_practice_2026_05_23_01/wallet_impl.py) · [Your May notes](../wallet_practice_2026_05_23_01/README_NOTES.md)
- The older wallet run used `defaultdict` and `deque` for ranking. The September subscription run explored `StrEnum` and `auto()`. [Older wallet implementation](../wallet_practice_2025_10_12_01/wallet_impl.py) · [September subscription implementation](../subscription_ledger_2026_09_13_01/subscription_impl.py)
