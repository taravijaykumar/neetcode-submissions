class Solution:
    def rob(self, nums: List[int]) -> int:
        def robb(nums):
            n = len(nums)
            if n <= 2:
                return max(nums)

            rob = [0] * (n)
            
            rob[0] = nums[0]
            rob[1] = max(nums[0], nums[1])

            for i in range(2, n):
                rob[i] = max(nums[i] + rob[i-2], rob[i-1])
            
            return rob[n-1]
        
        if len(nums) == 1:
            return nums[0]
        return max(robb(nums[1:]), robb(nums[:-1]))
        