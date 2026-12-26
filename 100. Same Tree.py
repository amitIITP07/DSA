class Solution:
    def isSameTree(self, p, q):

        # Both trees are empty
        if not p and not q:
            return True

        # One tree is empty
        if not p or not q:
            return False

        # Check current node values
        if p.val != q.val:
            return False

        # Check left and right subtrees
        return (self.isSameTree(p.left, q.left) and
                self.isSameTree(p.right, q.right))
