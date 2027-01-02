class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # find max area = min(heights[i], heights[j])*abs(i-j)

        res = 0
        l = 0
        r = len(heights)-1

        while l < r:
            width = r-l
            area = min(heights[l], heights[r])*width
            res = max(res, area)
            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        
        return res


        