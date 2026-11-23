# 1342. Number of Steps to Reduce a Number to Zero
 
# The optimal approach is bit manipulation
# Complexity: Time: O(log n), Space: O(1)

class Solution:
    def numberOfSteps(self, num: int) -> int:
        return num.bit_count() + num.bit_length() - 1 if num else 0
    
# The core concept is Use bit manipulation. bit_count() counts the number of set bits (1s), and bit_length() gives the number of binary digits. Together, they calculate the number of steps needed.
