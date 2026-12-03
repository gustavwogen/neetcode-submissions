class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        subsets = []
        nums.sort()
        
        def get_subset(cur_subset, index):
            subsets.append(cur_subset.copy())
            
            for i in range(index, len(nums)):
                if i > index and nums[i] == nums[i-1]:
                    continue
                cur_subset.append(nums[i])
                get_subset(cur_subset, i+1)
                cur_subset.pop()
                
        get_subset([], 0)
        
        return subsets