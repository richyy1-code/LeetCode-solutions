# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        curr1 = l1
        curr2 = l2
        prev1 = None
        prev2 = None
        while curr1 or curr2:
            if curr1:
                next_node = curr1.next
                curr1.next = prev1
                prev1 = curr1
                curr1 = next_node
            if curr2:
                next_node = curr2.next
                curr2.next = prev2
                prev2 = curr2
                curr2 = next_node
        dummy = ListNode()
        tail = dummy
        carry = 0
        
        while prev1 or prev2 or carry:
            digit1 = prev1.val if prev1 else 0
            digit2 = prev2.val if prev2 else 0
            total = digit1 + digit2 + carry
            carry = total//10
            tail.next = ListNode(total%10)
            tail = tail.next
            prev1 = prev1.next if prev1 else None
            prev2 = prev2.next if prev2 else None

        dummy = dummy.next
        curr = dummy
        prev = None
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        return prev




        