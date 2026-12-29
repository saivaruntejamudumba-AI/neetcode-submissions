class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        # computing prefix products on result array from 0->n
        pref =1
        for i in range(len(nums)):
            res[i] *= pref # this computes the prefix product of all the numbers before that index and stored on the result array
            pref *=nums[i]
        
        suff = 1
        for i in range(len(nums))[::-1]:
            res[i] *= suff
            suff *= nums[i]

        return res
