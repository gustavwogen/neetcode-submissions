class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        freq = [[] for _ in range(len(nums))]
        for n in nums:
            counter[n] = 1 + counter.get(n, 0)
        for key in counter.keys():
            freq[counter[key]-1].append(key)
        

        res = []
        for i in range(len(freq)-1, -1, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
        return res