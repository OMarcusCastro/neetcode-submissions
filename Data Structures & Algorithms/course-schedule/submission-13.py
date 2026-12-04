class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = []
        for i in range(numCourses):
            adj.append([])
        
        for a,b in prerequisites:
            adj[a].append(b)

        def dfs(curr,adj,curr_path,total_visit):
            if curr in curr_path:
                return False
            if curr in total_visit:
                return True
            curr_path.add(curr)

            for neighbor in adj[curr]:
                if dfs(neighbor,adj,curr_path,total_visit) is False:
                    return False
            curr_path.remove(curr)
            total_visit.add(curr)
            return True
        total_visit = set()
        for i in range(numCourses):
            if i not in total_visit:
                if dfs(i,adj,set(),total_visit) is False:
                    return False
        return True
        
        
