class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        import heapq

        m, n = len(heightMap), len(heightMap[0])
        visited = [[False] * n for _ in range(m)]
        heap = []

        for i in range(m):
            for j in range(n):
                if i == 0 or j == 0 or i == m - 1 or j == n - 1:
                    heapq.heappush(heap, (heightMap[i][j], i, j))
                    visited[i][j] = True

        water = 0
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while heap:
            h, r, c = heapq.heappop(heap)

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True

                    if heightMap[nr][nc] < h:
                        water += h - heightMap[nr][nc]

                    heapq.heappush(heap, (max(h, heightMap[nr][nc]), nr, nc))

        return water