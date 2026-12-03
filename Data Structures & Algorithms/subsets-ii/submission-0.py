class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        subsets = set()
        nums.sort()
        
        def get_subset(cur_subset, index):
            subsets.add(tuple(cur_subset))
            
            for i in range(index, len(nums)):
                cur_subset.append(nums[i])
                get_subset(cur_subset, i+1)
                cur_subset.pop()
                
        get_subset([], 0)
        
        return [list(subset) for subset in subsets]