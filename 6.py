# 238 Product of Array Except Self

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimized approach is to use two passes to calculate the product of all elements except self.(Prefix-Suffix Approach)

class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)
        output = [1] * n  # Initialize the output array with 1s

        # Calculate prefix products
        left_product = 1 # intial value
        for i in range(n):
            output[i] = left_product # store prefix product in output array
            left_product *= nums[i] # update left_product for the next iteration

        # Calculate suffix products and multiply with prefix products
        right_product = 1 # intial value
        for i in range(n - 1, -1, -1): # (start, stop, step) function is used to iterate over the nums list in reverse order.
            output[i] *= right_product # store suffix product in output array
            right_product *= nums[i] # update right_product for the next iteration

        return output

# Core concept of this approach is to use two passes to calculate the product of all elements except self. In the first pass, we calculate the prefix products and store them in the output array. In the second pass, we calculate the suffix products and multiply them with the corresponding prefix products in the output array. This way, we achieve the desired result without using division and with O(1) extra space (excluding the output array).