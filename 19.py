# 350. Intersection of Two Arrays II

# Time Complexity: O(n + m) , Space Complexity: O(n)
# The optimized approach is to use a hash map to find the intersection of two arrays.

class Solution(object):
    def intersect(self, nums1, nums2):
        count={} # Create a hash map to store the count of each element in the first array.
        for x in nums1:
            count[x]=count.get(x,0)+1 # Count the occurrences of each element in the first array and store it in the hash map.

        result=[] # Create a list to store the intersection of the two arrays.

        for x in nums2:
            if count.get(x,0)>0: # Check if the element in the second array is present in the hash map and has a count greater than 0.
                result.append(x) # Add the element to the result list and decrement its count in the hash map.
                count[x]-=1 # Decrement the count of the element in the hash map to avoid counting it again.
        
        return result 

# Core concept of this approach is to use a hash map to find the intersection of two arrays. The idea is to count the occurrences of each element in the first array and store it in a hash map. Then, we iterate through the second array and check if each element is present in the hash map and has a count greater than 0. If it does, we add it to the result list and decrement its count in the hash map to avoid counting it again. This approach has a time complexity of O(n + m) and a space complexity of O(n).

    
        