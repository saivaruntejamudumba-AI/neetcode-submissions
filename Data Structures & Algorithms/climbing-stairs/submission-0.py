class Solution:
    def climbStairs(self, n: int) -> int:
        ##
        # for n = 5, we can either take a step of 1 or 2 at each point so we recursively need to calculate the steps needed, so we pick DP and Bottoms up, so we start from 5 and work back to 1. this aligns as fibonacci, and we need to keep adding two nums and shift our pointer to the latest two
        ##

        one, two = 1, 1
        # we need to loop only n-1 times as we already have the other two values set
        # for n = 5 the array would be 
        # 0 1 2 3 4 5 -> arr 
        # 8 5 3 2 1 1 -> fib
        for i in range(n-1):
            temp = one
            one = one +two
            two = temp
        
        return one

        