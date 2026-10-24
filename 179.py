# 437. Path Sum III

# The optimal approach is DFS + Prefix Sum + Hash Map
# Complexity: Time: O(N), space: O(H) where H is recursion and prefix sum map.

class Solution:
    def pathSum(self, root, targetSum):
        # prefix_sum: frequency of each prefix sum on the current path.
        prefix_sum = {0: 1}

        def dfs(node, current_sum):
            if node is None:
                return 0

            # Update the running sum from the root to this node.
            current_sum += node.val

            # A previous prefix must equal current_sum - targetSum.
            count = prefix_sum.get(current_sum - targetSum, 0)

            # Record the current prefix before visiting descendants.
            prefix_sum[current_sum] = (
                prefix_sum.get(current_sum, 0) + 1
            )

            # Count valid paths in both subtrees.
            count += dfs(node.left, current_sum)
            count += dfs(node.right, current_sum)

            # Backtrack: remove this node's prefix before returning.
            prefix_sum[current_sum] -= 1

            if prefix_sum[current_sum] == 0:
                del prefix_sum[current_sum]

            return count

        return dfs(root, 0)

# The core concept is DFS and Prefix Sum. Count downward paths whose node values add up to the target sum. A prefix-sum hashmap helps find valid paths efficiently without repeatedly traversing every possible path.