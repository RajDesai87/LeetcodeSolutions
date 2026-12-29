class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        visited = set()
        graph = {}
        for edge in edges:
            graph.setdefault(edge[0], []).append(edge[1])
            graph.setdefault(edge[1], []).append(edge[0])

        def dfs(node):
            if node in visited:
                return False
            visited.add(node)
            if node == destination:
                return True
            for neighbor in graph.get(node, []):
                if dfs(neighbor):
                    return True
            return False

        return dfs(source)