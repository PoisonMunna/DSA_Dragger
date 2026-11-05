# 45. Jump Game II

# Optimal Approach: Greedy
# Complexity: Time: O(n), Space: O(1)

class Solution:
    def jump(self, nums):
        jumps = 0
        current_end = 0
        farthest = 0

        for i in range(len(nums) - 1):
            # Find the farthest position reachable
            farthest = max(farthest, i + nums[i])

            # Reached the end of current jump range
            if i == current_end:
                jumps += 1
                current_end = farthest

        return jumps

# Use a greedy range-expansion technique to find the minimum jumps. Track the current jump boundary and the farthest position reachable. Whenever you reach the current boundary, increase the jump count and extend the boundary to the farthest position.