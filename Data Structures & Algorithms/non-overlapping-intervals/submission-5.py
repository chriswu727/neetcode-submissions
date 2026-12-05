class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        res = 0
        intervals.sort(key = lambda i: i[0])
        prev = intervals[0][1]
        for i in range(1, len(intervals)):
            if prev > intervals[i][0]:
                res += 1
                prev = min(intervals[i][1], prev)
            else:
                prev = intervals[i][1]
        return res