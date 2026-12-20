
class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':

        if not head:
            return head

        curr = head

        while curr:
            if curr.child:

                # Save the next node
                next_node = curr.next

                # Connect current node to child
                curr.next = curr.child
                curr.child.prev = curr

                # Remove child pointer
                curr.child = None

                # Find the tail of child list
                tail = curr.next

                while tail.next:
                    tail = tail.next

                # Connect tail to original next node
                if next_node:
                    tail.next = next_node
                    next_node.prev = tail

            # Move forward
            curr = curr.next

        return head
