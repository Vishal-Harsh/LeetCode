## Approach & Intuition

The Fibonacci sequence is defined recursively as `fib(n) = fib(n-1) + fib(n-2)` with base cases `fib(0) = 0` and `fib(1) = 1`. This solution directly translates the mathematical definition into a recursive function. Each call branches into two subproblems, resulting in an exponential number of redundant computations.

## Complexity Summary
- **Time Complexity:** O(2^n) — Each call generates two further calls, forming a binary tree of depth n.
- **Space Complexity:** O(n) — The maximum recursion depth is n, requiring O(n) stack space.

## Key Edge Cases Handled
- For `n < 2` (i.e., `n = 0` or `n = 1`), the function returns `n` directly, matching the base cases of the Fibonacci sequence.
- No special handling is needed for larger values since the recursion naturally reduces to the base cases.