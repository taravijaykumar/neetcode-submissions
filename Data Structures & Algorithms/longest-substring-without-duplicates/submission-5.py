class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        seen = {}  # Dictionary to store the last seen index of each character
        start = 0  # Start index of the current substring

        for i, char in enumerate(s):
            # If the character is a duplicate within the current substring
            if char in seen and seen[char] >= start:
                start = seen[char] + 1  # Move the start past the last occurrence
            
            # Update the last seen index of the current character
            seen[char] = i

            # Calculate the length of the current substring
            max_length = max(max_length, i - start + 1)

        return max_length
        