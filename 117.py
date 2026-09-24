# 34. Find First and Last Position of Element

# Time Complexity: O(log n), Space Complexity: O(1)
# The optimal approach is Binary Search

class Solution(object):
    def searchRange(self, nums, target):
        
        # Helper function to find the first index where a number is >= to the given target
        def lower_bound(t):
            left, right = 0, len(nums)
            
            while left < right:
                mid = (left + right) // 2
                
                if nums[mid] < t:
                    left = mid + 1
                else:
                    right = mid
                    
            return left
        
        # 1. Find the first occurrence of the target
        start = lower_bound(target)
        
        # 2. Validate if the target actually exists in the array
        if start == len(nums) or nums[start] != target:
            return [-1, -1]
        
        # 3. Find the exact index after the last occurrence, then step back by 1
        end = lower_bound(target + 1) - 1
        
        return [start, end]

# The core concept is to find the first and last occurrences of the target in a sorted array. A lower-bound search finds the first position where the value is greater than or equal to the target. Perform another boundary search to determine the final occurrence efficiently.