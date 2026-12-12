The core approach is iterative pre-order traversal using a stack: process the current node, then push its right and left children onto the stack so left is visited before right. This avoids the overhead of recursion and ensures a constant overhead per level.

- **Core approach:** Uses an explicit stack to simulate the recursion, ensuring pre-order (node, left, right) order by pushing right first.
- **Key edge cases:** Returns an empty list for a `None` root; uses a single-node stack for leaves.