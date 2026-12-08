class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[0])
        print(intervals)
        prevs, preve = intervals[0]
        count = 0

        for i in range(1, len(intervals)):
            # [1,2] [1,4] [2,4]
            if intervals[i][0] < preve:
                count += 1
                preve = min(preve, intervals[i][1])
            else:
                prevs, preve = intervals[i]

        return count