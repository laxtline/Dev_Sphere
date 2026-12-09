# PYDSA-074 — Queue using two stacks
# CC0-1.0: original study-pack exercise
def solve(operations):
    incoming, outgoing, result = [], [], []
    for operation in operations:
        if operation[0] == 'push': incoming.append(operation[1])
        else:
            if not outgoing:
                while incoming: outgoing.append(incoming.pop())
            result.append(outgoing.pop() if outgoing else None)
    return result
