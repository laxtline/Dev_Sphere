# PYDSA-068 — K-th smallest with a heap
# CC0-1.0: original study-pack exercise
def solve(values, k):
    import heapq
    heap = []
    for value in values:
        if len(heap) < k: heapq.heappush(heap,-value)
        elif value < -heap[0]: heapq.heapreplace(heap,-value)
    return -heap[0]
