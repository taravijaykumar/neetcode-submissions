class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # first pass: count length
        N = 0
        curr = head
        while curr:
            N += 1
            curr = curr.next

        # if removing the head
        if n == N:
            return head.next

        # second pass: stop at node before target
        curr = head
        index = 0
        while curr:
            if index == N - n - 1:
                curr.next = curr.next.next
                break
            curr = curr.next
            index += 1

        return head
