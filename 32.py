# 1287. Element Appearing More Than 25% In Sorted Array

# Time Complexity: O(log n), Space Complexity: O(1)
# The optimal approach is check 4 quarter-spaced positions elements and use binary search.

class Solution(object):
    def findSpecialInteger(self, arr):
        n = len(arr)

        candidates = [arr[n // 4],arr[n // 2],arr[3 * n // 4]] # Check only 3 array element of quater boundary.

        for x in candidates:
            left = 0
            right = n

            # Find first occurrence
            while left < right:
                mid = (left + right) // 2
                if arr[mid] < x:
                    left = mid + 1
                else:
                    right = mid

            first = left

            left = 0
            right = n

            # Find position after last occurrence
            while left < right:
                mid = (left + right) // 2
                if arr[mid] <= x:
                    left = mid + 1
                else:
                    right = mid

            last = left

            if last - first > n // 4:
                return x

# The core concept is to take advantage of the fact that the array is sorted. If an element appears more than 25% of the array, its consecutive block of occurrences must cross at least one of the quarter positions: n/4, n/2, or 3n/4. Therefore, we only need to consider the elements at these three positions as candidates. Since the array is sorted, we can use binary search to find the first and last occurrence of each candidate and calculate its frequency. If the frequency is greater than n/4, we return that element.

#---------------------------------------------------------------------------------------------------------------------------------------------

# Time Complexity: O(n), Space Complexity: O(1)
# The simple approach is one-pass

class Solution(object):
    def findSpecialInteger(self, arr):
        n=len(arr) 
        count=1 

        for i in range(1,n):
            if arr[i]==arr[i-1]: # Match with previous element
                count+=1
            else:
                count=1
        
            if count > n//4: # Check it occur > 25%
                return arr[i]
                
        return arr[0] # if there is only one element in array

# The one-pass approach uses the fact that the array is sorted, so all occurrences of the same element are next to each other. We simply traverse the array once and maintain a count of consecutive occurrences. If the current element is the same as the previous element, we increase count; otherwise, we reset count to 1. As soon as count becomes greater than n // 4, we return that element. 
