# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self,root:TreeNode,subRoot:TreeNode) -> bool:
        if root is None and subRoot is None: return True
        if root is None or subRoot is None: return False

        return self.isSameTree(root.left,subRoot.left) and self.isSameTree(root.right,subRoot.right) and (root.val == subRoot.val)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None or subRoot is None: return root == subRoot
        queue = deque()
        queue.append(root)
        while queue:
            length = len(queue)
            for i in range(length):
                temp = queue.popleft()
                if temp.val == subRoot.val and self.isSameTree(temp,subRoot):
                    return True
                if temp.left:
                    queue.append(temp.left)
                if temp.right:
                    queue.append(temp.right)

        return False
