def binary_search_iterative(arr, target):
    """
    Performs an iterative binary search on a sorted list.
    Returns the index of the target if found, otherwise returns -1.
    """
    low = 0
    high = len(arr) - 1

    while low <= high:
        # Calculate the middle index
        mid = (low + high) // 2

        # Check if target is present at mid
        if arr[mid] == target:
            return mid

        # If target is greater, ignore left half
        elif arr[mid] < target:
            low = mid + 1

        # If target is smaller, ignore right half
        else:
            high = mid - 1

    # If we reach here, the element was not present
    return -1


# --- Test the Program ---
if __name__ == "__main__":
    sample_list = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    search_val = 23

    result = binary_search_iterative(sample_list, search_val)

    if result != -1:
        print(f"Element {search_val} found at index: {result}")
    else:
        print(f"Element {search_val} is not present in the array.")