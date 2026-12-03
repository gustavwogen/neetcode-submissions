class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        permutations = []

        def helper(cur, seen):
            # print(f"{seen = }")
            # print(f"{cur = }")
            # print()
            if len(cur) == len(nums):
                permutations.append(cur.copy())
                return
            for i in range(len(nums)):
                if not nums[i] in seen:
                    seen.add(nums[i])
                    helper(cur + [nums[i]], seen)
                    seen.remove(nums[i])

        helper([], set())
        return permutations