## Approach & Intuition

The problem requires selecting the maximum number of primes whose sum does not exceed a given limit `s`. The greedy approach is to select primes in increasing order, as this maximizes the count of primes selected (smaller primes are 'cheaper' in terms of sum). 

We iterate from 2 to `n`, checking each number for primality using trial division. If a number is prime and adding it to the current total does not exceed `s`, we include it in the result and update the total. The loop terminates early if adding the next prime would exceed `s`.

## Complexity Summary

- **Time Complexity:** O(n * sqrt(n)), where `n` is the input upper bound. For each number up to `n`, we perform a primality check that takes O(sqrt(n)) time in the worst case.
- **Space Complexity:** O(k), where `k` is the number of primes selected. The result list stores at most `k` elements.

## Key Edge Cases Handled

1. **Small values of `n` and `s`**: If `n < 2`, the loop doesn't execute, and an empty list is returned.
2. **Sum limit constrains selection**: If the sum of the first few primes exceeds `s`, the loop breaks early, returning only the primes that fit within the limit.
3. **Non-prime numbers**: Non-prime numbers are skipped without affecting the total sum.
4. **Exact sum match**: If a prime causes the total to exactly equal `s`, it is included, and the next iteration will break since adding any further prime would exceed `s`.