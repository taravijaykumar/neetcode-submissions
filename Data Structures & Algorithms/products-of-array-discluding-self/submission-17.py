class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        c = Counter(nums)

        if c.get(0, 0) > 1:
            return [0] * len(nums)
        
        prod_no_zero = 1
        for num, count in c.items():
            if num != 0:
                prod_no_zero *= (num ** count)

        res = []
        for num in nums:
            if c.get(0,0) > 0:
                res.append(0 if num!=0 else prod_no_zero)
            else:
                res.append(prod_no_zero // num)

        return res