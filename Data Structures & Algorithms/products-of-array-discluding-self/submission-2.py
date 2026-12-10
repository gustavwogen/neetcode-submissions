class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        left_to_right = []
        right_to_left = []

        mul = 1
        for i in range(len(nums)):
            left_to_right.append(mul * nums[i])
            mul *= nums[i]
        
        mul = 1
        for i in range(len(nums)-1, -1, -1):
            right_to_left.append(mul * nums[i])
            mul *= nums[i]
        
        right_to_left.reverse()

        # print(left_to_right)
        # print(right_to_left)

        res = [None] * len(nums)
        res[0] = right_to_left[1]
        res[-1] = left_to_right[-2]
        for i in range(1, len(nums)-1):
            res[i] = left_to_right[i-1] * right_to_left[i+1]

        return res