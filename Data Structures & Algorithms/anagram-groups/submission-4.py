from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        c = defaultdict(list)
        for s in strs:
            k = tuple(sorted(s))
            c[k].append(s)

        return list(c.values())
