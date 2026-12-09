# PYDSA-059 — Find signed ASCII integers
# CC0-1.0: original study-pack exercise
def solve(text):
    import re
    return [int(value) for value in re.findall(r'[+-]?[0-9]+',text)]
