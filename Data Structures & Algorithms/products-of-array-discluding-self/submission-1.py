class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        zeros = 0
        for num in nums:
            if num == 0:
                zeros +=1
            else:
                prod *=num
        if zeros > 1:
            prod = 0
        
        res = []
        for num in nums:
            if num == 0:
                    res.append(prod)
            elif zeros == 1:
                    res.append(0)
            else: 
                res.append(prod // num)

        return res