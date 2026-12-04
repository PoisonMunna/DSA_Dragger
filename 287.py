# 152 – Maximum Product Subarray

# Optimal Approach: Dynamic Programming + Space Optimization
# Complexity: Time: O(N), Space: O(1)

class Solution(object):
    def maxProduct(self, nums):

        # Initialize maximum and minimum products
        curr_max = nums[0]
        curr_min = nums[0]

        # Store overall maximum product
        result = nums[0]

        # Traverse remaining elements
        for i in range(1, len(nums)):

            num = nums[i]

            # Swap when current number is negative
            if num < 0:
                curr_max, curr_min = curr_min, curr_max

            # Update maximum and minimum products
            curr_max = max(num, curr_max * num)
            curr_min = min(num, curr_min * num)

            # Update overall result
            result = max(result, curr_max)

        # Return maximum product
        return result

# Recurrence Relation:
# curr_max = max(num, curr_max * num)
# curr_min = min(num, curr_min * num)

# Base Case: curr_max = curr_min = result = nums[0]

# Core Concept: The core concept is to use Dynamic Programming with constant space to find the contiguous subarray having the maximum product. Both maximum and minimum products are maintained because multiplying by a negative number can turn the minimum product into the maximum product. Whenever a negative number appears, swap the current maximum and minimum values. Then update both values using the current number and previous products. Finally, maintain the overall maximum product and return it.