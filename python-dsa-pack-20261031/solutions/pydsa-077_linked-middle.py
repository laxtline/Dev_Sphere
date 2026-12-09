# PYDSA-077 — Second middle node
# CC0-1.0: original study-pack exercise
def solve(values):
    class Node:
        def __init__(self, value, next=None): self.value,self.next=value,next
    head = None
    for value in reversed(values): head = Node(value,head)
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    return slow.value if slow else None
