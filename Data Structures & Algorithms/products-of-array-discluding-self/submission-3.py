class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        left_to_right = []
        right_to_left = []

        mul = 1
        for i in range(len(nums)):
            left_to_right.append(mul)
            mul *= nums[i]
        
        mul = 1
        for i in range(len(nums)-1, -1, -1):
            right_to_left.append(mul)
            mul *= nums[i]
        
        right_to_left.reverse()

        res = []
        for i in range(len(nums)):
            res.append(left_to_right[i] * right_to_left[i])

        return res