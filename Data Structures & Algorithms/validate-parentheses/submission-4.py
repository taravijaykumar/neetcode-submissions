class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        pairs = {
            ")": "(",
            "]": "[",
            "}": "{"            
        }

        for char in s:
            if char in pairs.values():
                stack.append(char)
            else:
                if stack:
                    top = stack.pop()
                    if top != pairs[char]:
                        return False
                else:
                    return False
        
        if len(stack) == 0:
            return True
        return False

        