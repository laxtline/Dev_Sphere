# PYDSA-116 — Pascal coefficient rows
# CC0-1.0: original study-pack exercise
def solve(n):
    row=[1]; lines=[]
    for _ in range(n):
        lines.append(' '.join(map(str,row)))
        row=[1]+[row[i]+row[i+1] for i in range(len(row)-1)]+[1]
    return lines
