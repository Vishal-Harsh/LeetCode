## Summary

- **Core Approach**: Brian Kernighan’s algorithm. Each iteration (`n &= n - 1`) clears the least significant set bit of `n`. The loop runs exactly as many times as there are 1-bits in `n`.
- **Key Edge Cases**: 
  - **Input `n = 0`**: The loop is not entered, and `0` is correctly returned.
  - **Large integers / leading zeros**: The algorithm handles them efficiently by only processing the remaining bits until `n` becomes zero, regardless of input size (within 32-bit constraint).