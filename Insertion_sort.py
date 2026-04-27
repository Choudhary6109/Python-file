def insertion_sort(arr):
    """
    Sorts an array using the Insertion Sort algorithm.
    """
    # Start from the second element (index 1)
    for i in range(1, len(arr)):
        key = arr[i]

        # Move elements of arr[0..i-1] that are greater than key
        # to one position ahead of their current position
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1

        # Place the key at its correct position
        arr[j + 1] = key

    return arr


# --- Test the Program ---
if __name__ == "__main__":
    data = [12, 11, 13, 5, 6]
    print("Original array:", data)

    sorted_data = insertion_sort(data)
    print("Sorted array:  ", sorted_data)