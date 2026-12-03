class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for bracket in s:
            if bracket in ["(", "[", "{"]:
                stack.append(bracket)
            else:
                if not stack:
                    return False
                top_bracket = stack.pop()
                if top_bracket == "(" and bracket != ")":
                    return False
                elif top_bracket == "[" and bracket != "]":
                    return False
                elif top_bracket == "{" and bracket != "}":
                    return False

        return True if not stack else False