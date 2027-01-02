class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #hash map
        nums.sort()
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        res= []
        for i in range(len(nums)):
            count[nums[i]] -= 1
            if i and nums[i] == nums[i-1]:
                continue

            for j in range(i+1, len(nums)):
                count[nums[j]] -= 1
                if j-1 > i and nums[j] == nums[j-1]:
                    continue

                diff = -(nums[i] + nums[j])
                if count.get(diff, 0):
                    res.append([nums[i], nums[j], diff])
                    
            for j in range(i+1, len(nums)):
                count[nums[j]] += 1
        
        return res
            
