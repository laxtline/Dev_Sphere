# PYDSA-093 — Minimum spanning tree cost
# CC0-1.0: original study-pack exercise
def solve(n, edges):
    if n<=1: return 0
    parent=list(range(n)); size=[1]*n
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    cost,used=0,0
    for u,v,w in sorted(edges,key=lambda e:e[2]):
        a,b=find(u),find(v)
        if a==b: continue
        if size[a]<size[b]: a,b=b,a
        parent[b]=a; size[a]+=size[b]; cost+=w; used+=1
    return cost if used==n-1 else None
