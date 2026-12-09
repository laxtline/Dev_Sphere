# PYDSA-079 — Find a linked-list cycle entry
# CC0-1.0: original study-pack exercise
def solve(values, entry):
    class Node:
        def __init__(self, value, index): self.value,self.index,self.next=value,index,None
    nodes = [Node(value,i) for i,value in enumerate(values)]
    for i in range(len(nodes)-1): nodes[i].next = nodes[i+1]
    if nodes and 0 <= entry < len(nodes): nodes[-1].next = nodes[entry]
    head = nodes[0] if nodes else None
    slow = fast = head
    while fast and fast.next:
        slow,fast=slow.next,fast.next.next
        if slow is fast:
            finder = head
            while finder is not slow: finder,slow=finder.next,slow.next
            return finder.index
    return -1
