# PYDSA-007 — Split elapsed seconds
# CC0-1.0: original study-pack exercise
def solve(total):
    hours, remainder = divmod(total, 3600)
    minutes, seconds = divmod(remainder, 60)
    return [hours, minutes, seconds]
