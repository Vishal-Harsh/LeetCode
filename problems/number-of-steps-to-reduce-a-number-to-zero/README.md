## Approach & Intuition
The problem requires counting the number of steps to reduce a number to zero. The simplest approach is to repeatedly apply the rules: if the number is odd, subtract 1; if it's even, divide by 2. This can be implemented with a loop that continues until the number becomes zero. Using bitwise operations can optimize the checks for odd/even and perform halving.

## Complexity Summary
- **Time Complexity**: O(log n). Each operation either subtracts 1 from an odd number or divides an even number by 2, leading to a logarithmic reduction in the number's value.
- **Space Complexity**: O(1). The algorithm uses a constant amount of space for variables.

## Key Edge Cases Handled
1. **num = 0**: The loop does not execute, and return 0 is correct.
2. **Negative numbers**: The problem assumes non-negative numbers, so no special handling is needed.
3. **Large values**: The algorithm efficiently handles large numbers due to the logarithmic time complexity.