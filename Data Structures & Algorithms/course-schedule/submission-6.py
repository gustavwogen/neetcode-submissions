class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for i in range(numCourses)]
        for a, b in prerequisites:
            graph[b].append(a)

        seen = set()

        def hasCycle(node):
            if not graph[node]:
                return False
            if node in seen:
                return True

            seen.add(node)
            for neighbor in graph[node]:
                if hasCycle(neighbor):
                    return True
            seen.remove(node)
            return False

        for course in range(numCourses):
            if hasCycle(course):
                return False
        return True