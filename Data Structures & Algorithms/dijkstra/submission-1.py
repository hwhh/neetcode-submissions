import heapq
from collections import defaultdict


class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        graph = defaultdict(list)

        for u, v, w in edges:
            graph[u].append((v, w))

        queue = [(0, src)]
        shortest = {src: 0}

        while queue:
            dist, u = heapq.heappop(queue)

            if dist > shortest[u]:
                continue

            for v, w in graph[u]:
                com = dist + w

                if com < shortest.get(v, float('inf')):
                    shortest[v] = com
                    heapq.heappush(queue, (com, v))

        for i in range(n):
            if i not in shortest:
                shortest[i] = -1

        return shortest


