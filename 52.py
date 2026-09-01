# 167. Two Sum II - Input Array Is Sorted

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is to use the two-pointer.

class Solution(object):
    def twoSum(self, numbers, target):
        left = 0 # starting pointer
        right = len(numbers) - 1 # ending pointer

        while left < right: # looping condition
            total = numbers[left] + numbers[right] # initialize total

            if total == target: # if equal
                return [left + 1, right + 1]

            elif total < target: # if small shift pointer towards right
                left += 1

            else: # if large shift pointer towards left
                right -= 1

# The core concept is that the array is already sorted, use two pointers: one at the beginning (left) and one at the end (right). If their sum is too small, move left forward; if the sum is too large, move right backward. When the sum equals target, return the 1-based indices.