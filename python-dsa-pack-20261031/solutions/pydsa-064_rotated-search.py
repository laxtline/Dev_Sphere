# PYDSA-064 — Search a rotated unique list
# CC0-1.0: original study-pack exercise
def solve(values, target):
    low, high = 0, len(values)-1
    while low <= high:
        mid = (low+high)//2
        if values[mid] == target: return mid
        if values[low] <= values[mid]:
            if values[low] <= target < values[mid]: high = mid-1
            else: low = mid+1
        else:
            if values[mid] < target <= values[high]: low = mid+1
            else: high = mid-1
    return -1
