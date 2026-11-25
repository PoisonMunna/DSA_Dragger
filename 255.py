# 77 – Combinations

# Optimal Approach: Backtracking (Depth First Search – DFS)
# Complexity: Time: O(K × C(N, K)), Space: O(K)
# Where N = Number of elements and K = Combination size

class Solution(object):
    def combine(self, n, k):

        # Store all valid combinations
        result = []

        # Store the current combination
        path = []

        # DFS function to generate combinations
        def dfs(start):

            # Check whether the required combination size is reached
            if len(path) == k:

                # Add a copy of the current combination to the result
                result.append(path[:])

                # Stop further recursion
                return

            # Calculate how many more elements are needed
            remaining = k - len(path)

            # Calculate the last possible starting value
            # This avoids exploring values that cannot complete the combination
            last = n - remaining + 1

            # Traverse numbers from start to the last possible value
            for num in range(start, last + 1):

                # Include the current number in the combination
                path.append(num)

                # Recursively generate combinations using the next number
                dfs(num + 1)

                # Remove the last number to explore other possibilities
                path.pop()

        # Start DFS from number 1
        dfs(1)

        # Return all valid combinations
        return result

# The core concept is to generate all possible combinations of size k from numbers 1 to n using backtracking. Start with an empty path and recursively add numbers in increasing order. After adding a number, move to the next number so that repeated elements are not used. When the path contains exactly k elements, add a copy to the result. Backtracking removes the last number to explore other possibilities. The loop limit ensures that enough numbers remain to complete the combination, avoiding unnecessary recursive calls.