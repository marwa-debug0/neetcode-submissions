class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        slow, fast = head, head.next 

        while fast and fast.next: 
            slow = slow.next 
            fast = fast.next.next
        
        second = slow.next 
        slow.next = None 

        # Reversing the second part of the list 
        prev = None 
        while second: 
            temp = second.next 
            second.next = prev 
            prev = second 
            second = temp 

        # Merge the two halves 
        first, second = head, prev 
        while second:
             temp1, temp2 = first.next, second.next 
             first.next = second 
             second.next = temp1 
             first = temp1
             second = temp2




    

    

    
    


        