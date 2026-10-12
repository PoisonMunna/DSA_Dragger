# 230. Kth Smallest Element in a BST

# Time Complexity: O(log n), Space Complexity: O(h) where h is height of tree
# The optimal approach is Inorder Traversal (DFS)

class Solution:
    def kthSmallest(self, root, k):
        stack = [] 
        curr = root

        while curr or stack:

            # first check left smaller one
            while curr:
                stack.append(curr)
                curr = curr.left

            curr = stack.pop()
            k -= 1

            if k == 0:
                return curr.val

            # then check right ones
            curr = curr.right


# The core concept is to perform an inorder traversal of a Binary Search Tree, visiting nodes in the order left → root → right. Since inorder traversal of a BST produces values in ascending order, the (k)-th visited node is the (k)-th smallest element. We can use a counter to track visited nodes and return the value when the counter reaches (k)