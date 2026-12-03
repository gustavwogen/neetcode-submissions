class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = collections.Counter(nums)
        counter = [(-val, key) for key, val in counter.items()]
        heapq.heapify(counter)
        ans = []
        while k:
            ans.append(heapq.heappop(counter)[1])
            k -= 1
        return ans