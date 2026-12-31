class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = set()

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in seen:
                for j in range(i):
                    if nums[j] == diff:
                        return [j, i]
            seen.add(nums[i])
        
