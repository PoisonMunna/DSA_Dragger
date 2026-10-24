# 508. Most Frequent Subtree Sum

# The optimal approach is DFS + Frequency Map
# Complexity: Time: O(N), space: O(N) for the frequency map and O(H) for recursion.

from collections import Counter

class Solution:
    def findFrequentTreeSum(self, root):
        if root is None:
            return []

        # Stores how often each subtree sum occurs.
        frequency = Counter()

        def dfs(node):
            if node is None:
                return 0

            # Calculate the sum of the left subtree.
            left_sum = dfs(node.left)

            # Calculate the sum of the right subtree.
            right_sum = dfs(node.right)

            # Current subtree sum = node + left + right.
            subtree_sum = node.val + left_sum + right_sum

            # Record the frequency of this subtree sum.
            frequency[subtree_sum] += 1

            # Return the sum to the parent.
            return subtree_sum

        dfs(root)

        # Find the highest frequency.
        maximum_frequency = max(frequency.values())

        # Return every subtree sum tied for highest frequency.
        return [
            total
            for total, count in frequency.items()
            if count == maximum_frequency
        ]

# The core concept is Postorder DFS and HashMap frequency counting. Calculate each subtree's sum from its root and children, count how often each sum occurs, and return the sum or sums with the highest frequency.