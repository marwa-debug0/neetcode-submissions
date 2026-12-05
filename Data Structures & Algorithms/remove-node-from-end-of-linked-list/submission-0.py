# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        length = 0 
        counter = 0 
        current = head 

        while current: 
            current = current.next 
            length += 1 
        
        current = head 
        pos = length - n 

        if pos == 0: 
            return head.next 

        while current and current.next:  
            if counter == pos - 1 :
                current.next = current.next.next
                break 
            else : 
                current = current.next
                counter += 1 
            
        
        return head 