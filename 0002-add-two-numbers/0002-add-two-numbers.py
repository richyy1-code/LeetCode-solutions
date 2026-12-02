# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        tail = dummy
        carry = 0

        while l1 or l2 or carry:
            digit1 = l1.val if l1 else 0
            digit2 = l2.val if l2 else 0

            total = digit1 + digit2 + carry
            carry = total//10
            tail.next = ListNode(total%10)
            tail = tail.next

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return dummy.next
       
        # a = 0
        # curr = l1
        # first_numb = 0
        # while curr:
        #     multiplier = 10 ** a
        #     first_numb += (curr.val * multiplier)
        #     a += 1
        #     curr = curr.next
        # a = 0
        # curr = l2
        # second_numb = 0
        # while curr:
        #     multiplier = 10 ** a
        #     second_numb += curr.val * multiplier
        #     a += 1
        #     curr = curr.next
        # answer = first_numb + second_numb
        # dummy = ListNode()
        # tail = dummy

        # for _ in range(len(str(answer))):
        #     value = answer % 10
        #     tail.next = ListNode(value)
        #     tail = tail.next
        #     answer //= 10
        # return dummy.next



        