class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = collections.Counter(nums)
        sorted_nums = sorted(c.items(), key=lambda x: x[1], reverse=True)
        return [sorted_nums[i][0] for i in range(k)]