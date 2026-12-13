# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy

        carry = 0
        
        while l1 or l2 or carry:
            if not l1:
                l1= ListNode(0)
            if not l2:
                l2 = ListNode(0)
            val = l1.val + l2.val + carry
            carry = val // 10
            val = val % 10

            curr.next = ListNode(val)

            l2, l1 = l2.next, l1.next
            curr = curr.next
        return dummy.next 
