# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        integer1 = []
        integer2 = []
        curr1 = l1
        curr2 = l2
        while curr1 or curr2:
            if curr1:
                integer1.append(curr1.val)
            if curr2:
                integer2.append(curr2.val) 
            curr1 = curr1.next if curr1 else None
            curr2 = curr2.next if curr2 else None
        dummy = ListNode()
        tail = dummy
        carry = 0
        while integer1 or integer2 or carry:
            digit1 = integer1[-1] if integer1 else 0
            digit2 = integer2[-1] if integer2 else 0
            total = digit1 + digit2 + carry
            carry = total//10
            tail.next = ListNode(total%10)
            tail = tail.next
            if integer1:
                integer1.pop()
            if integer2:
                integer2.pop()
        dummy = dummy.next
        curr = dummy
        prev = None
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        return prev


        

        
        
        
        # curr1 = l1
        # curr2 = l2
        # prev1 = None
        # prev2 = None
        # while curr1 or curr2:
        #     if curr1:
        #         next_node = curr1.next
        #         curr1.next = prev1
        #         prev1 = curr1
        #         curr1 = next_node
        #     if curr2:
        #         next_node = curr2.next
        #         curr2.next = prev2
        #         prev2 = curr2
        #         curr2 = next_node
        # dummy = ListNode()
        # tail = dummy
        # carry = 0
        
        # while prev1 or prev2 or carry:
        #     digit1 = prev1.val if prev1 else 0
        #     digit2 = prev2.val if prev2 else 0
        #     total = digit1 + digit2 + carry
        #     carry = total//10
        #     tail.next = ListNode(total%10)
        #     tail = tail.next
        #     prev1 = prev1.next if prev1 else None
        #     prev2 = prev2.next if prev2 else None

        # dummy = dummy.next
        # curr = dummy
        # prev = None
        # while curr:
        #     next_node = curr.next
        #     curr.next = prev
        #     prev = curr
        #     curr = next_node
        # return prev




        