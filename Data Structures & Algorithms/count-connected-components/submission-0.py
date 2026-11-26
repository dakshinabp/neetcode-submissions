class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        output = 0
        adj = {}

        for i in range(n):
            adj[i] = []

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visited = set()
        def dfs(node):
            if node in visited:
                return
            
            visited.add(node)
            
            for neighbor in adj[node]:
                dfs(neighbor)

                
        for node in adj:
            if node not in visited:
                dfs(node)
                output += 1
            else:
                continue


        return output 