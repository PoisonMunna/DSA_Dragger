# 278. First Bad Version

# Time Complexity: O(log n), Space Complexity: O(1)
# The optimal approach is Binary Search

class Solution(object):
    def firstBadVersion(self, n):
        low = 1
        high = n

        while low<=high:
            mid=(low+high)/2
            if isBadVersion(mid):
                high=mid-1
            else:
                low=mid+1
        return low

# The core concept is to find the first bad version efficiently. Versions follow a pattern: [Good, Good, Good, Bad, Bad, Bad]. If mid is bad, search the left half; if mid is good, search the right half. When low == high, we have found the first bad version in O(log n) time.