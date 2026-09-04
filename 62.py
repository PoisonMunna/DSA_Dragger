# 3345. Smallest Divisible Digit Product I

# Time Complexity: O(1), Space Complexity: O(1)
# The optimal approach is to check numbers starting from n and calculate the product of their digits. Return the first number whose digit product is divisible by t.

class Solution(object):
    def smallestNumber(self, n, t):

        while True:
            x = n
            product = 1 # store product of digit

            while x > 0: # find product of digit
                digit = x % 10 
                product *= digit
                x //= 10

            if product % t == 0: # check if divisible return value
                return n

            n += 1

# The core concept is enumeration. Start from n and check each number one by one. For every number, extract each digit using % 10 and calculate the digit product. If the product is divisible by t, return that number. Since numbers are checked in increasing order, the first valid number is automatically the smallest answer. Also, a number containing 0 has digit product 0, so it will always satisfy the condition.