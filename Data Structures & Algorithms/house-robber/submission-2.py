class Solution:
    def rob(self, nums: List[int]) -> int:
        '''
        rob[0] = 0
        rob[1] = max(rob[0], rob[1])
        rob[2] = max(rob[3] + rob[1], rob[2])
        '''
        n = len(nums)
        if n <= 2:
            return max(nums)

        rob = [0] * (n)
        
        rob[0] = nums[0]
        rob[1] = max(nums[0], nums[1])

        for i in range(2, n):
            rob[i] = max(nums[i] + rob[i-2], rob[i-1])
        
        print(rob)
        return rob[n-1]
        