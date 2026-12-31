class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums.sort()

        res = 1

        streak = 0
        i= 0
        while i < len(nums)-1:
            if nums[i+1] == nums[i]+1:
                streak += 1

            elif nums[i+1] > nums[i]+1:
                res = max(res, streak+1)
                streak = 0
            i += 1
        
        res = max(res, streak+1)
        return res
        

