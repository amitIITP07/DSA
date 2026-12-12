import heapq

class Solution:
    def findCheapestPrice(self, n, flights, src, dst, k):

        adj = [[] for _ in range(n)]

        for u, v, price in flights:
            adj[u].append((v, price))

        pq = [(0, src, 0)]

        min_cost = [[float('inf')] * (k + 2) for _ in range(n)]

        min_cost[src][0] = 0

        while pq:

            cost, node, steps = heapq.heappop(pq)

            if node == dst:
                return cost

            if steps == k + 1:
                continue

            for adjNode, price in adj[node]:

                new_cost = cost + price
                new_steps = steps + 1

                if new_cost < min_cost[adjNode][new_steps]:

                    min_cost[adjNode][new_steps] = new_cost

                    heapq.heappush(
                        pq,
                        (new_cost, adjNode, new_steps)
                    )

        return -1
