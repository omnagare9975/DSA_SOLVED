def remove_duplicate(arr):
    ans = []  # List to store unique elements

    for i in arr:
        # Check if the current element is a duplicate
        if i not in ans:
            ans.append(i)

    # Print the result
    print("Array after removing duplicates:", ans)

if __name__ == "__main__":
    arr = [1, 1, 2, 3, 4, 5]
    remove_duplicate(arr)
