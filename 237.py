# 787 – Cheapest Flights Within K Stops

# Optimal Approach: Bellman-Ford Algorithm (Modified) – Dynamic Programming
# Complexity: Time: O(K × E), Space: O(V)

class Solution(object):
    def findCheapestPrice(self, n, flights, src, dst, k):

        # Stores the minimum cost to reach each city
        dist = [float('inf')] * n

        # Cost to reach the source city is 0
        dist[src] = 0

        # Perform at most K + 1 iterations
        for i in range(k + 1):

            # Create a copy to store updated distances
            temp = dist[:]

            # Traverse all available flights
            for u, v, price in flights:

                # Check if the source city is reachable
                if dist[u] != float('inf'):

                    # Calculate the new flight cost
                    newCost = dist[u] + price

                    # Update the minimum cost in the temporary array
                    temp[v] = min(temp[v], newCost)

            # Save the updated distances for the next iteration
            dist = temp

        # Check if the destination city is reachable
        if dist[dst] == float('inf'):
            return -1

        # Return the cheapest flight price
        return dist[dst]

# The core concept is to find the cheapest flight from the source city to the destination city using at most K stops. Since K stops allow a maximum of K + 1 flights, perform the Bellman-Ford relaxation process K + 1 times. In each iteration, traverse all flights and calculate the new cost using the previous distance array. Use a temporary copy (temp) to ensure that each iteration considers only paths with one additional flight. Update the minimum cost for every reachable destination city. Finally, return the cheapest cost to reach the destination. If the destination remains unreachable, return -1.