class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if not nums or len(nums) == 1:
            return False

        return not len(nums) == len(list(set(nums)))

         