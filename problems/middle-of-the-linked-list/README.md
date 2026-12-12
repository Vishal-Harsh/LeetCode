## Approach & Intuition

The **two-pointer (slow-fast)** technique is used to find the middle node in a single pass:
1. **slow** pointer moves one step at a time.
2. **fast** pointer moves two steps at a time.
3. When `fast` reaches the end of the list (either `None` or `fast.next` is `None`), `slow` will be at the middle node.

This works because by the time `fast` has traversed `n` nodes, `slow` has traversed `n/2` nodes.

**Why it works for both even and odd lengths:**
- For odd-length lists (e.g., 5 nodes): `fast` ends at the last node, `slow` is at node 3 (the exact middle).
- For even-length lists (e.g., 4 nodes): `fast` ends at `None` (after passing the last node), `slow` is at node 3 (the second middle, as per LeetCode's convention).

## Complexity Summary

| Metric | Value | Reasoning |
|--------|-------|-----------|
| **Time** | O(n) | The fast pointer traverses the list once (2 steps per iteration), covering all n nodes. |
| **Space** | O(1) | Only two pointers (`slow` and `fast`) are used; no extra data structures. |

## Key Edge Cases Handled

1. **Empty list (`head is None`)**: Returns `None` immediately without entering the loop.
2. **Single node**: `fast` and `slow` start at the same node; `fast.next` is `None`, so the loop doesn't execute, and the single node (which is the middle) is returned.
3. **Even-length list**: The algorithm returns the second middle node (e.g., for nodes 1→2→3→4, returns node 3), which matches the problem's expected output.
4. **Odd-length list**: Returns the exact middle node (e.g., for nodes 1→2→3→4→5, returns node 3).

The solution is optimal with minimal overhead and handles all edge cases correctly.