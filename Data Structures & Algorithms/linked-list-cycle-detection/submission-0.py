# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        current = head 
        pos = 0 
        seen = set()
        while current is not None : 
            current = current.next 
            pos += 1 
            if current in seen: 
                return True 
            else : 
                seen.add(current)
        
        return False 
        


        