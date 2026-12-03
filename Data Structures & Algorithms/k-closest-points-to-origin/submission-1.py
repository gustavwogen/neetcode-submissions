class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for point in points:
            distance = self.distance(point, (0, 0))
            if len(heap) < k:
                heapq.heappush(heap, (-distance, point))
            else:
                largest = -heap[0][0]
                if distance < largest:
                    heapq.heapreplace(heap, (-distance, point))

        return [point for _, point in heap]

    def distance(self, point1, point2):
        x1, y1 = point1
        x2, y2 = point2

        return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)