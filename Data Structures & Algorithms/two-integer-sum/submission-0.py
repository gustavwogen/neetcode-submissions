class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        table = {}

        for i, n in enumerate(nums):
            lookup = target - n
            if lookup in table:
                return [table[lookup], i]
            table[n] = i
        