class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #brute force, only check numbers on the right
        if len(numbers) < 2:
            return []

        for i in range(len(numbers)):
            diff = target - numbers[i]
            cur_l=i+1
            cur_r = len(numbers)-1
            while cur_l <= cur_r:
                m = (cur_r+cur_l) // 2
                if numbers[m] == diff:
                    return [i+1, m+1]
                elif numbers[m] < diff:
                    cur_l = m+1
                else:
                    cur_r = m-1

        
