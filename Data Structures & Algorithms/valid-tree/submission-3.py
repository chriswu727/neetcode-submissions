class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        visiting = set()
        def dfs(node, parent):
            if node in visiting:
                return False
            visiting.add(node)
            for n in graph[node]:
                if n == parent:
                    continue
                if not dfs(n, node):
                    return False
            return True
        return dfs(0, -1) and len(visiting) == n