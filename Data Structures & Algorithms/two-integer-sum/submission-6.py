class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if len(nums) < 2:
            return []
        
        A = []
        for i, n in enumerate(nums):
            A.append([n, i])

        A.sort()

        i=0
        j=len(nums)-1

        while i < j:
            res = A[i][0] + A[j][0]
            if res == target:
                return sorted([A[i][1], A[j][1]])
            elif res < target:
                i += 1
            else:
                j -= 1
           
        return []
