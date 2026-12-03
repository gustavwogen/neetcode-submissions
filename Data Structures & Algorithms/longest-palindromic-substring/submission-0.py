class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        def expand(left, right):
            while 0 <= left and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            
            length = right - left + 1
            return length, left+1, right-1
        
        longest = 0
        palindrome = None
        for i in range(len(s)):
            palindrome_len, left, right = expand(i, i)
            if palindrome_len > longest:
                longest = palindrome_len
                palindrome = s[left:right+1]
            palindrome_len, left, right = expand(i, i+1)
            if palindrome_len > longest:
                longest = palindrome_len
                palindrome = s[left:right+1]
                
        return palindrome 