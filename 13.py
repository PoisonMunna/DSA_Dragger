# 229. Majority Element II

# Time complexity: O(n) Space complexity: O(1)
# The optimized approach is to use the Boyer-Moore Voting Algorithm(Two candidates).
class Solution(object):
    def majorityElement(self, nums):
        candidate1=None
        candidate2=None
        count1=count2=0

        for num in nums:
            if num==candidate1: # Check if the current number matches candidate1, if so increment count1
                count1+=1
            elif num==candidate2: # Check if the current number matches candidate2, if so increment count2
                count2+=1 
            elif count1==0: # If count1 is zero, we can assign the current number as candidate1 and set count1 to 1
                candidate1=num
                count1=1
            elif count2==0: # If count2 is zero, we can assign the current number as candidate2 and set count2 to 1
                candidate2=num
                count2=1
            else:
                count1-=1
                count2-=1

        # Check that candidates appear more than n/3 times in the array
        result=[]
        for candidate in [candidate1,candidate2]:
            if nums.count(candidate)>len(nums)//3:
                result.append(candidate)
        
        return result

# The core concept of this approach is to maintain two candidates for the majority element and their respective counts. If the current number matches one of the candidates, we increment its count. If the count of a candidate reaches zero, we replace it with the current number and reset its count to one. If the current number does not match either candidate and both counts are non-zero, we decrement both counts. After processing all numbers, we check if the candidates appear more than n/3 times in the array and return them as a list.

        