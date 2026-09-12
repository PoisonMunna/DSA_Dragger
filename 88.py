# 1423. Maximum Points You Can Obtain from Cards

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is Sliding Window 

class Solution(object):
    def maxScore(self, cardPoints, k):
        n = len(cardPoints)
        
        # Sum of all cards
        total = sum(cardPoints)
        
        # Number of cards that remain in the middle
        window_size = n - k
        
        # If we take all cards
        if window_size == 0:
            return total
        
        # Sum of first window
        window_sum = sum(cardPoints[:window_size])
        min_window = window_sum
        
        # Sliding window
        for i in range(window_size, n):
            window_sum += cardPoints[i]
            window_sum -= cardPoints[i - window_size]
            
            min_window = min(min_window, window_sum)
        
        return total - min_window

# The core concept is Fixed-Size Sliding Window + Complement. Instead of finding the maximum k cards to take from the two ends:

# Calculate n - k → number of cards left behind.
# Those remaining cards always form a continuous middle subarray.
# Find the minimum sum of a window of size n-k.
# Subtract it from the total sum.