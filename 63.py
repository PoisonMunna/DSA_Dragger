# 3099. Harshad Number

# Time Complexity: O(log n), Space Complexity: O(1)
# The optimal approach is to calculate the sum of digits and then check whether n is divisible by that digit sum.

class Solution(object):
    def sumOfTheDigitsOfHarshadNumber(self, x):
        n = x
        sum = 0 # initial sum =0

        while n > 0: # find sum of digit
            sum += n % 10 
            n //= 10

        return sum if x % sum == 0 else -1

# The core concept is to identify whether a number is a Harshad number. A number is a Harshad number if it is divisible by the sum of its digits. First calculate the digit sum using % 10 and // 10, then check n % digit_sum == 0. If true, return the digit sum; otherwise return -1.