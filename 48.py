# 137. Single Number II

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is Bit Manipulation - State Machine using two bitmasks.

class Solution(object):
    def singleNumber(self, nums):
        ones=0
        twos=0
        for num in nums:
            ones=(ones^num) & ~twos # for first appearence
            twos=(twos^num) & ~ones # For second appearence
        return ones

# The core concept is using bit manipulation where using bit operation in terms of ones and two where if an element occur 3 times it automatically vanished and one who appear ones is easily stored in ones variable.

# Logic: At starting ones and twos be 0. After that looped ones xor with element and and-operation with not twos, same for twos xor with elemnt and and-operation with nto ones. Automatically one element appears ones get stored in ones, element appear twice stored in twos and element appear thrice get vashished, element appear 4th time get again appear in ones and looped get cycle  0 -> 1 -> 2 -> 0 -> ...