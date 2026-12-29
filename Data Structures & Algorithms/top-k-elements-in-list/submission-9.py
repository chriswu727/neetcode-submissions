class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = [[] for i in range(len(nums) + 1)]
        cnt = {}
        for c in nums:
            cnt[c] = cnt.get(c, 0) + 1
        for i, n in cnt.items():
            freq[n].append(i)
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res