# 394. Decode String

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is stack approach

class Solution(object):
    def decodeString(self, s):
        stack = []
        num = 0    # for a num found
        curr = ""   # current string count

        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)  # to obtain string by string

            elif ch == '[':
                stack.append((curr, num)) # simple append
                curr = "" # current reset
                num = 0  # num reset

            elif ch == ']':
                prev, repeat = stack.pop()  # curr = prev and repeat = num from stack
                curr = prev + curr * repeat

            else:
                curr += ch  # simple increase current string

        return curr

# The core concept is use a stack to handle nested [] brackets. Store the previous string and repetition number whenever '[' appears. When ']' appears, pop them and build: previous + current × repeat. So the pattern is: number → save state → decode inside → repeat & combine.