import heapq

class Solution(object):
    def countPaths(self, n, roads):
        MOD = 10**9 + 7

        adj_list = [[] for _ in range(n)]

        for u, v, w in roads:
            adj_list[u].append([v, w])
            adj_list[v].append([u, w])

        distance = [float('inf') for _ in range(n)]
        ways = [0 for _ in range(n)]

        distance[0] = 0
        ways[0] = 1

        priority_queue = [[0, 0]]

        while priority_queue:

            dist, node = heapq.heappop(priority_queue)

            if dist > distance[node]:
                continue

            for adjNode, weight in adj_list[node]:

                new_dist = dist + weight

                if new_dist < distance[adjNode]:

                    distance[adjNode] = new_dist

                    heapq.heappush(
                        priority_queue,
                        [new_dist, adjNode]
                    )

                    ways[adjNode] = ways[node]

                elif new_dist == distance[adjNode]:

                    ways[adjNode] = (
                        ways[adjNode] + ways[node]
                    ) % MOD

        return ways[n-1] % MOD
