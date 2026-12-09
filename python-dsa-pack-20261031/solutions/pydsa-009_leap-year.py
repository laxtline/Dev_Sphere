# PYDSA-009 — Gregorian leap year
# CC0-1.0: original study-pack exercise
def solve(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
