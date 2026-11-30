from collections import deque

class Solution:
    def eventualSafeNodes(self, graph):

        V = len(graph)
        adj = [[] for _ in range(V)]

        # Reverse the graph
        for node in range(V):
            for neighbor in graph[node]:
                adj[neighbor].append(node)

        # Calculate indegree
        indegree = [0] * V

        for node in range(V):
            for neighbor in adj[node]:
                indegree[neighbor] += 1

        # Initialize queue
        queue = deque()

        for node in range(V):
            if indegree[node] == 0:
                queue.append(node)

        # BFS traversal
        safe = []

        while queue:
            node = queue.popleft()
            safe.append(node)

            for neighbor in adj[node]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return sorted(safe)
