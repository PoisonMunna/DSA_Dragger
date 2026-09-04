# 189. Rotate Array

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is to use the reversal algorithm. First reverse the entire array, then reverse the first k elements and finally reverse the remaining elements.

class Solution(object):
    def rotate(self, nums, k):
        n = len(nums) 
        k = k % n # Rotational Array position

        nums.reverse()              # reverse entire array
        nums[:k] = reversed(nums[:k])       # reverse first k elements
        nums[k:] = reversed(nums[k:])       # reverse remaining elements

# The core concept is the reversal technique. Reversing the whole array puts the last k elements at the front but in reverse order. Reversing the first k elements and the remaining elements restores their original order, giving the array its required rotation. k % n handles cases where k is larger than the array length.

# -------------------------------------------------------------------------------------------------------------------------------------------

# Same code inbuilt reverse function() 

class Solution(object):
    def rotate(self, nums, k):
        n = len(nums)
        k = k % n

        def reverse(left, right):
            while left < right:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        reverse(0, n - 1)      # reverse entire array
        reverse(0, k - 1)      # reverse first k elements
        reverse(k, n - 1)      # reverse remaining elements