class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {
            "(": ")",
            "[": "]",
            "{": "}"
        }
        stack = []

        for b in s:
            if b in mapping:
                stack.append(b)
            else:
                if not stack:
                    return False
                top = stack.pop()
                if b != mapping[top]:
                    return False
                    
        return True if not stack else False
