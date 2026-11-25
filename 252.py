# 47 – Permutations II

# Optimal Approach: Backtracking (Depth First Search – DFS) + Sorting + Visited Array
# Complexity: Time: O(N × N!), Space: O(N × N!)

class Solution(object):
    def permuteUnique(self, nums):

        # Sort the array to bring duplicate elements together
        nums.sort()

        # Store all unique permutations
        result = []

        # Store the current permutation
        path = []

        # Track which elements are already used
        visited = [False] * len(nums)

        # DFS function to generate unique permutations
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

                # Skip duplicate elements at the same recursion level
                if i > 0 and nums[i] == nums[i - 1] and not visited[i - 1]:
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

        # Start DFS to generate all unique permutations
        dfs()

        # Return all unique permutations
        return result

# The core concept is to generate all unique arrangements of the given elements using backtracking. First, sort the array so that duplicate elements become adjacent. Then initialize an empty path and a visited array to track used elements. During DFS, skip an element if it is already used. Also skip a duplicate element when its previous identical element has not been used in the current path. This ensures that duplicate elements are selected in a consistent order and repeated permutations are avoided. Include the selected element, mark it as visited, and recursively generate the remaining permutations. After recursion, unmark the element and remove it from the path using backtracking. When the path contains all elements, add a copy to the result. Finally, return all unique permutations.