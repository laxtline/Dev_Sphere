# PYDSA-057 — Read a CSV score column
# CC0-1.0: original study-pack exercise
def solve(text):
    import csv
    import io
    return sum(int(row['score']) for row in csv.DictReader(io.StringIO(text)))
