**Core Approach**
- Use list comprehension to build result by indexing `nums` with each element's value: `nums[nums[i]]`.
- Since `nums` is a permutation of `0` to `n-1`, all indices are valid.

**Key Edge Cases**
- Single element array (`n=1`): `nums = [0]` → returns `[nums[0]] = [0]`.
- No special edge cases beyond `n ≥ 1` as inputs are guaranteed valid permutations.