# 930. Binary Subarrays With Sum

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is to use the sliding window technique with the formula: exactly(goal) = atMost(goal) − atMost(goal − 1)

class Solution:
    def numSubarraysWithSum(self, nums, goal):

        def atMost(k): # Returns the number of subarrays whose sum is at most k

            if k < 0:
                return 0

            left = 0 # Left pointer of the sliding window
            window_sum = 0 # Stores the sum of the current window
            count = 0 # Stores the number of valid subarrays

            for right in range(len(nums)): # Move the right pointer through the array
                window_sum += nums[right] # Add the current element to the window sum

                while window_sum > k: # Shrink the window until its sum is <= k
                    window_sum -= nums[left] # Remove the leftmost element from the window
                    left += 1 # Move the left pointer forward

                count += right - left + 1 # Number of valid subarrays ending at 'right'

            return count # Return total subarrays having sum at most k

        return atMost(goal) - atMost(goal - 1) # exactly(goal) = atMost(goal) - atMost(goal - 1)