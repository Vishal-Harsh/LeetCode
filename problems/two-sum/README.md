### Core Approach
- Use a hashmap to store number → index pairs already seen.
- For each element, check if its complement (target - x) exists in the map.
- If found, return the stored index and current index.

### Key Edge Cases
- No valid pair exists: returns empty list (problem guarantees solution, so unreachable in valid inputs).
- Duplicate values: handled correctly since we store the most recent index.
- Negative numbers and zeros: handled naturally by integer arithmetic.