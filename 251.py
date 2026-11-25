# 46 – Permutations

# Optimal Approach: Backtracking (Depth First Search – DFS) + Visited Array
# Complexity: Time: O(N × N!), Space: O(N × N!)

class Solution(object):
    def permute(self, nums):

        # Store all possible permutations
        result = []

        # Store the current permutation
        path = []

        # Track which elements are already used
        visited = [False] * len(nums)

        # DFS function to generate all permutations
        def dfs():

            # Check whether the current permutation contains all elements
            if len(path) == len(nums):

                # Add a copy of the current permutation to the result
                result.append(path[:])

                # Stop further recursion
                return

            # Traverse all elements in the array
            for i in range(len(nums)):

                # Skip the element if it is already used
                if visited[i]:
                    continue

                # Include the current element in the permutation
                path.append(nums[i])

                # Mark the current element as used
                visited[i] = True

                # Recursively generate the remaining permutations
                dfs()

                # Mark the current element as unused
                visited[i] = False

                # Remove the last element to explore other possibilities
                path.pop()

        # Start DFS to generate all permutations
        dfs()

        # Return all possible permutations
        return result

# The core concept is to generate all possible arrangements of the given elements using backtracking. First, initialize an empty path to store the current permutation and a visited array to track used elements. Then use DFS to explore every possible choice. Include an unused element in the path, mark it as visited, and recursively generate the remaining permutations. When the path contains all elements, add a copy of it to the result. After recursion, unmark the element and remove it from the path to explore other possibilities. Finally, return all possible permutations.