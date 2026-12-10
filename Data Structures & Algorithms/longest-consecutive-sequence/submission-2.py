class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        table = defaultdict(int)
        res = 0

        for i, num in enumerate(nums):
            if not table[num]:
                table[num] = table[num-1] + table[num+1] + 1
                table[num - table[num-1]] = table[num]
                table[num + table[num+1]] = table[num]
                
                res = max(res, table[num])
        
        return res
