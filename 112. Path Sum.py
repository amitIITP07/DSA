class Solution:
    def hasPathSum(self, root, targetSum):

        if not root:
            return False

        # Leaf node check
        if not root.left and not root.right:
            return targetSum == root.val

        # Remaining sum
        remaining = targetSum - root.val

        return (
            self.hasPathSum(root.left, remaining) or
            self.hasPathSum(root.right, remaining)
        )
