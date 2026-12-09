# PYDSA-092 — Two-color an undirected graph
# CC0-1.0: original study-pack exercise
def solve(n, edges):
    graph=[[] for _ in range(n)]
    for u,v in edges: graph[u].append(v); graph[v].append(u)
    color={}
    for start in range(n):
        if start in color: continue
        color[start]=0; stack=[start]
        while stack:
            u=stack.pop()
            for v in graph[u]:
                if v in color:
                    if color[v]==color[u]: return False
                else: color[v]=1-color[u]; stack.append(v)
    return True
