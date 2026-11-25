# 90 – Subsets II

# Optimal Approach: Backtracking (Depth First Search – DFS) + Sorting
# Complexity: Time: O(N × 2^N), Space: O(N × 2^N)

class Solution(object):
    def subsetsWithDup(self, nums):

        # Sort the array to bring duplicate elements together
        nums.sort()

        # Store all possible unique subsets
        result = []

        # Store the current subset
        path = []

        # DFS function to generate unique subsets
        def dfs(index):

            # Add the current subset to the result
            result.append(path[:])

            # Traverse all remaining elements
            for i in range(index, len(nums)):

                # Skip duplicate elements at the same recursion level
                if i > index and nums[i] == nums[i - 1]:
                    continue

                # Include the current element in the subset
                path.append(nums[i])

                # Recursively generate subsets using the next index
                dfs(i + 1)

                # Remove the last element to explore other possibilities
                path.pop()

        # Start DFS from index zero
        dfs(0)

        # Return all unique subsets
        return result

# The core concept is to generate all possible unique subsets using backtracking. First, sort the array so that duplicate elements become adjacent. Then use DFS to explore every possible subset. Add a copy of the current path to the result at every recursive call. Before including an element, check whether it is a duplicate of the previous element at the same recursion level. If it is a duplicate, skip it to avoid generating repeated subsets. Otherwise, include the element, recursively explore the next index, and remove it using backtracking. Finally, return all unique subsets.