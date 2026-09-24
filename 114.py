# 1011. Capacity To Ship Packages Within D Days

# Time Complexity: O(n log S), Space Complexity: O(1), S = sum of all weights
# The optimal approach is Binary Search

class Solution(object):
    def shipWithinDays(self, weights, days):
        left, right = max(weights), sum(weights)

        while left < right:
            mid = (left + right) // 2
            total = 0
            required_days = 1

            for weight in weights:
                if total + weight > mid: # check if sum > mid 
                    required_days += 1  # if yes increament
                    total = 0  # and reset value to 0
                total += weight 

            if required_days <= days:
                right = mid
            else:
                left = mid + 1

        return left

# The core concept is binary search is applied to the shipping capacity, ranging from the heaviest package to the total weight. Simulate shipping packages for a selected capacity and count the required days. If the capacity is sufficient, reduce it; otherwise, increase it.