# PYDSA-023 — Run length encoding
# CC0-1.0: original study-pack exercise
def solve(text):
    runs = []
    for c in text:
        if runs and runs[-1][0] == c: runs[-1][1] += 1
        else: runs.append([c, 1])
    return runs
