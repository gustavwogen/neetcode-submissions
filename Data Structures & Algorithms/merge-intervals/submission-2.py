class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda interval: interval[0])
        res = [[intervals[0][0], intervals[0][1]]]
        for start, finish in intervals[1:]:
            last_start, last_finish = res[-1][0], res[-1][1]
            if start > last_finish:
                res.append([start, finish])
            else:
                res[-1][1] = max(finish, last_finish)
                
        return res