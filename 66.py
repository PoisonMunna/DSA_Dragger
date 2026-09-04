# 43. Multiply Strings

# Time Complexity: O(n × m), Space Complexity: O(n + m)
# The optimal approach is to simulate multiplication using an array, where each digit multiplication is stored directly in its correct position.

class Solution(object):
    def multiply(self, num1, num2):
        if num1 == "0" or num2 == "0": # If either number is 0, the result is 0
            return "0"

        n, m = len(num1), len(num2)
        result = [0] * (n + m) # Maximum length of result can be n + m

        # Start multiplying from the last digit
        for i in range(n - 1, -1, -1): #(start,stop,step) => (last_index ,till_index -1, step -1 means reverse)
            for j in range(m - 1, -1, -1):
                product = int(num1[i]) * int(num2[j]) # Multiply current digits

                pos = i + j + 1     # Position where the product belongs

                result[pos] += product     # Add product to the current position

                result[pos - 1] += result[pos] // 10  # Carry goes to the previous position
                result[pos] %= 10   # Keep only the last digit at current position

        return ''.join(map(str, result)).lstrip('0') # Convert array to string and remove leading zeros
        # map(str, result) means , apply str() to every element inside result.

# The core concept is to simulate the multiplication we do by hand. Multiply every digit of num1 with every digit of num2 and place the result at positions i + j and i + j + 1. % 10 keeps the current digit, while // 10 carries the extra value to the left. Finally, remove leading zeros and convert the array into a string.

#-------------------------------------------------------------------------------------------------------------------------------------------

# inbuilt function

class Solution(object):
    def multiply(self, num1, num2):
        return str(int(num1) * int(num2))