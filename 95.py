# 496. Next Greater Element I

# Time Complexity: O(n + m) , n = length of nums2 , m = length of nums1 , Space Complexity: O(n)
# The optimal approach is Stack function

class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        stack = []
        nextGreater = {}

        for num in nums2:

            while stack and num > stack[-1]:
                smaller = stack.pop()
                nextGreater[smaller] = num

            stack.append(num)

        for num in stack:
            nextGreater[num] = -1

        return [nextGreater[num] for num in nums1]

# The core concept is Monotonic Decreasing Stack + Hash Map. We scan nums2 from left to right and maintain a stack of elements that haven't found their next greater element yet. The stack stays in decreasing order. When the current number is greater than the stack's top, the current number is the next greater element for the popped element, so we store that relationship in a hash map. After processing nums2, we use the hash map to directly find the answer for every element in nums1.