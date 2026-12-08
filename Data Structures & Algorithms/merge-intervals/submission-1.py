class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals.sort(key=lambda x: x[0])
        res = [intervals[0]]

        for i in range(1, len(intervals)):
            start, end = intervals[i]

            if start > res[-1][1]:
                res.append(intervals[i])
            else:
                res[-1][1] = max(res[-1][1],end)
        
        return res

