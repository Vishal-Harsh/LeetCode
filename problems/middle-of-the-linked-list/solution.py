class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return None
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow