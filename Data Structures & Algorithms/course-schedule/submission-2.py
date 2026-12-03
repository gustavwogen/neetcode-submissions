class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for i in range(numCourses)]
        for a, b in prerequisites:
            graph[b].append(a)
        # print(graph)

        def dfs(node, seen):
            # print("node:", node)
            # print("seen:", seen)
            # print()
            if not graph[node]:
                return True

            for neighbor in graph[node]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    res = dfs(neighbor, seen)
                    seen.remove(neighbor)
                else:
                    return False
            return res

        for course in range(numCourses):
            seen = set()
            seen.add(course)
            res = dfs(course, seen)
            if not res:
                return False
        return True