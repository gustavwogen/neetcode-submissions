class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        table = defaultdict(list)
        for s in strs:
            sorted_s = "".join(sorted(s))
            table[sorted_s].append(s)
        return table.values()