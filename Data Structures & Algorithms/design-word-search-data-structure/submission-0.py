class WordDictionary:
    def __init__(self):
        self.trie = {}

    def addWord(self, word: str) -> None:
        cur = self.trie
        for c in word:
            if c not in cur:
                cur[c] = {}
            cur = cur[c]
        cur[True] = None

    def search(self, word: str) -> bool:
        def dfs(idx, level):
            print(f"{level = }")
            if idx == len(word):
                return True in level
            c = word[idx]
            if c == ".":
                matches = []
                for i in range(26):
                    letter = chr(97 + i)
                    if letter in level:
                        matches.append(dfs(idx + 1, level[letter]))
                return any(matches)
            else:
                if c in level:
                    return dfs(idx + 1, level[c])
                else:
                    return False

        level = self.trie
        return dfs(0, level)
