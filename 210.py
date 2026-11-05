# 1029. Two City Scheduling

# Optimal Approach: Sorting by Cost Difference + Greedy
# Complexity: Time: O(n log n), Space: O(1) auxiliary

class Solution:
    def twoCitySchedCost(self, costs):
        # Sort by difference between city A and city B costs
        costs.sort(key=lambda x: x[0] - x[1])

        n = len(costs) // 2
        total = 0

        # Send first half to city A
        for i in range(n):
            total += costs[i][0]

        # Send remaining half to city B
        for i in range(n, len(costs)):
            total += costs[i][1]

        return total

# Calculate the cost difference between sending each person to city A and city B. Sort people by this difference, send the first half to city A and the remaining half to city B. This ensures the minimum total travelling cost while sending exactly half to each city.