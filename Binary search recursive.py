def binary_search_recursive(arr, low, high, target):
    """
    Performs a recursive binary search on a sorted list.
    """
    # Base Case: Search space is exhausted
    if low > high:
        return -1

    # Calculate middle index
    mid = (low + high) // 2

    # Case 1: Target found at mid
    if arr[mid] == target:
        return mid

    # Case 2: Target is in the left half
    elif arr[mid] > target:
        return binary_search_recursive(arr, low, mid - 1, target)

    # Case 3: Target is in the right half
    else:
        return binary_search_recursive(arr, mid + 1, high, target)


# --- Test the Program ---
if __name__ == "__main__":
    data = [3, 9, 14, 19, 25, 33, 48, 62]
    val = 62

    # Initial call with low=0 and high=last index
    result = binary_search_recursive(data, 0, len(data) - 1, val)

    if result != -1:
        print(f"Element {val} found at index: {result}")
    else:
        print(f"Element {val} not found.")