class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        
        seqs = {}
        arr = set(nums)
        seen = set()

        for num in nums:
            if num-1 not in arr and num not in seen:
                seqs[num] = 1
                i = 1
                while num + i in arr:
                    seqs[num] += 1
                    i += 1
            seen.add(num)

        return max(seqs.values())



        

