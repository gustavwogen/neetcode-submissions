class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subsets = []
        
        def get_subset(cur_subset, index):
            subsets.append(cur_subset.copy())
            
            for i in range(index, len(nums)):
                cur_subset.append(nums[i])
                get_subset(cur_subset, i+1)
                cur_subset.pop()
        
        get_subset([], 0)
        return subsets