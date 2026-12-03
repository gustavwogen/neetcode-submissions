class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        table = defaultdict(int)
        longest = 0
        for n in nums:
            if not table[n]:
                table[n] = table[n-1] + 1 + table[n+1]
                table[n + table[n+1]] = table[n]
                table[n - table[n-1]] = table[n]
                longest = max(longest, table[n])
        return longest