# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        res = []
        def infix(r: Optional[TreeNode])->List[int]:
            if not r:
                return 
            infix(r.left)
            res.append(r.val)
            infix(r.right)
            return res
        ordered = infix(root)
        for i in range(1,len(ordered)):
            if ordered[i] <= ordered[i-1]:
                return False
        return True
