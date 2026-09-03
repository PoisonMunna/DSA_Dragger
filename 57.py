# 16. 3Sum Closest

# Time Complexity: O(n²), Space Complexity: O(1)
# The optimal approach is to use the two-pointer.

class Solution:
    def threeSumClosest(self, nums, target):
        nums.sort() # Sorting
        closest = nums[0] + nums[1] + nums[2] # Initial value assigned

        for i in range(len(nums) - 2): # loop till second last element
            left = i + 1 # left pointer
            right = len(nums) - 1 # right pointer

            while left < right: # normal looping condition
                total = nums[i] + nums[left] + nums[right] # total check

                if abs(total - target) < abs(closest - target): # for closest value approach, abs() for absolute value in +ve only.
                    closest = total

                if total < target: # left pointer shift
                    left += 1
                elif total > target: # right pointer shift
                    right -= 1
                else:
                    return total

        return closest

# The core concept is to sort the array and use two pointers for each fixed element to find a triplet whose sum is closest to the target.If the current sum is smaller than the target, move left forward; if larger, move right backward, while keeping track of the closest sum.