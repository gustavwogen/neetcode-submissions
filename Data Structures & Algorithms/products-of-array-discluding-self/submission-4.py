class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]
        for i in range(1, len(nums)):
            res.append(res[i-1] * nums[i-1])

        mul = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= mul
            mul *= nums[i]


        return res