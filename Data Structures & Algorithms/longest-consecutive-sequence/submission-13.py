class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        c = set(nums)
        longest = 0

        for num in nums:
            if num - 1 not in c:
                temp = 1
                while num + temp in c:
                    temp += 1
                longest = max(longest, temp)
        return longest
