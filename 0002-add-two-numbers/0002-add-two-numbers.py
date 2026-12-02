# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        tail = dummy
        
        curr1 = l1
        curr2 = l2
        rem = 0
        while curr1 and curr2:
            value = curr1.val + curr2.val + rem
            tail.next = ListNode(value%10)
            rem = 0
            if value >= 10:
                rem = 1           
            tail = tail.next
            curr1 = curr1.next
            curr2 = curr2.next     
        while curr1:
            value = curr1.val + rem
            tail.next = ListNode(value%10)
            rem = 0
            if value >= 10:
                rem = 1
            tail = tail.next
            curr1 = curr1.next
        while curr2:
            value = curr2.val + rem
            tail.next = ListNode(value%10)
            rem = 0
            if value >= 10:
                rem = 1
            tail = tail.next
            curr2 = curr2.next
        if rem:
            tail.next = ListNode(1)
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



        