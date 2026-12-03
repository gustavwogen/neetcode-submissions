class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        dp = [0] * (len(nums) + 1)
        dp[0] = float("-inf")
        max_sum = float("-inf")
        for i, n in enumerate(nums, start=1):
            dp[i] = max(dp[i-1] + n, n)
            max_sum = max(max_sum, dp[i])
        return max_sum