class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)
        m = len(s2)

        if n > m:
            return False

        c1 = Counter(s1)
        window = Counter(s2[:n])

        if c1 == window:
            return True

        for right in range(n, m):
            left = right - n

            window[s2[right]] += 1
            window[s2[left]] -= 1

            if window[s2[left]] == 0:
                del window[s2[left]]

            if window == c1:
                return True

        return False