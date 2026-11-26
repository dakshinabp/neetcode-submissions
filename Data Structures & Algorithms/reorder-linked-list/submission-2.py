# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #if not head or not head.next or not head.next.next: return head

        # find middle 
        slow, fast = head, head 

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        curr = slow.next
        slow.next = None
        prev = None

        # reverse second half of list
        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        # interweave lists 
        back = prev
        front = head

        while back:
            tmp1, tmp2 = front.next, back.next
            front.next = back
            back.next = tmp1
            front = tmp1
            back = tmp2


        





