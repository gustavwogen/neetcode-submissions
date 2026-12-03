class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = set()
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                left = j + 1
                right = len(nums) - 1

                two_sum_target = target - nums[i] - nums[j]
                while left < right:
                    if nums[left] + nums[right] == two_sum_target:
                        res.add((nums[i], nums[j], nums[left], nums[right]))
                        left += 1
                        right -= 1
                    elif nums[left] + nums[right] > two_sum_target:
                        right -= 1
                    else:
                        left += 1
        return [list(nums) for nums in res]