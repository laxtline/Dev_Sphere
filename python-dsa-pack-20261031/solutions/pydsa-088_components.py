# PYDSA-088 — Undirected connected components
# CC0-1.0: original study-pack exercise
def solve(n, edges):
    graph=[[] for _ in range(n)]
    for u,v in edges: graph[u].append(v); graph[v].append(u)
    seen, count=set(),0
    for start in range(n):
        if start in seen: continue
        count+=1; seen.add(start); stack=[start]
        while stack:
            for v in graph[stack.pop()]:
                if v not in seen: seen.add(v); stack.append(v)
    return count
