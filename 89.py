# 713. Subarray Product Less Than K

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is Sliding Window 

class Solution(object):
    def numSubarrayProductLessThanK(self, nums, k):
        # k=0
        if k <= 1:
            return 0

        left = 0
        product = 1 # initial product
        count = 0

        for right in range(len(nums)):
            product *= nums[right] # product element of subarray

            # window exceed condition
            while product >= k:
                product //= nums[left] 
                left += 1

            count += right - left + 1 # window size

        return count

# The core concept is Variable-Size Sliding Window by maintain a window where, product < k. Move right → multiply the new element. If product >= k → move left and divide the elements until the product is < k. For every right, count all valid subarrays ending at right.
