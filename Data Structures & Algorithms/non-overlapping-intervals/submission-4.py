class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[0])
        res = 0
        n = len(intervals)

        # sorted
        # if i+1 overlap with i, remove i+1?
        # 
        prevEnd = intervals[0][1]

        for i in range(1, n):
            # overlap
            if intervals[i][0] < prevEnd:
                # remove min(i, prev)
                if intervals[i][1] < prevEnd:
                    prevEnd = intervals[i][1]
                res += 1
            else:
                prevEnd = intervals[i][1]

        return res