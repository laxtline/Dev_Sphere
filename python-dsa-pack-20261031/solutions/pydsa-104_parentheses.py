# PYDSA-104 — Balanced parenthesis strings
# CC0-1.0: original study-pack exercise
def solve(n):
    result=[]
    def visit(text,opened,closed):
        if closed==n: result.append(text); return
        if opened<n: visit(text+'(',opened+1,closed)
        if closed<opened: visit(text+')',opened,closed+1)
    visit('',0,0)
    return result
