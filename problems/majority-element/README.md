## Approach & Intuition

The solution uses a hash-based counting approach to identify the majority element. We leverage Python's `collections.Counter` class to efficiently count the frequency of each element in the array. Since the problem guarantees that a majority element (appearing more than ⌊n/2⌋ times) always exists, we can simply return the most frequent element from the Counter.

The `most_common(1)` method returns a list of the top 1 most common elements, from which we extract the element itself (index [0][0]).

## Complexity Summary

| Metric | Complexity | Reasoning |
|--------|-----------|-----------|
| Time   | O(n)      | Single pass through the array to count element frequencies |
| Space  | O(n)      | Storage for the hash map/Counter that tracks up to n unique elements |

## Key Edge Cases Handled

- **All elements identical**: Counter correctly identifies the single unique element as the majority.
- **Minimum array size (n=1)**: The sole element is trivially the majority element.
- **Multiple unique elements with one dominant**: The most_common method correctly returns the element with the highest count, which by problem guarantee must be the majority.>