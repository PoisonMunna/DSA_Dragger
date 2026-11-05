# 134. Gas Station

# Optimal Approach: Greedy
# Complexity: Time: O(n), Space: O(1)

class Solution:
    def canCompleteCircuit(self, gas, cost):
        total = 0
        tank = 0
        start = 0

        for i in range(len(gas)):
            diff = gas[i] - cost[i]

            # Calculate total available gas
            total += diff

            # Update current tank
            tank += diff

            # If tank becomes negative, reset starting point
            if tank < 0:
                start = i + 1
                tank = 0

        # If total gas is insufficient, journey is impossible
        return start if total >= 0 else -1

# Calculate the difference between gas available and cost at every station. If the running tank becomes negative, the current starting point cannot complete the journey, so reset the starting position to the next station. If total gas is less than total cost, return -1.