# 43: Multiply Strings

# Optimal Approach: Grade School Multiplication
# Complexity: Time: O(m × n), Space: O(m x n)

class Solution:
    def multiply(self, num1, num2):

        if num1 == "0" or num2 == "0":
            return "0"

        m, n = len(num1), len(num2)
        result = [0] * (m + n)

        # Multiply digits from right to left
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):

                mul = int(num1[i]) * int(num2[j])

                p1, p2 = i + j, i + j + 1

                total = mul + result[p2]

                result[p2] = total % 10
                result[p1] += total // 10

        # Convert list into string
        return ''.join(map(str, result)).lstrip('0')

# Core Concept: Multiply two numbers digit by digit without converting them into integers. Store each multiplication result at its correct position in an array and handle carry just like traditional multiplication.