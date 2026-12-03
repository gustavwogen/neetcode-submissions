class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        prev_end = float("-inf")
        for i, (start, end) in enumerate(intervals):
            if start < prev_end and end >= prev_end:
                intervals[i] = None
            else:
                prev_end = end
        res = 0
        for interval in intervals:
            if interval is None:
                res += 1

        return res