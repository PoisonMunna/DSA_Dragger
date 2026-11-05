# 135. Candy

# Optimal Approach: Two Pass Greedy
# Complexity: Time: O(n), Space: O(n)

class Solution:
    def candy(self, ratings):
        n = len(ratings)

        # Give every child at least one candy
        candies = [1] * n

        # Left to right: handle increasing ratings
        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                candies[i] = candies[i - 1] + 1

        # Right to left: handle decreasing ratings
        for i in range(n - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candies[i] = max(candies[i], candies[i + 1] + 1)

        # Return minimum total candies
        return sum(candies)

# Every child must receive at least one candy, and children with higher ratings must receive more candies than their lower-rated neighbours. Use two traversals: left to right to handle increasing ratings and right to left to handle decreasing ratings. Take the maximum of both requirements.