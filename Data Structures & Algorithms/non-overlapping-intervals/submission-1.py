class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[0])
        res = 0
        n = len(intervals)

        # sorted
        # if i+1 overlap with i, remove i+1?
        # 
        prev = intervals[0]

        for i in range(1, n):
            # overlap
            if intervals[i][0] < prev[1]:
                # remove min(i, prev)
                if intervals[i][1] < prev[1]:
                    prev = intervals[i]
                res += 1
            else:
                prev = intervals[i]

        return res