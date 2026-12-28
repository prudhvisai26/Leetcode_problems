# 1. Core intuition
# Treat every pixel in the matrix as a graph node. Starting from the given position, explore all four directions and change only the connected pixels that match the original color.

# You don't need a separate visited set because changing a pixel's color marks it as visited.
# 2. Step-by-step implementation approach
# Outside the DFS function:
# 1. Find the number of rows and columns in the image.
# 2. Store the starting pixel's color using the given starting row and column.
# 3. If the original color and the new color are equal, immediately return the image.
# 4. Define a recursive DFS function that receives the current row and column.
# Inside the DFS function:
# 5. Check the base cases. Stop the current recursive call if:
#    - The row is outside the matrix.
#    - The column is outside the matrix.
#    - The current pixel's color is different from the original color.
# 6. If all checks pass, change the current pixel to the new color.
# 7. Recursively explore all four neighboring cells: up, down, left, and right.
# Back inside the main function:
# 8. Start DFS using the original starting coordinates.
# 9. Return the modified image after DFS finishes.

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