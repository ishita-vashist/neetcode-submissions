class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        freq = [[] for _ in range(len(nums)+1)]

        for num in nums:
            seen[num] = seen.get(num, 0) + 1
        
        for i in seen.keys():
            freq[seen[i]].append(i)
        
        res = []
        
        for i in range(len(nums), 0, -1):
            for j in range(len(freq[i])):
                res.append(freq[i][j])

                if len(res) == k:
                    return res


