# 300 – Longest Increasing Subsequence

# Optimal Approach: Dynamic Programming (Bottom-Up)
# Complexity: Time: O(N²), Space: O(N)

class Solution(object):
    def lengthOfLIS(self, nums):

        # Get the length of the array
        n = len(nums)

        # Initialize DP array with 1
        dp = [1] * n

        # Traverse each element
        for i in range(n):

            # Check all previous elements
            for j in range(i):

                # Check whether the sequence is increasing
                if nums[i] > nums[j]:

                    # Update the longest increasing subsequence
                    dp[i] = max(dp[i], dp[j] + 1)

        # Return the maximum subsequence length
        return max(dp)

# Recurrence Relation: (dp[i] = max (dp[i], dp[j]+1), if nums[i] > nums[j])
# Base Case: dp[i] = 1 for all i

# The core concept is to use Bottom-Up Dynamic Programming to find the length of the longest strictly increasing subsequence. First, initialize a DP array with 1 because every individual element forms an increasing subsequence of length one. Then traverse each element and compare it with all previous elements. If the current element is greater than a previous element, it can extend the increasing subsequence ending at that previous element. Update dp[i] by taking the maximum between its current value and dp[j] + 1. Finally, return the maximum value in the DP array, which represents the length of the longest increasing subsequence.