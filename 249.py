# 78 – Subsets

# Optimal Approach: Backtracking (Depth First Search – DFS)
# Complexity: Time: O(N × 2^N), Space: O(N × 2^N)

class Solution(object):
    def subsets(self, nums):

        # Store all possible subsets
        result = []

        # Store the current subset
        path = []

        # DFS function to generate all subsets
        def dfs(index):

            # Add the current subset to the result
            result.append(path[:])

            # Traverse all remaining elements
            for i in range(index, len(nums)):

                # Include the current element in the subset
                path.append(nums[i])

                # Recursively generate subsets using the next index
                dfs(i + 1)

                # Remove the last element to explore other possibilities
                path.pop()

        # Start DFS from index zero
        dfs(0)

        # Return all possible subsets
        return result

# The core concept is to generate all possible subsets using backtracking. First, initialize an empty path to store the current subset and a result list to store all subsets. Then use DFS to explore each element. Include the current element in the subset and recursively move to the next index. After recursion, remove the last element using backtracking to explore other possibilities. Add a copy of the current subset to the result at every recursive call. Finally, return all possible subsets, including the empty subset.