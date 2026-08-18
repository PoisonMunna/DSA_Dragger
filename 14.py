# 380. Insert Delete GetRandom O(1)

# Time Complexity: O(1) , Space Complexity: O(n)
# The optimized approach is to use a combination of a list and a hash map to achieve O(1) time complexity for insert, delete, and getRandom operations.

import random

class RandomizedSet(object):

    def __init__(self):
        self.nums=[] # List to store the elements
        self.pos={} # Hash map to store the position of each element in the list

    def insert(self, val):
        if val in self.nums: # Check if the value already exists in the list, if it does, return False
            return False
        
        self.pos[val]=len(self.nums) # Store the index of the new value in the hash map
        self.nums.append(val) # Add the new value to the end of the list
        return True
        

    def remove(self, val):
        if val not in self.nums: # Check if the value exists in the list, if it doesn't, return False
            return False
        
        idx=self.pos[val] # Get the index of the value to be removed from the hash map
        last=self.nums[-1] # Get the last element in the list to replace the removed element

        self.nums[idx]=last # First replace the element to be removed with the last element in the list
        self.pos[last]=idx # Then update the index of the last element in the hash map to the index of the removed element

        self.nums.pop() # Remove the last element from the list using the pop() method for lists.
        del self.pos[val] # Remove the value from the hash map using the del statement for dictionaries.
        return True

    def getRandom(self):
        return random.choice(self.nums) # Use the random.choice() function to return a random element from the list. 

# The core concept of this approach is to maintain a list to store the elements and a hash map to store the index of each element in the list. When inserting a new element, we add it to the end of the list and store its index in the hash map. When removing an element, we replace it with the last element in the list and update the index of the last element in the hash map. This allows us to achieve O(1) time complexity for insert, delete, and getRandom operations.