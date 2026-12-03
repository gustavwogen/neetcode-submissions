class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combinations = set()
        
        def dfs(cur, cur_num):
            # print(f"{cur = }")
            if cur_num < 0:
                return
            if cur_num == 0:
                cur_tup = tuple(sorted(cur.copy()))
                combinations.add(cur_tup)
                return
            for n in nums:
                cur.append(n)
                dfs(cur, cur_num-n)
                cur.pop()

        dfs([], target)
        return [list(comb) for comb in combinations]