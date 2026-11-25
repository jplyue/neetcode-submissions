class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # using 2 pointers left, right to review the price
        # use maxProfit to track the value
        # move left++, right++
        # if the right value > left, right is the min price, move left to right
        # if there is no max profit. return 0

        left = 0
        right = 1
        maxProfit = 0
        length = len(prices) #6

        for i in range(0, length):
            if(left >= length):
                break;
            if(right >= length):
                left += 1
                right = left+1

                if(right >= length):
                    break
                
            print(left, right)
            if(prices[right] < prices[left]):
                left = right
                right = left + 1
                continue

            currentProfit = prices[right] - prices[left] # -9, -5, -4,-3,-10
            maxProfit = max(currentProfit, maxProfit) # -3,
            
            right += 1;# 2 3 4 5 6

        return maxProfit



        