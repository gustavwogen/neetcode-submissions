class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = [[0 for _ in range(len(text2) + 1)] for _ in range(len(text1)+1)]
        
        for r, char1 in enumerate(text1, start=1):
            for c, char2 in enumerate(text2, start=1):
                if char1 == char2:
                    dp[r][c] = dp[r-1][c-1] + 1
                else:
                    dp[r][c] = max(dp[r-1][c], dp[r][c-1])
        
        return dp[-1][-1]