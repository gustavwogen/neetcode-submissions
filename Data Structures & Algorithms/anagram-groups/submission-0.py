class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        table = collections.defaultdict(list)
        for word in strs:
            lookup_tbl = [0] * 26
            for letter in word:
                lookup_tbl[ord(letter)-ord("a")] += 1
            tup = tuple(lookup_tbl)
            table[tup].append(word)
        return list(table.values())