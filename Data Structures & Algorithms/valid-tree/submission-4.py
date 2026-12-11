class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = {}
        for a,b in edges:
            adj[a]=adj.get(a,[])+[b]
            adj[b]=adj.get(b,[])+[a]
        path=[]
        def dfs(curr,parent):
            path.append(curr)
            for neighbor in adj.get(curr,[]):
                if neighbor==parent:
                    continue
                if neighbor in path:
                    return False
                if not dfs(neighbor,curr):
                    return False
            return True

        return dfs(0, -1) and len(path) == n
                

