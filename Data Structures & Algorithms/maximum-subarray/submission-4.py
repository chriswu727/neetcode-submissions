class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        sub = nums[0]
        cur = 0
        for n in nums:
            cur = max(n, cur+n)
            sub = max(sub,cur)
        return sub