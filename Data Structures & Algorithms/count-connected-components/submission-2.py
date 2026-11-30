class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # Turn edges into adjaceny graph
        # Tranverse graph dfs style then increment count

        visited = set()
        adj = {}

        for i in range(n):
            adj[i] = []
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        def dfs(i):
            if i in visited:
                return False
            visited.add(i)
            for neighbour in adj[i]:
                dfs(neighbour)
            return True

        count = 0
        for i in range(n):
            if dfs(i):
                count += 1
        
        return count

        
        