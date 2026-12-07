from collections import Counter
class Solution:
    # (1,2,1,0....):["cat", "act"]....
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if not strs:
            return [[""]]
        
        counts = defaultdict(list)

        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            counts[tuple(count)].append(s)
        return list(counts.values())

        