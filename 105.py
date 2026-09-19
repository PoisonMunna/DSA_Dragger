# 316. Remove Duplicate Letters

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is monotonic increasing stack approach + Greedy 

class Solution(object):
    def removeDuplicateLetters(self, s):
        count = {}
        
        # Count frequency of each character
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        
        stack = []
        seen = set()
        
        for ch in s:
            count[ch] -= 1
            
            # Already in stack → skip
            if ch in seen:
                continue
            
            # Remove larger characters if they appear again later
            while stack and stack[-1] > ch and count[stack[-1]] > 0:
                removed = stack.pop()
                seen.remove(removed)
            
            stack.append(ch)
            seen.add(ch)
        
        return ''.join(stack)

# The core concept is we need the smallest lexicographical string containing every distinct character exactly once. When a smaller character comes, remove a larger character from the stack only if that larger character appears again later. Use a frequency count + stack + visited set to make sure every character appears only once.