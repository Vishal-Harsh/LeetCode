• Core approach: DFS returning min depth to either leaf, avoiding partial skips of empty subtrees.
• Key edge cases: null root → 0; missing one child → use the existing subtree depth.