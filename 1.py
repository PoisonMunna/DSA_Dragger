# 1. Two Sum  

# The optimized approach is to use a hash map.
# Time Complexity: O(n) , Space Complexity: O(n)
class Solution(object):
    def twoSum(self, nums, target):
        dict={}

        for i,num in enumerate(nums): # emumerate() func takes i(1st para) as index and num(2nd para) as value of list is predefined in func.
            comp = target - num

            if comp in dict:
                return [dict[comp],i]
            
            dict[num]=i

# Core concept of this approach is to store the index of each number in a hash map and check if the complement (target - current number) exists in the hash map. If it does, we return the indices of the two numbers that add up to the target.

#--------------------------------------------------------------------------------------------------------------------------------------

# For sorted array we use two pointer approach
# Time Complexity: O(n) , Space Complexity: O(1)
class Solution(object):
    def twoSum(self, numbers, target):
        left = 0
        right = len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                return [left + 1, right + 1]

            elif total < target:
                left += 1

            else:
                right -= 1

# Core concept of this approach is to use two pointers, one starting from the beginning and the other from the end of the sorted array. We calculate the sum of the two numbers at these pointers and adjust the pointers based on whether the sum is less than or greater than the target.If the sum is greater than the target, we move the right pointer to the left to decrease the sum. If the sum is less than the target, we move the left pointer to the right to increase the sum. We continue this process until we find the two numbers that add up to the target or until the pointers meet.