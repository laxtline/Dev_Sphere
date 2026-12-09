# PYDSA-002 — Temperature label
# CC0-1.0: original study-pack exercise
def solve(celsius):
    return 'frozen' if celsius < 0 else 'mild' if celsius < 30 else 'hot'
