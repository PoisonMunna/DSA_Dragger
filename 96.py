# 503. Next Greater Element II

# Time Complexity: O(n) , Space Complexity: O(n)
# The optimal approach is Circular array + Monotonic Decreasing Stack + Traverse 2×.

class Solution(object):
    def nextGreaterElements(self, nums):
        n = len(nums)
        ans = [-1] * n
        stack = []

        for i in range(2 * n - 1, -1, -1):
            while stack and stack[-1] <= nums[i % n]:
                stack.pop()

            if i < n:
                ans[i] = stack[-1] if stack else -1

            stack.append(nums[i % n])

        return ans

# The core concept is the array is circular, traverse it twice (2n) and use i % n. Use a monotonic decreasing stack to find the next greater element efficiently. Remove elements from the stack that are smaller than or equal to the current element. The remaining stack top is the next greater element; if empty, answer is -1.