# LeetCode "maximum depth of binary tree", written as a method to paste in the Solution class
# Does not parse as a file, the note at the end of the last line is missing its #
'''Given binary tree [3,9,20,null,null,15,7],
    3
   / \
  9  20
    /  \
   15   7
return its depth = 3.
Method - traverse the tree and at each stage increment the depth variable '''

# Return the number of levels under root, 0 when root is empty
def maxDepth(self, root):
        """
        :type root: TreeNode
        :rtype: int
        """
        if root == None:
            return 0
        
        # Depth of each side
        leftDepth = self.maxDepth(root.left)
        rightDepth = self.maxDepth(root.right)
        # The deepest side plus the current node
        return (max(leftDepth, rightDepth) + 1) start at -1 since i will return the depth when i am after the leaf when it null
