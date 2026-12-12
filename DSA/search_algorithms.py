# Binary search

"""
def binarysearch(values, target):
    sorted_values = sorted(values)
    left = 0
    right = len(sorted_values) - 1

    while left <= right:
        mid = (left + right) // 2

        if sorted_values[mid] == target:
            return mid

        if sorted_values[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

values = [4, 7, 0, 12, 45, 99]
target = 7
result = binarysearch(values, target)

if result != -1:
    print("Found at index", result)
else:
    print("Not found")

"""