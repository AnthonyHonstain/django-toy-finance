class Solution:

    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        result = []
        intervals.sort()
        result.append(intervals[0])  # Seed one so we have a previous

        for current in intervals[1:]:
            prev = result[-1]
            # What are the options?
            #   overlap prev and current
            if prev[1] >= current[0]:
                prev[1] = max(prev[1], current[1])
            else:
                result.append(current)
        return result

    def solveKnapsack(self, profits: list[int], weights: list[int], capacity: int):
        memo: dict[tuple[int, int, int], int] = {}

        def recur(i, profit, cap):
            if i == len(profits):
                if cap < 0:
                    return 0
                return profit
            tmp = (i, profit, cap)
            if tmp in memo:
                return memo[tmp]
            best = max(
                recur(i + 1, profit + profits[i], cap - weights[i]),  # Use it
                recur(i + 1, profit, cap),  # skip it
            )
            memo[tmp] = best
            return memo[tmp]
            # print(self.memo)

        return recur(0, 0, capacity)
