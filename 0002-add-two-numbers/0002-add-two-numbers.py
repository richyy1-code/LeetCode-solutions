# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        a = 0
        curr = l1
        first_numb = 0
        while curr:
            multiplier = 10 ** a
            first_numb += (curr.val * multiplier)
            a += 1
            curr = curr.next
        a = 0
        curr = l2
        second_numb = 0
        while curr:
            multiplier = 10 ** a
            second_numb += curr.val * multiplier
            a += 1
            curr = curr.next
        answer = first_numb + second_numb
        dummy = ListNode()
        tail = dummy

        for _ in range(len(str(answer))):
            value = answer % 10
            tail.next = ListNode(value)
            tail = tail.next
            answer //= 10
        return dummy.next



        