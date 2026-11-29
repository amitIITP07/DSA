from collections import deque

class Solution:
    def findOrder(self, numCourses, prerequisites):

        # Step 1: Create adjacency list
        adj_list = [[] for _ in range(numCourses)]

        # Step 2: Create indegrees array
        indegrees = [0 for _ in range(numCourses)]

        # Step 3: Build graph
        for u, v in prerequisites:
            adj_list[v].append(u)
            indegrees[u] += 1

        # Step 4: Create queue
        queue = deque()

        # Step 5: Add nodes with indegree 0
        for i in range(numCourses):
            if indegrees[i] == 0:
                queue.append(i)

        # Step 6: Create result list
        result = []

        # Step 7: BFS
        while len(queue) != 0:

            current_node = queue.popleft()

            result.append(current_node)

            for adjNode in adj_list[current_node]:

                indegrees[adjNode] -= 1

                if indegrees[adjNode] == 0:
                    queue.append(adjNode)

        # Step 8: Check all courses completed
        if len(result) == numCourses:
            return result

        return []
