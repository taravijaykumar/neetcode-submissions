class Solution:
    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        print(res)
        return res


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            # Find the separator ('#') to extract the length of the string
            j = i
            while j < len(s) and s[j] != "#":
                j += 1

            # Extract the length prefix and calculate string boundaries
            length = int(s[i:j])
            i = j + 1
            res.append(s[i:i + length])
            i += length
        
        return res

