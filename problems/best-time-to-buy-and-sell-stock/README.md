### Approach Summary
- **Single Pass**: Track the minimum price seen so far and calculate potential profit at each step.
- **State Update**: Update `max_profit` by comparing current `price - min_price` with historical max.

### Edge Cases
- **Empty List**: Returns 0 immediately (though standard LeetCode input guarantees non-empty, defensive checking is good).
- **Descending Prices**: Loop handles naturally as `price - min_price` will be negative, preserving `max_profit = 0`.