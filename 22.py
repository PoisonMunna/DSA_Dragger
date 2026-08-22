# 220. Contains Duplicate III

# Time Complexity: O(n), Space Complexity: O(n)
# The optimized approach is to use a hash map to store the last index of each element in the array and check if the current index minus the last index is less than or equal to indexDiff and the absolute difference between the current element and the last element is less than or equal to valueDiff.

class Solution:
    def containsNearbyAlmostDuplicate(self, nums, indexDiff, valueDiff):
        # If valueDiff is negative, the condition is impossible.
        if valueDiff < 0 or indexDiff <= 0:
            return False

        buckets = {}

        # Bucket size
        width = valueDiff + 1

        for i, num in enumerate(nums):

            # Find which bucket num belongs to
            bucket = num // width

            # 1. Same bucket
            # Numbers in the same bucket differ by <= valueDiff
            if bucket in buckets:
                return True

            # 2. Check left bucket
            if bucket - 1 in buckets:
                if abs(num - buckets[bucket - 1]) <= valueDiff:
                    return True # Check if the absolute difference between the current number and the number in the left bucket is less than or equal to valueDiff. If it is, return True.

            # 3. Check right bucket
            if bucket + 1 in buckets:
                if abs(num - buckets[bucket + 1]) <= valueDiff:
                    return True # Check if the absolute difference between the current number and the number in the right bucket is less than or equal to valueDiff. If it is, return True.

            # Put current number into its bucket
            buckets[bucket] = num

            # 4. Maintain sliding window
            # Remove the element that is too far away in index
            if i >= indexDiff:
                old_num = nums[i - indexDiff] # Update old_num to the number that is indexDiff away from the current index. 
                old_bucket = old_num // width # Update old_bucket to the bucket of the old_num.

                del buckets[old_bucket] # Delete the old_bucket from the buckets dictionary to maintain the sliding window of size indexDiff.

        return False

# Core concept of this approach is to use a hash map to store the last index of each element in the array. The idea is to iterate through the array and check if the current element is already present in the hash map. If it is, we check if the difference between the current index and the last index of that element is less than or equal to indexDiff and if the absolute difference between the current element and the last element is less than or equal to valueDiff. If both conditions are satisfied, we return True. If not, we update the last index of the current element in the hash map. If we finish iterating through the array without finding any duplicates that satisfy the condition, we return False.