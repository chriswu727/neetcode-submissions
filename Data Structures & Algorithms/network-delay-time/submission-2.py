class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, w in times:
            graph[u].append((v, w))
        minHeap = [(0, k)]
        visited = set()
        t = 0
        while minHeap:
            w1, node = heapq.heappop(minHeap)
            if node in visited:
                continue
            visited.add(node)
            t = max(t, w1)
            for nei, w2 in graph[node]:
                if nei not in visited:
                    heapq.heappush(minHeap, (w1 + w2, nei))
        return t if len(visited) == n else -1

