# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        d=head
        count=0
        while d:
            count+=1
            d=d.next

        if count==n:
            return head.next

        prev=head
        for _ in range(count-n-1):
            prev=prev.next
        
        curr=prev.next
        temp=curr.next
        curr.next=None
        prev.next=temp
        return head