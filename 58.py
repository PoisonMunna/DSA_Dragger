# 18. 4Sum

# Time Complexity: O(n³), Space Complexity: O(1)
# The optimal approach is to use the two-pointer.
# Sort → fix first two elements → use two pointers for the remaining two.

class Solution:
    def fourSum(self, nums, target):
        nums.sort() # Sorting
        result = []
        n = len(nums)

        for i in range(n - 3): # First loop till third last element
            if i > 0 and nums[i] == nums[i - 1]: # skip duplicate
                continue

            for j in range(i + 1, n - 2): # Second loop till second last element
                if j > i + 1 and nums[j] == nums[j - 1]: # skip duplicate
                    continue

                left = j + 1 # left pointer
                right = n - 1 # right pointer

                while left < right: # loop run till overlapped
                    total = nums[i] + nums[j] + nums[left] + nums[right] # total

                    if total == target: 
                        result.append([
                            nums[i], nums[j], nums[left], nums[right]
                        ]) # total value

                        left += 1 # move both pointer if value is found
                        right -= 1

                        while left < right and nums[left] == nums[left - 1]: # skip duplicate
                            left += 1

                        while left < right and nums[right] == nums[right + 1]: # skip duplicate
                            right -= 1

                    elif total < target: # left pointer shift
                        left += 1
                    else:                # right pointer shift
                        right -= 1

        return result

# The core concept is to sort the array and use two nested loops + two pointers to find four numbers whose sum equals the target. After fixing the first two numbers, use left and right to find the remaining two, moving pointers based on whether the sum is smaller or larger than the target.