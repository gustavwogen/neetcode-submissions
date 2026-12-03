class Solution:
    def insert(
        self, intervals: List[List[int]], newInterval: List[int]
    ) -> List[List[int]]:
        if not intervals:
            return [newInterval]

        idx = None
        for i in range(len(intervals) - 1, -1, -1):
            if newInterval[0] >= intervals[i][0]:
                idx = i + 1
                break
        if idx == len(intervals):
            intervals.append(newInterval)
        elif idx is None:
            intervals = [newInterval] + intervals
        else:
            intervals.insert(idx, newInterval)

        return self._merge_intervals(intervals)

    def _merge_intervals(self, intervals: List[List[int]]) -> List[List[int]]:
        print(intervals)
        merged_intervals = []
        prev_end = float("-inf")
        for i, (start, end) in enumerate(intervals):
            if start > prev_end:
                merged_intervals.append([start, end])
                prev_end = max(prev_end, end)
            else:
                prev_end = max(prev_end, end)
                merged_intervals[-1][1] = prev_end

        return merged_intervals
