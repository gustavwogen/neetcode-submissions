class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        res = 0
        intervals.sort(key=lambda x: x[1])
        prev_end = float("-inf")
        for i, (start, end) in enumerate(intervals):
            if start < prev_end:
                res += 1
            else:
                prev_end = end

        return res