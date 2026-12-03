class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        def rob_helper(nums):
            print(nums)
            if not nums:
                return 0
            if len(nums) == 1:
                return nums[0]
            for i in range(2, len(nums)):
                nums[i] += nums[i-2]
                nums[i-1] = max(nums[i-1], nums[i-2])
            return max(nums[-1], nums[-2])
        
        return max(rob_helper(nums[:-1]), rob_helper(nums[1:]))