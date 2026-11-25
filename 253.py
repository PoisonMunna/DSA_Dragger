# 39 – Combination Sum

# Optimal Approach: Backtracking (Depth First Search – DFS)
# Complexity: Time: O(N^(T/M + 1)), Space: O(T/M)
# Where N = Number of candidates, T = Target, M = Minimum candidate value

class Solution(object):
    def combinationSum(self, candidates, target):

        # Store all valid combinations
        result = []

        # Store the current combination
        path = []

        # Sort candidates for easier processing
        candidates.sort()

        # DFS function to generate combinations
        def dfs(index, remaining):

            # Check whether the target sum is achieved
            if remaining == 0:

                # Add a copy of the current combination to the result
                result.append(path[:])

                # Stop further recursion
                return

            # Traverse all remaining candidates
            for i in range(index, len(candidates)):

                # Skip candidates greater than the remaining target
                if candidates[i] > remaining:
                    break

                # Include the current candidate in the combination
                path.append(candidates[i])

                # Recursively generate combinations using the same index
                dfs(i, remaining - candidates[i])

                # Remove the last candidate to explore other possibilities
                path.pop()

        # Start DFS from index zero with the target value
        dfs(0, target)

        # Return all valid combinations
        return result

# The core concept is to find all unique combinations whose sum equals the target using backtracking. First, sort the candidates to process smaller values before larger ones. Then use DFS to explore possible combinations. Include a candidate in the current path and recursively reduce the remaining target. Pass the same index to allow the candidate to be reused multiple times. If the remaining target becomes zero, add a copy of the current combination to the result. After recursion, remove the last candidate using backtracking to explore other possibilities. Start the next iteration from the current index to avoid duplicate combinations. Finally, return all valid combinations.