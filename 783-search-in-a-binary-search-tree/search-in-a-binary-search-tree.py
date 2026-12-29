# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        def search(root):
            if root==None:
                return 

            if root.val==val:
                return root
            elif root.val<val:
                return search(root.right)
            elif root.val>val:
                return search(root.left)
        return search(root)       
        