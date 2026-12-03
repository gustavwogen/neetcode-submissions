class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []
        nums.sort()
        print(nums)
        for i, n in enumerate(nums):
            if n > 0:
                return triplets
            if i > 0 and nums[i - 1] == nums[i]:
                continue

            left, right = i + 1, len(nums) - 1
            while left < right:
                s = nums[left] + nums[right]
                if n + s == 0:
                    triplets.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
                elif n + s < 0:
                    left += 1
                else:
                    right -= 1

        return triplets