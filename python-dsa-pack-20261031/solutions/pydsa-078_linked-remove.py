# PYDSA-078 — Remove an indexed linked node
# CC0-1.0: original study-pack exercise
def solve(values, index):
    class Node:
        def __init__(self, value, next=None): self.value,self.next=value,next
    dummy = Node(None)
    tail = dummy
    for value in values: tail.next=Node(value); tail=tail.next
    previous = dummy
    if index >= 0:
        for _ in range(index):
            if previous.next is None: break
            previous = previous.next
        if previous.next: previous.next = previous.next.next
    result, node = [], dummy.next
    while node: result.append(node.value); node = node.next
    return result
