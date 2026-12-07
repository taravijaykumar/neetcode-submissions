class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        indexs = {}

        for i, num in enumerate(nums):
            indexs[num] = i

        for i, num in enumerate(nums):
            diff = target - num
            if diff in indexs.keys() and i != indexs[diff]:
                return [i, indexs[diff]]
        