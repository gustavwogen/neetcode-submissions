class WordDictionary:
    def __init__(self):
        self.trie = {}

    def addWord(self, word: str) -> None:
        cur = self.trie
        for c in word:
            if c not in cur:
                cur[c] = {}
            cur = cur[c]
        cur["$"] = True

    def search(self, word: str) -> bool:
        def dfs(idx, node):
            if idx == len(word):
                return "$" in node
            c = word[idx]
            if c == ".":
                for letter in node.keys():
                    if letter != "$" and dfs(idx + 1, node[letter]):
                        return True
                return False
            else:
                if c in node:
                    return dfs(idx + 1, node[c])
                else:
                    return False

        node = self.trie
        return dfs(0, node)