# 347 Top K Frequent Elements

# Time Complexity: O(n) , Space Complexity: O(n)
# The optimized approach is to use a hash map and bucket sort
class Solution(object):
    def topKFrequent(self, nums, k):

        #creating hash map
        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1  #.get() method is used to read the value of a key in a dictionary and 0 here as default value.

        #bucket sort 
        bucket=[[] for _ in range(len(nums)+1)] # Create buckets to store numbers based on their frequencies
        for num,count in freq.items(): # num is the key and count is the value in the freq dictionary.
            bucket[count].append(num) # append() method is used to add an element to the end of a list.

        #reverse bucket and get the top k frequent elements
        result=[]
        for i in range(len(bucket)-1,0,-1): #range(start, stop, step) function is used to iterate over the bucket list in reverse order.
            for num in bucket[i]:
                result.append(num)

                if len(result)==k:
                    return result

# Core concept of this approach is to use a hash map to count the occurrences of each number in the input list. We then create a list of buckets, where each bucket corresponds to a frequency count. We iterate through the frequency dictionary and place each number into the appropriate bucket based on its frequency. Finally, we iterate through the buckets in reverse order to collect the top k frequent elements and return them as a list.