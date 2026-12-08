from finance.practice_2026_11_12.interview_prep import Solution


class TestPractice:
    def test_single_element(self):
        solution = Solution()
        assert solution.merge([[1, 2]]) == [
            [1, 2]
        ], "Expect no change on single element merge"

    def test_multiple_no_overlap(self):
        solution = Solution()
        assert solution.merge([[1, 2], [3, 5]]) == [
            [1, 2],
            [3, 5],
        ], "Expect no change without overlap"

    def test_multiple_overlap_merge(self):
        solution = Solution()
        assert solution.merge([[1, 2], [2, 5]]) == [
            [1, 5]
        ], "Expect merge to single element"
        assert solution.merge([[1, 6], [2, 3]]) == [
            [1, 6]
        ], "Expect merge to single element"

    def test_knap(self):
        solution = Solution()
        assert solution.solveKnapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 5
