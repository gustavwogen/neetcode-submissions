class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n - 1 != len(edges):
            return False
            
        graph = defaultdict(list)
        for start, end in edges:
            graph[start].append(end)
            graph[end].append(start)
        
        print(graph)
        seen = set()
        def dfs(node):
            if node in seen:
                return
            seen.add(node)
            for neighbor in graph[node]:
                dfs(neighbor)

        dfs(0)
        print(seen)
        return len(seen) == n