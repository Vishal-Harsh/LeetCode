## Solution Summary

- **Core approach**: Track a running count of consecutive odd numbers. Reset to 0 when an even number is encountered. Return True immediately if the count reaches 3.
- **Edge cases**: 
  - Array with fewer than 3 elements: loop completes without hitting count >= 3, returns False.
  - No consecutive odds: count resets frequently, never reaches 3, returns False.
  - Early termination: if three odds appear early, we return immediately without scanning the rest.