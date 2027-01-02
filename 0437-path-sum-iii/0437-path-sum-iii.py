# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import defaultdict
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        count,prefix=0,0
        d=defaultdict(int)
        d[0]=1
        
        def dfs(node):
            nonlocal prefix,count

            if not node:
                return
            
            prefix+=node.val
            count+=d[prefix-targetSum]

            d[prefix]+=1

            dfs(node.left)
            dfs(node.right)

            d[prefix]-=1
            prefix-=node.val
        
        dfs(root)
        return count


    