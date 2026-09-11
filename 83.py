# 239. Sliding Window Maximum

# Time Complexity: O(n) , Space Complexity: O(k)
# The optimal approach is Sliding window maximum → Monotonic decreasing deque.

from collections import deque

class Solution(object):
    def maxSlidingWindow(Self, nums, k):
        dq = deque()
        ans = []
    
        for i in range(len(nums)):
            # Remove indices outside the current window
            while dq and dq[0] <= i - k:
                dq.popleft()
    
            # Remove smaller values from the back
            while dq and nums[dq[-1]] <= nums[i]:
                dq.pop()
    
            dq.append(i)
    
            # Window is ready
            if i >= k - 1:
                ans.append(nums[dq[0]])
    
        return ans

# ------------------------------------------------------------------------------------------------------------------------------------------

class Solution(object):
    def maxSlidingWindow(self, nums, k):
        dq = [0] * len(nums)
        left = 0
        right = 0
        ans = []

        for i in range(len(nums)):

            # Remove elements outside the window
            if left < right and dq[left] <= i - k:
                left += 1

            # Remove smaller elements from the back
            while left < right and nums[dq[right - 1]] <= nums[i]:
                right -= 1

            # Add current index
            dq[right] = i
            right += 1

            # Window is of size k
            if i >= k - 1:
                ans.append(nums[dq[left]])

        return ans