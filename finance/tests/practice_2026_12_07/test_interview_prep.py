import pytest

from finance.practice_2026_12_07.interview_prep import Solution


def test_example() -> None:
    solution = Solution()
    assert solution.solve([1, 2, 3]) == -1
