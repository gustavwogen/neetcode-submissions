class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        def dfs(graph, visited, node):
            if node in visited:
                return
            visited.add(node)
            for neighbor in graph[node]:
                dfs(graph, visited, neighbor)
        
        num_components = 0
        graph = {i: set() for i in range(n)}
        seen = set()
        for start, finish in edges:
            graph[start].add(finish)
            graph[finish].add(start)
        
        for i in range(n):
            if i not in seen:
                dfs(graph, seen, i)
                num_components += 1
        
        
        return num_components