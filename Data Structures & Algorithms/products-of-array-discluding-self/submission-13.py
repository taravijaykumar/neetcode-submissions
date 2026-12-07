class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        counts = Counter(nums)
        if counts.get(0, 0) > 1:
            return [0] * len(nums)

        product_without_zeroes = 1
        for num, count in counts.items():
            if num != 0:
                product_without_zeroes *= num ** count
        
        output = []
        for num in nums:
            if counts.get(0, 0) > 0:
                output.append(0 if num!=0 else product_without_zeroes)
            else:
                output.append(product_without_zeroes//num)
        return output
