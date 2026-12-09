# PYDSA-105 — Count nonattacking queen boards
# CC0-1.0: original study-pack exercise
def solve(n):
    columns,down,up=set(),set(),set()
    def place(row):
        if row==n: return 1
        total=0
        for col in range(n):
            if col in columns or row-col in down or row+col in up: continue
            columns.add(col); down.add(row-col); up.add(row+col)
            total+=place(row+1)
            columns.remove(col); down.remove(row-col); up.remove(row+col)
        return total
    return place(0)
