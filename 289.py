# 673 – Number of Longest Increasing Subsequence

# Optimal Approach: Dynamic Programming
# Complexity: Time: O(N²), Space: O(N)

class Solution(object):
    def findNumberOfLIS(self, nums):

        n = len(nums)

        # Initialize length and count arrays
        dp = [1] * n
        count = [1] * n

        # Store maximum LIS length
        max_len = 1

        # Traverse each element
        for i in range(n):

            for j in range(i):

                # Check increasing subsequence
                if nums[j] < nums[i]:

                    # Found a longer subsequence
                    if dp[j] + 1 > dp[i]:
                        dp[i] = dp[j] + 1
                        count[i] = count[j]

                    # Found another subsequence of same length
                    elif dp[j] + 1 == dp[i]:
                        count[i] += count[j]

            # Update maximum length
            max_len = max(max_len, dp[i])

        # Count all LIS of maximum length
        result = 0

        for i in range(n):
            if dp[i] == max_len:
                result += count[i]

        return result

# Recurrence Relation:
# dp[i] = max(dp[i], dp[j] + 1)
# count[i] = count[j] if a longer LIS is found
# count[i] += count[j] if an equal-length LIS is found

# Base Case: dp[i] = 1, count[i] = 1

# Core Concept: The core concept is to use Dynamic Programming to find the number of longest increasing subsequences in an array. Two arrays are maintained: dp[i] stores the length of the longest increasing subsequence ending at index i, while count[i] stores the number of subsequences having that length. For every element, check all previous elements. If a smaller element is found, update the LIS length and count. If another subsequence of the same maximum length is found, add its count. Finally, sum the counts of all positions having the overall maximum LIS length.