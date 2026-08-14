# 217. Contains Duplicate 

# Time Complexity: O(n) , Space Complexity: O(n)
# The optimized approach is to use a hash set.
class Solution(object):
    def containsDuplicate(self, nums):
        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False

# Core concept of this approach is to use a hash set to keep track of the numbers we have seen so far. As we iterate through the list, we check if the current number is already in the set. If it is, we return True, indicating that there is a duplicate. If not, we add the number to the set and continue. If we finish iterating through the list without finding any duplicates, we return False.

#---------------------------------------------------------------------------------------------------------------------------------------

# Time Complexity: O(n) , Space Complexity: O(1)       
# In python we can also approach using set() function. 
class Solution(object):
    def containsDuplicate(self, nums):
        return len(nums) != len(set(nums))

# Core concept of this approach is to convert the list to a set, which automatically removes duplicates. We then compare the length of the original list with the length of the set. If they are not equal, it means there were duplicates in the original list, and we return True. If they are equal, we return False, indicating that there are no duplicates.