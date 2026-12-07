class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
        visited = set()

        def dfs(grid, row, col, visited):
            if not (0 <= row < len(grid))  or not (0 <= col < len(grid[0])):
                return False
            if grid[row][col] == "0":
                return False
            if (row, col) in visited:
                return False
            
            visited.add((row, col))

            neighbors = [ (row, col + 1), (row, col - 1), (row - 1, col), (row + 1, col) ]
            for (nr, nc) in neighbors:
                dfs(grid, nr, nc, visited)
            
            return True 
        
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if dfs(grid, row, col, visited):
                    islands += 1

        return islands