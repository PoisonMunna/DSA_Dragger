# 367. Valid Perfect Square

# Time Complexity: O(log n), Space Complexity: O(1)
# The optimal approach is Binary Search

class Solution:
    def isPerfectSquare(self, num):
        if num < 2:
            return True

        left, right = 2, num // 2

        while left <= right:
            mid = (left + right) // 2
            square = mid * mid

            if square == num:
                return True
            elif square < num:
                left = mid + 1
            else:
                right = mid - 1

        return False
    
# The core concept is to check whether any integer's square equals num. Compare mid * mid with the target: if it is smaller, move right; if it is larger, move left. Return True when an exact square is found, otherwise return False.