class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # [1,7,2,5,4,7,3,6]
        # if len(heights) < 2:
        #     return 0
        max_prod = 0
        i = 0
        j = len(heights) - 1

        while i < j:
            prod = min(heights[i], heights[j]) * (j - i)

            max_prod = max(prod, max_prod)

            if heights[i] <= heights[j]:
                i += 1
            else:
                j -=1
            
        return max_prod


