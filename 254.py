# 40 – Combination Sum II

# Optimal Approach: Backtracking (Depth First Search – DFS) + Sorting + Duplicate Skipping
# Complexity: Time: O(N × 2^N), Space: O(N)

class Solution(object):
    def combinationSum2(self, candidates, target):

        # Sort candidates to bring duplicate elements together
        candidates.sort()

        # Store all valid combinations
        result = []

        # Store the current combination
        path = []

        # DFS function to generate unique combinations
        def dfs(index, remaining):

            # Check whether the target sum is achieved
            if remaining == 0:

                # Add a copy of the current combination to the result
                result.append(path[:])

                # Stop further recursion
                return

            # Traverse all remaining candidates
            for i in range(index, len(candidates)):

                # Skip duplicate elements at the same recursion level
                if i > index and candidates[i] == candidates[i - 1]:
                    continue

                # Stop if the current candidate exceeds the remaining target
                if candidates[i] > remaining:
                    break

                # Include the current candidate in the combination
                path.append(candidates[i])

                # Recursively generate combinations using the next index
                dfs(i + 1, remaining - candidates[i])

                # Remove the last candidate to explore other possibilities
                path.pop()

        # Start DFS from index zero with the target value
        dfs(0, target)

        # Return all unique combinations
        return result

# The core concept is to find all unique combinations whose sum equals the target using backtracking. First, sort the candidates so that duplicate elements become adjacent. Then use DFS to explore possible combinations. Include the current candidate and recursively move to the next index because each candidate can be used only once. If the remaining target becomes zero, add a copy of the current combination to the result. Skip duplicate elements at the same recursion level to avoid generating repeated combinations. After recursion, remove the last candidate using backtracking to explore other possibilities. Finally, return all unique combinations.