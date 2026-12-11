# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        def length(head):
            curr = head
            length = 0
            while curr:
                length += 1
                curr = curr.next
            return length

        
        def reverse(head):
            prev = None
            curr = head
            while curr:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
            return prev
        
        head = reverse(head)

        if n == 1:
            head = head.next

        else:
            i = 1
            curr = head
            for i in range(n-2):
                curr = curr.next 
            curr.next = curr.next.next
        return reverse(head)
        
        

