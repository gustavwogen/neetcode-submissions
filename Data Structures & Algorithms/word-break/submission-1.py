class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        if not s:
            return True
        dp = [False] * (len(s) + 1)
        dp[0] = True
        right = 1
        while right <= len(s):
            for word in wordDict:
                left = right - len(word)
                if s[left:right] == word and dp[left]:
                    dp[right] = True
            right += 1
        return dp[-1]