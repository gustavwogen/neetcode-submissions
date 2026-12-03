class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        cur_max = 1
        cur_min = 1
        for num in nums:
            candidates = (num, num * cur_max, num * cur_min)
            cur_min = min(candidates)
            cur_max = max(candidates)
            res = max(res, cur_max)

        return res
            