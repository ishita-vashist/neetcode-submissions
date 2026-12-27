class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if len(nums) == 0:
            return []

        res = [1] * len(nums)

        for i in range(1, len(nums)):
            res[i] = res[i-1]*nums[i-1]
        
        cur_suffix = 1
        for i in range(len(nums)-2, -1, -1):
            cur_suffix *= nums[i+1]
            res[i] = cur_suffix*res[i]
        
        return res