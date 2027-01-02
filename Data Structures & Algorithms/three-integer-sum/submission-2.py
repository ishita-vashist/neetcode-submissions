class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) < 3:
            return []
        nums.sort()
        res = []
        i = 0
        while i < len(nums)-2:
            target = -nums[i]
            l = i+1
            r = len(nums)-1
            while l < r:
                sum = nums[l] + nums[r]
                if sum == target:
                    res.append([-target, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                elif sum < target:
                    l += 1
                else:
                    r -= 1
            i+=1
            while i < len(nums)-2 and nums[i] == nums[i-1]:
                i += 1
        return res
