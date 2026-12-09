# PYDSA-051 — Parse integer text safely
# CC0-1.0: original study-pack exercise
def solve(texts):
    result = []
    for text in texts:
        try: result.append(int(text))
        except ValueError: result.append(None)
    return result
