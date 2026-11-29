from collections import deque
class Solution:
    def canFinish(self, numCourses , prerequisites):

        # Step 1: Create adjacency list
        adj_list = [[] for _ in range(numCourses)]

        # Step 2: Calculate indegrees
        indegrees = [0 for _ in range(numCourses)]

        # Step 3: Build graph
        for u, v in prerequisites:
            adj_list[v].append(u)
            indegrees[u] += 1

        # Step 4: Create queue
        queue = deque()

        # Step 5: Add courses with indegree 0
        for i in range(numCourses):
            if indegrees[i] == 0:
                queue.append(i)

        # Step 6: BFS
        completed = 0

        while queue:
            node = queue.popleft()
            completed += 1

            for neighbor in adj_list[node]:
                indegrees[neighbor] -= 1

                if indegrees[neighbor] == 0:
                    queue.append(neighbor)

        # Step 7: Check if all courses are completed
        return completed == numCourses
