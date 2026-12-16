# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        sorted = []
        def infix(r: Optional[TreeNode]):
            if not r:
                return
            infix(r.left)
            sorted.append(r.val)
            infix(r.right)
            return sorted
        infix(root)
        return sorted[k-1]