class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_to_right = [nums[0]] * len(nums)
        right_to_left = [nums[-1]] * len(nums)
        for i in range(1, len(nums)):
            left_to_right[i] = nums[i] * left_to_right[i - 1]

        for i in range(len(nums) - 2, -1, -1):
            right_to_left[i] = nums[i] * right_to_left[i + 1]

        res = [0] * len(nums)
        res[0] = right_to_left[1]
        res[-1] = left_to_right[-2]
        for i in range(1, len(nums) - 1):
            res[i] = left_to_right[i - 1] * right_to_left[i + 1]    
        return res