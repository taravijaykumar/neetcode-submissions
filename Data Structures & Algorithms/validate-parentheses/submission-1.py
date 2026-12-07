class Solution:
    def isValid(self, s: str) -> bool:
        res = []
        brackets = {']' : '[', ')' : '(', '}' : '{'}
        for char in s:
            if char in brackets.values():
                res.append(char)
            else:
                if res and res[-1] == brackets[char]:
                    res.pop()
                else:
                    return False
        return len(res) == 0

        