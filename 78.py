# 209. Minimum Size Subarray Sum

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is 

class Solution:
    def minSubArrayLen(self, target, nums):
        left = 0  # left pointer
        curr_sum = 0  # sum
        ans = float('inf')  

        for right in range(len(nums)):
            curr_sum += nums[right]  # sum addition

            while curr_sum >= target: 
                ans = min(ans, right - left + 1)  # length update
                curr_sum -= nums[left] 
                left += 1 # left pointer update

        return 0 if ans == float('inf') else ans 

# The optimal approach is use two pointers (left, right) and maintain the current window sum. Expand right and add elements to the sum. While sum >= target, update the minimum length and shrink from left.