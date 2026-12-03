class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-stone for stone in stones]
        while len(stones) > 1:
            heapq.heapify(stones)
            x = abs(heapq.heappop(stones))
            y = abs(heapq.heappop(stones))
            if x < y:
                y -= x
                heapq.heappush(stones, -y)
            elif x > y:
                x -= y
                heapq.heappush(stones, -x)

        return 0 if not stones else abs(stones[0])