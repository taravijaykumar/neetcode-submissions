class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        num_set = set(nums)  # Convert to set for O(1) lookups
        max_len = 0
        
        for num in num_set:
            # Start a new sequence only if `num - 1` isn't in the set
            if num - 1 not in num_set:
                current_num = num
                current_len = 1
                
                # Extend the sequence
                while current_num + 1 in num_set:
                    current_num += 1
                    current_len += 1
                
                # Update the maximum length
                max_len = max(max_len, current_len)
        
        return max_len
        
        