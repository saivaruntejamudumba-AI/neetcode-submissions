class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #Two pointer Approach: We start with buy at 0 and then sell at next index
        # we keep moving r to the next one until buy price is lower than sell price
        # if buy price is greater than sell price at r index, then we shift the buy price to r and increment r
        # TC: O(n), SC: O(1)
        l = 0
        r = 1
        maxProfit = 0

        while r<len(prices):
            
            if prices[l] < prices [r]:
                currProfit = prices[r] - prices[l]
                maxProfit  = max(maxProfit, currProfit)
            else:
                l=r # we move the buy price to the lowest so we can capture the maxProfit
            r += 1
        return maxProfit



             
        