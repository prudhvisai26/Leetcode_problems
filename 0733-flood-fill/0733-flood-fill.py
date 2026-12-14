class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        r,c=len(image),len(image[0])
        original_color=image[sr][sc]
        if original_color==color:
            return image
        def dfs(i,j):
            if i<0 or i>=r:
                return 
            if j<0 or j>=c:
                return
            if image[i][j]!=original_color:
                return
            
            image[i][j]=color
            dfs(i-1,j)
            dfs(i,j-1)
            dfs(i,j+1)
            dfs(i+1,j)
        
        dfs(sr,sc)
        return image