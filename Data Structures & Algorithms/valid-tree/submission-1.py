class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = [[] for i in range(n)]
        for src, dst in edges:
            graph[src].append(dst)            
            graph[dst].append(src)

        visited = set()

        def dfs(node, parent):
            if node in visited:
                return False
            visited.add(node)
            for neigh in graph[node]:
                if neigh == parent:
                    continue
                if not dfs(neigh, node):
                    return False
            return True
        
        return dfs(0, -1) and len(visited) == n
