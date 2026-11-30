class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        cur = head

        while cur is not None: 
            next_node = cur.next 
            cur.next = prev 
            prev = cur 
            cur = next_node
        
        return prev