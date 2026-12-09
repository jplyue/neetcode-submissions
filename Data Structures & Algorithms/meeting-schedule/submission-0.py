"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # 1. sort the interval
        # 2. compare item[i][1] < item[i+1][0]
        sortedIntervals = sorted(intervals, key=lambda x:x.start)

        for i in range(1, len(intervals)):
            if sortedIntervals[i-1].end > sortedIntervals[i].start:
                return False

        return True