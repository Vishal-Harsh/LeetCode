# Number of Steps to Reduce a Number to Zero

## Approach & Intuition
The problem requires us to simulate the process of reducing a number to zero by following two rules:
1. If the number is even, divide it by 2.
2. If the number is odd, subtract 1.

Each operation counts as one step. We simply iterate until the number becomes zero, applying the appropriate operation and incrementing a step counter.

This approach directly mirrors the problem's description and is intuitive. The key insight is that each iteration either halves the number (when even) or decrements it by 1 (when odd), both of which move us closer to zero.

## Complexity Summary
- **Time Complexity:** O(log n) — The number of divisions by 2 is at most log2(n), and each division is preceded by at most one subtraction. Thus, the total number of steps is bounded by 2 * log2(n), which simplifies to O(log n).
- **Space Complexity:** O(1) — Only a constant amount of additional space is used (the counter and the input variable itself).

## Key Edge Cases Handled
- **num = 0:** The loop does not execute, and the function returns 0 immediately, which is correct since no steps are needed.
- **Large numbers:** The algorithm handles large numbers efficiently due to the logarithmic time complexity.
- **Negative numbers:** The problem guarantees `num` is non-negative, so no special handling is required for negative inputs.