# PYDSA-075 — Round-robin work schedule
# CC0-1.0: original study-pack exercise
def solve(jobs, quantum):
    from collections import deque
    pending, elapsed, result = deque((name,time) for name,time in jobs), 0, []
    while pending:
        name, remaining = pending.popleft()
        used = min(quantum,remaining)
        elapsed += used; remaining -= used
        if remaining: pending.append((name,remaining))
        else: result.append([name,elapsed])
    return result
