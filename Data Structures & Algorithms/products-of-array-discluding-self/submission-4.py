class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        countZero = 0

        for num in nums:
            if num != 0:
                prod = prod * num # -6 
            else:
                countZero += 1

        if countZero > 1:
            return [0] * len(nums)
        
        res = []
        for num in nums:
            if num == 0:
                res.append(prod)
            else:
                if countZero > 0:
                    res.append(0)
                else:
                    res.append(int(prod/num))

        return res

        

        