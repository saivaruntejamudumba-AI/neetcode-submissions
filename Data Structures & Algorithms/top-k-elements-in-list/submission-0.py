class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        fre = {}
        sorted_nums= sorted(nums)
        for num in nums:
            fre[num] = 1 + fre.get(num, 0)
        
        # Sorted by value in descending
        fre= dict(sorted(fre.items(), key=lambda item: item[1], reverse=True))
        res=[i for i, j in fre.items()]
        return res[:k]