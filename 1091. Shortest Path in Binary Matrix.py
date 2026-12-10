from collections import deque
import sys

class Solution:
    def shortestPathBinaryMatrix(self, grid):
        if grid[0][0] == 1:
            return -1

        rows = len(grid)
        cols = len(grid[0])

        distance = [
            [sys.maxsize for _ in range(cols)]
            for _ in range(rows)
        ]

        distance[0][0] = 1
        queue = deque()
        queue.append((1, 0, 0))

        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

        while queue:
            dist, i, j = queue.popleft()

            if i == rows - 1 and j == cols - 1:
                return dist

            for di, dj in directions:
                new_i = i + di
                new_j = j + dj

                if (new_i < 0 or new_i >= rows or
                    new_j < 0 or new_j >= cols):
                    continue

                if grid[new_i][new_j] == 1:
                    continue

                dist_new = dist + 1

                if dist_new < distance[new_i][new_j]:
                    distance[new_i][new_j] = dist_new
                    queue.append((dist_new, new_i, new_j))

        return -1
