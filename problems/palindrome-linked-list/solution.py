class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        if not head or not head.next:
            return True

        # Find middle node
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Reverse second half
        prev = slow.next
        slow.next = None
        second_list = []
        while prev:
            second_list.append(prev.val)
            prev = prev.next
        second_list.reverse()

        # Compare
        temp = head
        val_list = []
        while temp:
            val_list.append(temp.val)
            temp = temp.next

        first_half = val_list[:len(val_list)//2 + 1 if len(val_list) % 2 == 0 else len(val_list)//2 + 1]
        return first_half == second_list