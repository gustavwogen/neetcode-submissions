class UnionFind:
    def __init__(self, size: int):
        self.parent = list(range(size))
        self.rank = [0] * size
        self.components = size

    def find(self, n: int):
        if self.parent[n] != n:
            self.parent[n] = self.find(self.parent[n])
        return self.parent[n]

    def union(self, a: int, b: int):
        root_a, root_b = self.find(a), self.find(b)

        if root_a == root_b:
            return

        if self.rank[root_a] > self.rank[root_b]:
            self.parent[root_b] = root_a
        elif self.rank[root_b] > self.rank[root_a]:
            self.parent[root_a] = root_b
        else:
            self.parent[root_a] = root_b
            self.rank[root_b] += 1
        
        self.components -= 1


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf = UnionFind(n)

        for start, dest in edges:
            uf.union(start, dest)
            
        return uf.components       


