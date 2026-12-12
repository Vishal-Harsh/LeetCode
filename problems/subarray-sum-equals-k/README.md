**Approach:** Use a hashmap to store prefix sums and their frequencies. For each element, check if `current_sum - k` exists in the map, and add its frequency to the result.

**Edge Cases:**
- Negative numbers can exist, so no sliding window is used.
- Multiple subarrays can have the same sum, so we count all occurrences.