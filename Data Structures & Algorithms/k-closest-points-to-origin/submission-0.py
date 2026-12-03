class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        for point in points:
            distances.append([self.distance(point, (0, 0)), point])
            
        distances.sort()
        
        return [point for _, point in distances[:k]]

    def distance(self, point1, point2):
        x1, y1 = point1
        x2, y2 = point2
        
        return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)