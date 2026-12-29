class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        # A min-heap is perfect for this because it always keeps the smallest element at the top.
        # By pushing (frequency, value) pairs into the heap and removing the smallest whenever the heap grows beyond size k, 
        # we ensure that the heap always contains the top k most frequent elements.
        #In the end, the heap holds exactly the k values with the highest frequencies.
        heap=[]
        for num in count.keys():
            heapq.heappush(heap, (count[num], num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res
    # Time complexity: O(nlogk)
    # Space complexity: O(n+k)