class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combinations = []
        nums.sort()
        
        def dfs(cur_comb, cur_num, cur_idx):
            if cur_num == 0:
                combinations.append(cur_comb.copy())
                return
            for i in range(cur_idx, len(nums)):
                if cur_num - nums[i] < 0:
                    continue
                cur_comb.append(nums[i])
                dfs(cur_comb, cur_num-nums[i], i)
                cur_comb.pop()

        dfs([], target, 0)
        return combinations