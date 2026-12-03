class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[-1]
        for i in range(2, len(nums)):
            nums[i] += nums[i-2]
            nums[i-1] = max(nums[i-1], nums[i-2])
        
        # print(nums)
        return max(nums[-1], nums[-2])