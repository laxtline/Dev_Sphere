# PYDSA-036 — Clockwise matrix spiral
# CC0-1.0: original study-pack exercise
def solve(matrix):
    if not matrix: return []
    top, bottom, left, right = 0, len(matrix)-1, 0, len(matrix[0])-1
    result = []
    while top <= bottom and left <= right:
        result.extend(matrix[top][left:right+1]); top += 1
        for r in range(top,bottom+1): result.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            result.extend(matrix[bottom][left:right+1][::-1]); bottom -= 1
        if left <= right:
            for r in range(bottom,top-1,-1): result.append(matrix[r][left])
            left += 1
    return result
