# 69. Sqrt(x)

# Time Complexity: O(log n), Space Complexity: O(1)
# The optimal approach is Binary Search

class Solution:
    def mySqrt(self, x):
        if x < 2:
            return x

        # for sqrt of x , it must lie in between 1 to x/2
        left = 1
        right = x // 2
        answer = 0

        while left <= right:
            mid = (left + right) // 2

            if mid * mid == x:
                return mid

            if mid * mid < x:
                answer = mid
                left = mid + 1
            else:
                right = mid - 1

        return answer
    
# ------------------------------------------------------------------------------------------------------------------------------------

class Solution(object):
    def mySqrt(self, x):
        # Base case: The square root of 0 is 0, and the square root of 1 is 1.
        if x < 2:
            return x

        # The square root of any number >= 2 will never exceed half of that number.
        # This optimizes our starting search space.
        left, right = 1, x // 2
        
        # Standard binary search loop
        while left <= right:
            mid = (left + right) // 2
            
            # Safely check if mid * mid <= x to prevent integer overflow.
            # We use division (mid <= x // mid) instead of multiplication.
            if mid <= x // mid:
                # If mid is a valid square root, a larger one might still exist.
                # Push the left boundary up to keep searching the right half.
                left = mid + 1
            else:
                # If mid squared is strictly greater than x, mid is too large.
                # Pull the right boundary down to search the left half.
                right = mid - 1
                
        # When the loop terminates (left > right), the 'right' pointer will 
        # always rest on the absolute largest valid integer square root.
        return right

# The core concept is binary search for the largest integer whose square is less than or equal to x. If mid * mid is small enough, save mid as a possible answer and search to the right. Otherwise, search to the left to find the integer square root.