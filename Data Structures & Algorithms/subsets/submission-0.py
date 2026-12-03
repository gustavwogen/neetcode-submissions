class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subsets = set()
        nums.sort()
        
        def get_subset(cur_subset, index):
            if tuple(cur_subset) not in subsets:
                subsets.add(tuple(cur_subset))
            for i in range(index, len(nums)):
                cur_subset.append(nums[i])
                get_subset(cur_subset, i+1)
                cur_subset.pop()
        
        get_subset([], 0)
        return [list(sub) for sub in subsets]