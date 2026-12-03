class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_dict = defaultdict(list)
        for s in strs:
            freq_map = [0] * 26
            for char in s:
                freq_map[ord(char) - 97] += 1
            group_dict[tuple(freq_map)].append(s)
        return [group for group in group_dict.values()]