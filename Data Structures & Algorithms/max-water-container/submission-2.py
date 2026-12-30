class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # TC: O(n), SC: O(1)
        # Approach: two pointers, assign one at the start and one at the end, calculate area, then move the pointer that has less height(l ->, r <-)
        l = 0
        r = len(heights) - 1
        res = 0
        while l < r:
            width = r-l
            height = min(heights[l], heights[r])
            area = width * height
            res= max(res, area)

            if heights[l] <= heights[r]:
                l+=1
            else:
                r-=1
            
        return res

        # for l in range(len(heights)-1):
        #     for r in range(len(heights)-1, -1, -1):
        #         if r <= l:
        #             continue
        #         width = r-l
        #         height = min(heights[l], heights[r])
        #         area = max(area, width*height)
        
        # return area
                
        