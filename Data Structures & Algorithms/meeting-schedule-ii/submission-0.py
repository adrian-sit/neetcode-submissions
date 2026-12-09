"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = sorted([interval.start for interval in intervals])
        end = sorted([interval.end for interval in intervals])

        count = current = 0
        l = r = 0

        while l < len(intervals):
            if start[l] < end[r]:
                l += 1
                current += 1
            else:
                r += 1
                current -= 1
            count = max(count, current)

        return count