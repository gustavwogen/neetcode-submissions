class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        table = {}
        left = 0
        right = 0
        longest = 0
        for i, char in enumerate(s):
            if char not in table:
                table[char] = i
            elif table[char] >= left:
                left = table[char] + 1
            table[char] = i
            right += 1
            longest = max(longest, right - left)
        
        return longest