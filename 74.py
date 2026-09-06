# 628. Maximum Product of Three Numbers

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is to find element in transversal by comparision without sorting.

class Solution:
    def maximumProduct(self, nums):
        max1 = max2 = max3 = float('-inf') # initial minus infinity
        min1 = min2 = float('inf') # initial infinity

        for x in nums:
            # Three largest
            if x > max1:
                max3 = max2
                max2 = max1
                max1 = x
            elif x > max2:
                max3 = max2
                max2 = x
            elif x > max3:
                max3 = x

            # Two smallest
            if x < min1:
                min2 = min1
                min1 = x
            elif x < min2:
                min2 = x

        return max(max1 * max2 * max3, min1 * min2 * max1) # either max 3 element or min 2 element and max 1 element

# The core concept is to track the 3 largest and 2 smallest numbers in one pass. The maximum product can only be either three largest numbers or two smallest negative numbers × largest number, so take the maximum of these two products.