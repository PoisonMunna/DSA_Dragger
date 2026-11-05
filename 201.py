# 55. Jump Game

# Optimal Approach: Greedy
# Complexity: Time: O(n), Space: O(1)

class Solution:
    def canJump(self, nums):
        max_reach = 0

        for i in range(len(nums)):
            # If current index is unreachable
            if i > max_reach:
                return False

            # Update maximum reachable position
            max_reach = max(max_reach, i + nums[i])

            # If last index is reachable
            if max_reach >= len(nums) - 1:
                return True

        return True

# Maintain the maximum reachable index while traversing the array. At every index, update the farthest position you can reach using the current jump. If the current index exceeds the maximum reachable index, return False; otherwise, the last index is reachable.