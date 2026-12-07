class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not edges:
            return n

        graph = defaultdict(list)
        for src, dst, in edges:
            graph[src].append(dst)
            graph[dst].append(src)

        
        def traverse(graph, node, visited):
            if node in visited:
                return False
            
            visited.add(node)
            for neigh in graph[node]:
                traverse(graph, neigh, visited)
            
            return True
        
        visited = set()
        count = 0
        for node in range(n):
            if traverse(graph, node, visited):
                count += 1
        
        return count