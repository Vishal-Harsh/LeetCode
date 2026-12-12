class Solution:
    def maxPrimes(self, n: int, s: int) -> list[int]:
        result = []
        total = 0
        for i in range(2, n + 1):
            if total + i > s:
                break

            # Check if i is prime
            is_prime = True
            for j in range(2, int(i**0.5) + 1):
                if i % j == 0:
                    is_prime = False
                    break

            if is_prime:
                result.append(i)
                total += i

        return result