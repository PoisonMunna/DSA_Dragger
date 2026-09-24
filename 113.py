# 875. Koko Eating Bananas

# Time Complexity: O(n log M), Space Complexity: O(1) , M = maximum pile size.
# The optimal approach is Binary Search

class Solution(object):
    def minEatingSpeed(self, piles, h):
        left, right = 1, max(piles)

        while left < right:
            mid = (left + right) // 2

            # finding ceil using floor --> p + (mid - 1) // mid 
            # sum the hour of each piles
            hours = sum((p + mid - 1) // mid for p in piles) 

            if hours <= h:
                right = mid
            else:
                left = mid + 1

        return left

# The core concept is binary search on the answer, where the answer is Koko's eating speed. For each speed, calculate the total hours required using ceiling division. If the hours are within the limit, try a smaller speed; otherwise, increase the speed.