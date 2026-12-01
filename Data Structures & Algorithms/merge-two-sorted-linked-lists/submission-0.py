class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if list1 is None:
            return list2
        if list2 is None:
            return list1

        if list1.val < list2.val:
            head = current_node = list1
            candidate = list2
        else:
            head = current_node = list2
            candidate = list1

        next_node = current_node.next

        while next_node is not None and candidate is not None:
            if candidate.val < next_node.val:
                current_node.next = candidate
                candidate = candidate.next
            else:
                current_node.next = next_node
                next_node = next_node.next

            current_node = current_node.next

        current_node.next = next_node if next_node is not None else candidate

        return head