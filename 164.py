# 633. Sum of Square Numbers 

# Complexity: Time : O(sqrt{c}), space : O(1)
# The optimal approach is Binary Search

class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        a, b = 0, int(c ** 0.5)

        while a <= b:
            s = a*a + b*b
            if s == c:
                return True
            if s < c:
                a += 1
            else:
                b -= 1

        return False

# The core concept is Find two integers (a) and (b) such that (a^2+b^2=c). Use two pointers: increase a when the sum is too small and decrease b when it is too large.