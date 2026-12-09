# PYDSA-101 — All subsets of distinct integers
# CC0-1.0: original study-pack exercise
def solve(values):
    values=sorted(values); result=[]
    def visit(index,path):
        if index==len(values): result.append(path.copy()); return
        visit(index+1,path)
        path.append(values[index]); visit(index+1,path); path.pop()
    visit(0,[])
    return sorted(result)
