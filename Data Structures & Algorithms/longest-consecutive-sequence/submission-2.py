class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ## Time complexity: O(n)
        ## Space complexity: O(n)
        store = set(nums) # unique values 
        longest = 0

        # iterate through unique set
        for num in store:
        # we find the first num of the sequence -> calc seq length from there
        # first num = num-1 not in store
            if (num-1) not in store:
                length = 1
                while (num+length) in store:
                    length += 1
                longest = max(length, longest)
        return longest

        