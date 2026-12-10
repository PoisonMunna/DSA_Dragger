# Problem 204: Count Primes

# Optimal Approach: Sieve of Eratosthenes
# Complexity: Time: O(n log (log n)), Space: O(n)

class Solution:
    def countPrimes(self, n):

        # Numbers below 2 are not prime
        if n <= 2:
            return 0

        # Assume every number is prime initially
        is_prime = [True] * n
        is_prime[0] = is_prime[1] = False

        # Check divisors only up to square root of n
        for i in range(2, int(n ** 0.5) + 1):

            if is_prime[i]:

                # Mark multiples of current prime as non-prime
                for j in range(i * i, n, i):
                    is_prime[j] = False

        # Count all remaining prime numbers
        return sum(is_prime)

# Core Concept: Instead of checking every number individually for primality, the Sieve of Eratosthenes eliminates multiples of prime numbers. For example, when we find 2, we mark its multiples as non-prime. Then we repeat for 3, 5, and so on. We start marking from i × i because smaller multiples have already been eliminated.