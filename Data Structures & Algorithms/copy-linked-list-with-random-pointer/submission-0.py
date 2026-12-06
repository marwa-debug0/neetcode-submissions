"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        oldList = {None : None}
        cur = head 
        while cur: 
            copy = Node(cur.val)
            oldList[cur] = copy
            cur = cur.next 
        
        cur = head 
        while cur: 
            copy = oldList[cur]
            copy.next = oldList[cur.next]
            copy.random = oldList[cur.random]
            cur = cur.next
        
        return oldList[head]


        