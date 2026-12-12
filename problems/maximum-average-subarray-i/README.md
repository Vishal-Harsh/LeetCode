### Approach
- **Core approach**: Sliding window to compute max average of a fixed-size k.
- **Key edge cases**: Ensure k equals length of nums (single window), k equals 1 (max element).

### Implementation Details
- Initialize the window and compute its average.
- Slide window one step at a time, updating current sum and max average concisely.
- Only one pass through the array is required.