# 3876 — Construct Uniform Parity Array II

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is find the smallest odd number in one pass, then check whether any even number is smaller than it. If yes → False; otherwise → True.

class Solution:
    def uniformArray(self, nums1):
        min_odd = float('inf')

        # Find the smallest odd number
        for x in nums1:
            if x % 2 == 1:
                min_odd = min(min_odd, x)

        # All numbers are even
        if min_odd == float('inf'):
            return True

        # Every even number must be >= smallest odd
        for x in nums1:
            if x % 2 == 0 and x < min_odd:
                return False

        return True

# The core concept is based on odd/even parity. First, find the smallest odd number in the array. Then check if any even number is smaller than that odd number. If yes, return False; otherwise, return True.