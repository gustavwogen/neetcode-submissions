class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        permutations = []

        def helper(lst, cur):
            if len(cur) == len(nums):
                permutations.append(cur.copy())
                return
            for i in range(len(lst)):
                next_lst = lst[:i] + lst[i + 1 :]
                helper(next_lst, cur + [lst[i]])

        helper(nums, [])
        return permutations