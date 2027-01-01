class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #Hash map
        if len(numbers)<2:
            return []

        map = defaultdict(int)
        for i in range(len(numbers)):
            diff = target - numbers[i]
            if diff in map:
                return [map[diff], i+1]
            map[numbers[i]] = i+1
        
