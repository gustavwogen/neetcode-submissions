"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        if not node:
            return None

        visited = set()
        node_map = {}

        def dfs(graph_node):
            if graph_node in node_map:
                return node_map[graph_node]

            cloned_node = Node(graph_node.val)
            node_map[graph_node] = cloned_node
            for neighbor in graph_node.neighbors:
                cloned_neighbor = dfs(neighbor)
                cloned_node.neighbors.append(cloned_neighbor)

            return cloned_node

        dfs(node)
        return node_map[node]