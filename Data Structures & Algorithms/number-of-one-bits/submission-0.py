class Solution:
    def hammingWeight(self, n: int) -> int:
        #23/2 = 11 % 1
        #11/2 = 5 % 1
        #5/2 = 2 % 1
        #2/2 = 1 % 0
        #1/2 = 0 % 1


        #50
        #50/2 = 25 % 0
        #25/2 = 12 % 1
        #12/2 = 6 % 0
        #6/2 = 3 % 0
        #3/2 = 1 % 1
        #1/2 = 0 % 1

        target = n
        result = []

        while target != 0:
            result.append(target % 2)
            target = math.floor(target/2)
        
        count = len([x for x in result if x == 1])
        return count