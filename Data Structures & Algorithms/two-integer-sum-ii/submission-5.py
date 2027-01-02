class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        hs = {}
        for i, n in enumerate(numbers):
            temp = target - n
            if temp in hs:
                return [hs[temp] + 1, i + 1]
            hs[n] = i
        return []
