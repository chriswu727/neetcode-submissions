class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        for a, b in prerequisites:
            graph[a].append(b)
        visited = set()
        visiting = set()
        def dfs(node):
            if node in visiting:
                return False
            if node in visited:
                return True
            visiting.add(node)
            for n in graph[node]:
                if not dfs(n):
                    return False
            visiting.remove(node)
            visited.add(node)
            return True
        
        for n in range(numCourses):
            if not dfs(n):
                return False
        return True