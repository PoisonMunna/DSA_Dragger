# 692. Top K Frequent Words

# The optimal approach is to use a Counter and a Min-Heap of size K.
# Complexity: Time: O(N + U log K + K log K), Space: O(U + K)
# N = total words, U = distinct words

import heapq
from typing import List

class Solution:
    def findMaximizedCapital(self, k, w, profits, capital):
        # Zip capital and profits together, then sort by minimum capital required
        projects = sorted(zip(capital, profits))
        
        max_heap = []
        n = len(projects)
        ptr = 0
        
        for _ in range(k):
            # Add all projects we can afford with our current capital to the max-heap
            while ptr < n and projects[ptr][0] <= w:
                # Multiply by -1 because Python's heapq is a min-heap by default
                heapq.heappush(max_heap, -projects[ptr][1])
                ptr += 1
            
            # If the heap is empty, we can't afford any new projects
            if not max_heap:
                break
            
            # Pop the most profitable project and add its profit to our capital
            w -= heapq.heappop(max_heap)
            
        return w

# The core concept is Frequency Counting + Min-Heap. Use Counter to calculate each word's frequency and maintain a heap containing only the top k words. Remove the least frequent word first, using reverse alphabetical order to break frequency ties, then reverse the extracted result.