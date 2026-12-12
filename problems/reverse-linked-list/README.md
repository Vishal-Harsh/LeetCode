### Reverse Linked List Explanation

- **Core Approach:

  - Initialize `prev` to `None` and `curr` to head of list.
  - Iterate until `curr` becomes null.
  - Use a temporary pointer to save the next node before reversing current link.
  - Shift `prev` and `curr` pointers forward at each iteration.

- **Key Edge Cases:

  - **Empty List**: When `head` is `None`, `prev` remains the initial value (`None`), returning correctly.
  - **Single Node**: When only one node exists, `curr.next = prev` correctly makes it point to `None`. 