class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # course schedule, go through every courses and see
        # if we have a loop

        visiting, visited = set(), set()

        out = []

        adj = collections.defaultdict(list)

        for u,v in prerequisites:
            adj[u].append(v)
        
        def dfs(crs):
            if crs in visited:
                return True
            
            if crs in visiting:
                return False
            
            visiting.add(crs)
            
            for dep in adj[crs]:
                if not dfs(dep): return False
            
            visited.add(crs)
            visiting.remove(crs)

            out.append(crs)
            return True
        

        for i in range(numCourses):
            if i not in visited:
                if not dfs(i): return []
        
        if len(visited) == numCourses:
            return out
        

        return []


        