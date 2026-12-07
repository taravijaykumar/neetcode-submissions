class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        from collections import Counter
        maps = Counter(nums)

        for num in nums:
            if maps[num] > 1:
                return True

        return False
