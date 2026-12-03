"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda interval: interval.start)
        prev = Interval(0, 0)
        for interval in intervals:
            if interval.start < prev.end:
                return False
            prev = interval
        return True
