class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        stack=[]
        V=numCourses
        adj=defaultdict(list)
        vis=[0]*V
        for u,v in prerequisites:
            adj[v].append(u)
        def dfs(node):
            vis[node]=1
            for neighbour in adj[node]:
                if not vis[neighbour]:
                    if not dfs(neighbour):
                        return False
                elif vis[neighbour]==1:
                    return False
            vis[node]=2
            stack.append(node)
            return True
            
        
        for i in range(V):
            if not vis[i]:
                if not dfs(i):
                    return []
        return stack[::-1]