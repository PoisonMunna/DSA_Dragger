# 219. Contains Duplicate II

# Time Complexity: O(n), Space Complexity: O(n)
# The optimized approach is to use a hash map to store the last index of each element in the array and check if the current index minus the last index is less than or equal to k.

class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        last={}
        for i, num in enumerate(nums):
            if num in last:
                if i-last[num]<=k: # Check abs(i-j)<=k question creteria, if it is true then return True
                    return True
            
            last[num]=i # Update the last index of the current element in the hash map.
        return False

# Core concept of this approach is to use a hash map to store the last index of each element in the array. The idea is to iterate through the array and check if the current element is already present in the hash map. If it is, we check if the difference between the current index and the last index of that element is less than or equal to k. If it is, we return True. If not, we update the last index of the current element in the hash map. If we finish iterating through the array without finding any duplicates that satisfy the condition, we return False. 