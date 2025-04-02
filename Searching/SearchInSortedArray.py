def binary_search(arr, s, e, k):
    while s <= e:
        mid = s + (e - s) // 2
        if arr[mid] == k:
            return mid
        elif arr[mid] < k:
            s = mid + 1
        else:
            e = mid - 1
    return -1


def find_pivot(arr, n):
    s = 0
    e = n - 1

    while s < e:
        mid = s + (e - s) // 2

        if arr[mid] > arr[e]:  # Pivot is in the right half
            s = mid + 1
        else:  # Pivot is in the left half
            e = mid

    return s  # Pivot index


def search_in_rotated_array(arr, n, k):
    pivot = find_pivot(arr, n)

    # Search in the correct half
    if k >= arr[pivot] and k <= arr[n - 1]:  # Right half
        return binary_search(arr, pivot, n - 1, k)
    else:  # Left half
        return binary_search(arr, 0, pivot - 1, k)


if __name__ == '__main__':
    arr = [4, 5, 6, 7, 0, 1, 2]  # Valid rotated sorted array
    n = len(arr)
    k = 4
    print(search_in_rotated_array(arr, n, k))  # Output: 0
