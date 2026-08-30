# 686. Repeated String Match

# Time Complexity: O((m + n) × n) , Space Complexity: O(m + n) ------ m = len(b) , n = len(a)
# The optimal approach is to repeat a the minimum number of times needed to cover b, then check b in that string and one additional repetition if necessary.

class Solution(object):
    def repeatedStringMatch(self, a, b):
        count = (len(a)+len(b)-1)//len(a) # ceil value of number 
        s = a * count # repeat a to the count times

        if b in s: # base condition
            return count

        if b in s+a: # one join 'a' to count if repetition occur from middle
            return count+1

        return -1   

# The core concept is to repeat a until its length is at least b, then check whether b exists as a substring. Since b can cross the boundary between two repetitions, check one additional copy of a; if still not found, return -1.