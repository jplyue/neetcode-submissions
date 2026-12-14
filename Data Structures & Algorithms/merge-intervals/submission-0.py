class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x:x[0])
        output = []

        # output = []
        # interval = [1,3]

        # output = [1,3]
        # # overlap
        # interval = [1,6] | [3, 4] | [2,6]

        # #no overlap
        # interval = [4,5]


        for interval in intervals:
            if len(output) == 0 or interval[0] > output[-1][1]:
                output.append(interval)
            else:
                newIn = [min(output[-1][0], interval[0]), max(output[-1][1], interval[1])]
                output[-1] = newIn

        return output