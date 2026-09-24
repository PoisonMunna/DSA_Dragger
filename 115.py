# 410. Split Array Largest Sum

# Time Complexity: O(n log S), Space Complexity: O(1), S = sum of all elements
# The optimal approach is Binary Search

class Solution(object):
    def splitArray(self, nums, k):
        left, right = max(nums), sum(nums)

        while left < right:
            mid = (left + right) // 2
            total = 0
            parts = 1

            for num in nums:
                if total + num > mid:  # check if sum > mid
                    parts += 1  # if yes increment 
                    total = 0   # update value
                total += num

            if parts <= k:
                right = mid
            else:
                left = mid + 1

        return left

# The core concept is the goal is to minimize the largest sum among k contiguous subarrays. Binary search a possible maximum sum and greedily create subarrays without exceeding that limit. If the number of required subarrays is within k, reduce the limit; otherwise, increase it.