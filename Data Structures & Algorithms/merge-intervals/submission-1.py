class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x:x[0])
        output = []

        for interval in intervals:
            if len(output) == 0 or interval[0] > output[-1][1]:
                output.append(interval)
            else:
                newIn = [output[-1][0], max(output[-1][1], interval[1])]
                output[-1] = newIn

        return output