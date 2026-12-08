class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()

        def dfs(row, col, visited):
            if (row, col) in visited:
                return

            stack = [(row, col)]
            visited.add((row, col))

            while stack:
                r, c = stack.pop()

                for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
                    nr, nc = r + dr, c + dc

                    if (
                        0 <= nr < m and 0 <= nc < n
                        and (nr, nc) not in visited
                        and heights[nr][nc] >= heights[r][c]
                    ):
                        visited.add((nr, nc))
                        stack.append((nr, nc))

        for r in range(m):
            dfs(r, 0, pacific)
            dfs(r, n-1, atlantic)

        for c in range(n):
            dfs(0, c, pacific)
            dfs(m-1, c, atlantic)

        return [list(cell) for cell in pacific & atlantic]