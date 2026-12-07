# 96 – Unique Binary Search Trees

# Optimal Approach: Dynamic Programming (Catalan Number)
# Complexity: Time: O(N^2), Space: O(N)

class Solution(object):
    def numTrees(self, n):

        # Initialize DP array
        dp = [0] * (n + 1)

        # Base case
        dp[0] = 1

        # Traverse number of nodes
        for nodes in range(1, n + 1):

            # Try every node as root
            for root in range(1, nodes + 1):

                # Calculate left and right subtree sizes
                left = root - 1
                right = nodes - root

                # Combine subtree possibilities
                dp[nodes] += dp[left] * dp[right]

        return dp[n]


# Recurrence Relation:
# dp[n] = sum(dp[root-1] * dp[n-root])
# Each node can become the root.
# Total BSTs = Left Subtrees * Right Subtrees.

# Base Case:
# dp[0] = 1

# Core Concept: The core concept is to use Dynamic Programming based on the Catalan Number pattern to count structurally unique Binary Search Trees. Every node can become the root of a BST. When a node is selected as the root, smaller values form the left subtree and larger values form the right subtree. The number of combinations is calculated by multiplying the possible left and right subtree arrangements. Finally, return dp[n].