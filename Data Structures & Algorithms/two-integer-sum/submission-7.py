class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = dict()

        for i, num in enumerate(nums):
            pairs[num] = i
        
        print(pairs)
        for i, num in enumerate(nums):
            if target - num in pairs and i != pairs[target-num]:
                return [i, pairs[target-num]]
        


