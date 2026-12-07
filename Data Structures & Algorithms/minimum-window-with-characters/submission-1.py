class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return ""

        t_counts = Counter(t)
        window = {}
        have = 0
        need = len(t_counts)

        res = [-1, -1]
        res_len = float("inf")

        left = 0
        for right in range(len(s)):
            c = s[right]
            window[c] = window.get(c, 0) + 1

            if c in t_counts and window[c] == t_counts[c]:
                have += 1

            while have == need:
                if (right - left + 1) < res_len:
                    res = [left, right]
                    res_len = right - left + 1

                window[s[left]] -= 1
                if s[left] in t_counts and window[s[left]] < t_counts[s[left]]:
                    have -= 1
                left += 1

        l, r = res
        return "" if res_len == float("inf") else s[l:r+1]
