class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = []
        for i in range(numCourses):
            adj.append([])

        for a,b in prerequisites:
            adj[a].append(b)

        def dfs(curr,adj,done_nodes,curr_path):
            curr_path.add(curr)

            for neighbor in adj[curr]:
                if neighbor in done_nodes:
                    continue
                if neighbor in curr_path:
                    return False
                if not dfs(neighbor,adj,done_nodes,curr_path):
                    return False
                
            done_nodes.append(curr)
            curr_path.remove(curr)
            return True

        done_nodes=[]
        for i in range(numCourses):
            if i not in done_nodes:
                if not dfs(i,adj,done_nodes,set()):
                    return []
        return done_nodes
        


