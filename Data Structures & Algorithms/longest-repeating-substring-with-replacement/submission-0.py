class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {} # XYYX
        res = 0
        
        l = 0
        maxf = 0
        for r in range(len(s)): # 1
            count[s[r]] = 1 + count.get(s[r], 0) #x:1, y:1
            maxf = max(maxf, count[s[r]]) #1

            while (r - l + 1) - maxf > k: 
                count[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1) #1

        return res

            
            

        