class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda interval: interval[0])
        print(f"{intervals = }")
        prev_start, prev_finish = intervals[0]
        ranges = {prev_start: prev_finish}
        for interval in intervals[1:]:
            print(ranges)
            start, finish = interval
            if start > prev_finish:
                ranges[start] = finish
                prev_start = start
                prev_finish = finish
            else:
                ranges[prev_start] = max(prev_finish, finish)
                prev_finish = max(prev_finish, finish)
                prev_start = min(prev_start, start)
          
        return [[start, finish] for start, finish in ranges.items()]