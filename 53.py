# 15. 3Sum

# Time Complexity: O(n²), Space Complexity: O(1)
# The optimal approach is to use the two-pointer.

# Sort -> select i (sum of -i from i+1 to last index)-> check duplicate and skip

class Solution(object):
    def threeSum(self, nums):
        nums.sort() # Sort
        ans=[] # Empty array for answer

        for i in range(len(nums)-2): # till second element iterate the i
            if i>0 and nums[i]==nums[i-1]: # if duplicate skip
                continue 

            left = i+1 # initialize left pointer next to i index
            right = len(nums)-1 # initialize right pointer to last index

            while(left<right): # until both pointer overlapped
                total = nums[i]+nums[left]+nums[right] # total sum

                if total ==0: # if equal 0
                    ans.append([nums[i],nums[left],nums[right]]) # add the value

                    left+=1 # Both pointer moved if value found
                    right-=1

                    while left<right and nums[left]==nums[left-1]: # skip left pointer duplicate
                        left +=1
                    while left<right and nums[right]==nums[right+1]: # skip right pointer duplicate
                        right -=1
                        
                elif total > 0: # if sum is greater than 0
                    right-=1
                else:          # if sum is lesser than 0
                    left+=1
        return ans

# The core concept is to first sort the array, then fix one element and use two pointers (left and right) to find the other two elements. If the total sum is less than 0, move left forward to increase the sum; if it is greater than 0, move right backward to decrease the sum. When the sum is 0, store the triplet and skip duplicates to avoid repeated answers.
        