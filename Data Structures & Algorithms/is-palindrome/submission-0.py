class Solution:
    def isPalindrome(self, s: str) -> bool:
        if not s:
            return False
        if len(s) == 1:
            return True

        start = 0
        end = len(s)-1


        while start < end:
            while not s[start].isalnum() and start<end:
                start += 1
            while not s[end].isalnum() and start<end:
                end -= 1
            if s[start].lower() != s[end].lower():
                return False
            start += 1
            end -=1
        
        return True

        