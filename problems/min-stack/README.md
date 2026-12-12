### Explanation Summary

- **Approach**: Uses an additional `mins` stack to track current minimums in O(1) time for all required operations.
- **Key Edge Cases**: Appends equal values to both stacks to accurately track duplicate minimums; assumes non-empty stacks for `pop`, `top`, and `getMin` to avoid index errors.