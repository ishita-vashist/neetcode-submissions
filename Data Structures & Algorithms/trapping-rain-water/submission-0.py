class Solution:
    def trap(self, height: List[int]) -> int:
        # trapped water needs bar left + right of it
        # amount of water = min(height[l], heigh[r]) - height[cur]
        # where l and r are the furthest apart possible, and each index inbetween has a lower height than both

        res = 0

        l = 0
        r = len(height)-1

        while l < r:
            while l<r and height[l+1] >= height[l]:
                l+= 1
            while l<r and height[r-1] >= height[r]:
                r -= 1
            
            if not (height[l] and height[r]):
                break

            shorter = 0
            if height[l] < height[r]:
                shorter = l
            else:
                shorter = r

            for i in range(l+1, r):
                if height[i]<height[shorter]:
                    res += height[shorter]-height[i]
                    height[i] = height[shorter]
        
        return res
            


