class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x:x[0])
        output = []

        for start,end in intervals:
            if not output or start > output[-1][1]:
                output.append([start, end])
            else:
                newIn = [output[-1][0], max(output[-1][1], end)]
                output[-1] = newIn

        return output