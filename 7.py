# 1464 Maximum Product of Two Elements in an Array

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimized approach is to find the two largest elements in the array and calculate their product after subtracting 1 from each.
class Solution(object):
    def maxProduct(self, nums):
        first=second=0
        for num in nums:
            if num>first:
                second=first # Update second to be the previous first
                first=num # Update first to be the current num
            elif num>second:
                second=num # Update only second if num is greater than second but less than first
        
        return (first-1)*(second-1)

# Core concept of this approach is to find the two largest elements in the array and calculate their product after subtracting 1 from each. We iterate through the array once, keeping track of the two largest numbers, and then return the product of (first-1) and (second-1). This approach has a time complexity of O(n) and a space complexity of O(1).