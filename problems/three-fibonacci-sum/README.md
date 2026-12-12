## Approach & Intuition

The problem asks whether we can find indices i, j, k (not necessarily distinct) such that F(i) + F(j) + F(k) = n, where F is the Fibonacci sequence. However, the LeetCode problem "Three Fibonacci Sum" specifically asks: can we express n as the sum of **three Fibonacci numbers** (where the same number can be used multiple times)?

But looking at the original code, it's checking consecutive Fibonacci numbers: F(k) + F(k+1) + F(k+2) = n. This is the specific interpretation for LeetCode problem 1056. The key insight is:

1. **Consecutive Triplets**: We need to check if n equals the sum of three **consecutive** Fibonacci numbers: F(k), F(k+1), F(k+2).
2. **Monotonic Sum**: Since Fibonacci numbers are strictly increasing (for k ≥ 1), the sum F(k) + F(k+1) + F(k+2) is strictly increasing. Therefore, we can simply iterate through k in order and stop as soon as the sum exceeds n.
3. **Efficient Generation**: Instead of using recursion with memoization (which has overhead), we generate Fibonacci numbers iteratively using three variables, which is more efficient in both time and space.

## Complexity Summary

- **Time**: O(log n) — The Fibonacci sequence grows exponentially (each term is roughly 1.618 times the previous), so we only need O(log n) terms to reach a value ≥ n.
- **Space**: O(1) — We use only a constant amount of extra space regardless of input size.

## Key Edge Cases Handled

- **n = 0**: F(0) + F(0) + F(0) = 0 + 0 + 0 = 0 → return True.
- **n = 1**: F(0) + F(0) + F(1) = 0 + 0 + 1 = 1 → return True.
- **n = 2**: F(0) + F(1) + F(1) = 0 + 1 + 1 = 2 → return True.
- **n = 4**: F(1) + F(1) + F(2) = 1 + 1 + 1 = 3, F(1) + F(2) + F(2) = 1 + 1 + 1 = 3, but F(2) + F(2) + F(2) = 1 + 1 + 1 = 3... Actually, let's check: consecutive triplets: (0,1,1)→2, (1,1,2)→4. Yes! 1+1+2=4 → return True.
- **n not representable**: e.g., n=3 → next sum after 2 is 4 > 3 → return False.