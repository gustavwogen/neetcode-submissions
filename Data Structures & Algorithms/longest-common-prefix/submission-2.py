class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = list(strs[0])
        for i in range(1, len(strs)):
            if len(prefix) <= len(strs[i]):
                comp = list(strs[i][: len(prefix)])
            else:
                comp = list(strs[i])
                prefix = prefix[:len(comp)]
            new = []
            for j in range(len(prefix)):
                if prefix[j] == comp[j]:
                    new.append(prefix[j])
                else:
                    break
            if not new:
                return ""
            prefix = new
        return "".join(prefix)