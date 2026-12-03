class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = [] # store dirnames
        directories = path.split("/")
        for directory in directories:
            if directory == "..":
                if stack:
                    stack.pop()
            elif directory in (".", ""):
                continue
            else:
                stack.append(directory)
        return f"/{'/'.join(stack)}"